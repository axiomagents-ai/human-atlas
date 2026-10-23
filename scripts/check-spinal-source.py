"""Independent byte decoder/source identity and topology checks; no importer reuse."""
from pathlib import Path
from collections import Counter
import json,hashlib,struct
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-spinal';R=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
e=R(D/'data/spinal-evidence.json');records=R(D/'data/spinal.json');pins={'female':'d9bfc840783a415068e34b8a1a9343fff40ad03d0025fafabf74f9d8664887f8','male':'a7858d88c2237aa7d559c4c1d638923d213d2a9f46c575dea03d6ba67a9975c0'}
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bn,bkind=struct.unpack_from('<II',raw,20+n);assert bkind==0x004e4942 and bn==len(raw)-28-n
 return json.loads(raw[20:20+n]),raw[28+n:]
def unpack(d,b,index):
 a=d['accessors'][index];v=d['bufferViews'][a['bufferView']];fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']];width={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
 size=struct.calcsize('<'+fmt*width);stride=v.get('byteStride',size);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*width,*struct.unpack_from('<'+fmt*width,b,offset+j*stride)) for j in range(a['count']))
def packet(d,b,ni):
 n=d['nodes'][ni];pr=d['meshes'][n['mesh']]['primitives'];assert len(pr)==1;pr=pr[0]
 return pr,unpack(d,b,pr['attributes']['POSITION']),unpack(d,b,pr['attributes']['NORMAL']),unpack(d,b,pr['indices'])
originals={};runtimes={};assets={};hierarchy=R(S/'source-hierarchy.json');cat=R(S/'source-primitives.json');assert len(records)==len(cat)==59
for i in e['inputs']:
 raw=(ROOT/i['retainedRepositoryPath']).read_bytes();assert H(raw)==pins[i['reference']]==i['sha256'] and len(raw)==i['bytes'];md=(S/i['metadata']).read_bytes();assert H(md)==i['metadataSHA256'] and b'v1.0' in md and b'CC BY 4.0' in md and b'v1.2/models/' in md
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);assert [{'reference':i['reference'],'node':j,'name':x.get('name'),'parent':next((k for k,n in enumerate(d['nodes']) if j in n.get('children',[])),None),'children':x.get('children',[]),'mesh':x.get('mesh'),'extras':x.get('extras',{})} for j,x in enumerate(d['nodes'])]==[x for x in hierarchy if x['reference']==i['reference']];originals[i['file']]=(d,b)
for a in e['assets']:
 raw=(D/a['file']).read_bytes();assert len(raw)==a['bytes'] and H(raw)==a['sha256'];assets[a['file']]=a['sha256'];d,b=glb(raw);runtimes[a['source'].removeprefix('hra-spinal-')]=(d,b)
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
vertices=triangles=0;boundaries={};nonmanifold={};keys=set()
for r in records:
 d,b=originals[r['sourceFile']];node=d['nodes'][r['sourceNode']];assert node['name']==r['sourceName'] and node['mesh']==r['sourceMesh'] and node['extras']==r['sourceExtras'];assert node['extras']['ontologyid']==r['sourceConcept'] and node['extras']['label']==r['sourceLabel'];assert node['extras']['representation_of']=='http://purl.obolibrary.org/obo/'+r['sourceConcept'].replace(':','_')
 parents={c:j for j,n in enumerate(d['nodes']) for c in n.get('children',[])};assert parents.get(r['sourceNode'])==r['sourceParent'];sp,p,n,idx=packet(d,b,r['sourceNode']);rd,rb=runtimes[r['reference']];ni=next(j for j,x in enumerate(rd['nodes']) if x['name']==r['id']);rn=rd['nodes'][ni];rp,pa,na,ia=packet(rd,rb,ni);assert set(rp['attributes'])=={'POSITION','NORMAL'} and sp['attributes']==r['sourceAttributes']
 for x,y,key in [(p,pa,'positionSHA256'),(n,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert x==y and H(y)==r[key],r['id']
 assert rn['extras']['source_name']==r['sourceName'] and rn['extras']['source_file']==r['sourceFile'] and rn['extras']['source_node']==r['sourceNode'] and rn['extras']['tissue_group']==r['group']
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key);assert len(p)==len(n)==r['vertices']*12 and len(idx)==r['triangles']*12;vertices+=r['vertices'];triangles+=r['triangles']
 edges=Counter();f=[x[0] for x in struct.iter_unpack('<I',idx)]
 for j in range(0,len(f),3):
  x,y,z=f[j:j+3];assert len({x,y,z})==3 and max(x,y,z)<r['vertices']
  for u,v in [(x,y),(y,z),(z,x)]:edges[tuple(sorted([u,v]))]+=1
 boundaries[r['id']]=sum(x==1 for x in edges.values());nonmanifold[r['id']]=sum(x>2 for x in edges.values());assert boundaries[r['id']]==r['sourceIndexBoundaryEdges'] and nonmanifold[r['id']]==r['sourceIndexNonManifoldEdges']==0
assert (vertices,triangles)==(156286,305270) and sum(boundaries.values())==7296
for ref,total in [('female',29),('male',30)]:
 rr=[r for r in records if r['reference']==ref];assert len(rr)==total;assert sum(boundaries[r['id']] for r in rr)==(5672 if ref=='female' else 1624)
 expected={s+str(j) for s,n in [('C',8),('T',12),('L',5),('S',4 if ref=='female' else 5)] for j in range(1,n+1)};assert {r['segmentLabel'] for r in rr}==expected
 assert len([n for n in originals[rr[0]['sourceFile']][0]['nodes'] if 'mesh' in n])==total
terms=R(S/'ontology-check.json');assert len(terms)==30 and {t['curie'] for t in terms}=={r['sourceConcept'] for r in records}
for t in terms:
 assert len(t['terms'])==1 and t['terms'][0]['isObsolete'] is False;raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256']
for r in records:assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'])
baseline=(D/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];old=R(D/e['preservation']['baseline']);assert len(old['assets'])==39
for a in old['assets']:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.29.0','sourceSelections':59,'identifiedSourceConcepts':30,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'sourceIndexBoundaryEdges':boundaries,'sourceIndexNonManifoldEdges':nonmanifold,'assets':assets,'prior3DAssetsPreserved':39,'medicalApproval':False,'browserTested':False,'limitations':['Independent source-byte/identity/topology checks only. No scientific or actual browser3D/device acceptance. Open segment surfaces remain open; cord segments are not vertebral levels.']};(D/'data/spinal-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if not isinstance(v,dict)}))
