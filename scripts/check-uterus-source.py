"""Independent byte decoder/source identity and topology checks; no importer reuse."""
from pathlib import Path
from collections import Counter
import json,hashlib,struct
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-uterus';R=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
e=R(D/'data/uterus-evidence.json');records=R(D/'data/uterus.json');pins={'VH_F_Uterus.glb':'a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95','VH_F_Fallopian_Tube_L.glb':'5025453048a83c26393b866bc69859a255b4c38816f34ed3a196bfe7d4f33dd1','VH_F_Fallopian_Tube_R.glb':'17aef41a430e068705dc21ac8ccf746a74f14f47ffc1a31908198b0b026849df'}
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
originals={};runtimes={};assets={};hierarchy=R(S/'source-hierarchy.json');cat=R(S/'source-primitives.json');assert len(records)==len(cat)==18
for i in e['inputs']:
 raw=(ROOT/i['retainedRepositoryPath']).read_bytes();assert H(raw)==pins[i['file']]==i['sha256'] and len(raw)==i['bytes'];md=(S/i['metadata']).read_bytes();assert H(md)==i['metadataSHA256'] and b'v1.1' in md and b'CC BY 4.0' in md and b'v1.2/models/' in md
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);assert [{'reference':i['reference'],'sourceFile':i['file'],'node':j,'name':x.get('name'),'parent':next((k for k,n in enumerate(d['nodes']) if j in n.get('children',[])),None),'children':x.get('children',[]),'mesh':x.get('mesh'),'extras':x.get('extras',{})} for j,x in enumerate(d['nodes'])]==[x for x in hierarchy if x['sourceFile']==i['file']];originals[i['file']]=(d,b)
for a in e['assets']:
 raw=(D/a['file']).read_bytes();assert len(raw)==a['bytes'] and H(raw)==a['sha256'];assets[a['file']]=a['sha256'];d,b=glb(raw);runtimes['female']=(d,b)
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
vertices=triangles=0;boundaries={};nonmanifold={};keys=set();positionCounters={}
for r in records:
 d,b=originals[r['sourceFile']];node=d['nodes'][r['sourceNode']];assert node['name']==r['sourceName'] and node['mesh']==r['sourceMesh'] and node['extras']==r['sourceExtras'];assert node['extras']['ontologyid']==r['sourceConcept'] and node['extras']['label']==r['sourceLabel'];assert node['extras']['representation_of']==('-' if r['identityUncertain'] else 'http://purl.obolibrary.org/obo/'+r['sourceConcept'].replace(':','_'))
 assert node['extras']['source_spatial_entity']=='#VHFemaleOrgans'
 parents={c:j for j,n in enumerate(d['nodes']) for c in n.get('children',[])};assert parents.get(r['sourceNode'])==r['sourceParent'];sp,p,n,idx=packet(d,b,r['sourceNode']);rd,rb=runtimes[r['reference']];ni=next(j for j,x in enumerate(rd['nodes']) if x['name']==r['id']);rn=rd['nodes'][ni];rp,pa,na,ia=packet(rd,rb,ni);assert set(rp['attributes'])=={'POSITION','NORMAL'} and sp['attributes']==r['sourceAttributes']
 for x,y,key in [(p,pa,'positionSHA256'),(n,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert x==y and H(y)==r[key],r['id']
 assert rn['extras']['source_name']==r['sourceName'] and rn['extras']['source_file']==r['sourceFile'] and rn['extras']['source_node']==r['sourceNode'] and rn['extras']['tissue_group']==r['group']
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key);assert len(p)==len(n)==r['vertices']*12 and len(idx)==r['triangles']*12;vertices+=r['vertices'];triangles+=r['triangles']
 edges=Counter();f=[x[0] for x in struct.iter_unpack('<I',idx)];positions=Counter()
 for j in range(0,len(f),3):
  x,y,z=f[j:j+3];positions[b''.join(sorted(p[k*12:k*12+12] for k in [x,y,z]))]+=1;assert len({x,y,z})==3 and max(x,y,z)<r['vertices']
  for u,v in [(x,y),(y,z),(z,x)]:edges[tuple(sorted([u,v]))]+=1
 positionCounters[r['id']]=positions;assert rn['extras']['wall_variant']==r['wallVariant']
 boundaries[r['id']]=sum(x==1 for x in edges.values());nonmanifold[r['id']]=sum(x>2 for x in edges.values());assert boundaries[r['id']]==r['sourceIndexBoundaryEdges'] and nonmanifold[r['id']]==r['sourceIndexNonManifoldEdges']==0
positionDuplicates={key:sum(n-1 for n in c.values()) for key,c in positionCounters.items() if any(n>1 for n in c.values())}
positionOverlaps=[]
for j,(key,c) in enumerate(positionCounters.items()):
 for other,d in list(positionCounters.items())[j+1:]:
  overlap=sum((c&d).values())
  if overlap:positionOverlaps.append({'a':key,'b':other,'sharedPositionTrianglesEitherWinding':overlap})
assert positionDuplicates=={'ut-female-u-7':1}
assert positionOverlaps==[{'a':'ut-female-u-6','b':'ut-female-u-7','sharedPositionTrianglesEitherWinding':234}]
assert {r['id']:r['wallVariant'] for r in records if r['wallVariant']}=={'ut-female-u-6':'posterior','ut-female-u-7':'anterior'}
assert (vertices,triangles)==(38458,73235) and sum(boundaries.values())==3569
assert len(originals)==3 and sum(len([n for n in d['nodes'] if 'mesh' in n]) for d,b in originals.values())==18
assert sum(r['coordinateWeldedBoundaryEdges'] for r in records)==1663
assert all(r['coordinateWeldedNonManifoldEdges']==0 for r in records)
unknown=[r for r in records if r['identityUncertain']];assert len(unknown)==1 and unknown[0]['id']=='ut-female-u-4' and unknown[0]['sourceConcept']=='-' and unknown[0]['sourceLabel']=='-' and unknown[0]['group']=='unresolved'
assert all(r['sourceSide']=='unspecified' for r in records if r['sourceFile']=='VH_F_Uterus.glb')
assert all(r['sourceSide']==('left' if '_L.' in r['sourceFile'] else 'right') for r in records if 'Tube' in r['sourceFile'])
md=(S/'3d-vh-f-uterus.md').read_text();assert 'Visible Human Male' in md and 'Female' in md and e['inputs'][0]['provenanceConflict'] is True
terms=R(S/'ontology-check.json');assert len(terms)==17 and {t['curie'] for t in terms}=={r['sourceConcept'] for r in records if not r['identityUncertain']}
for t in terms:
 assert len(t['terms'])==1 and t['terms'][0]['isObsolete'] is False;raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256']
for r in records:
 if r['identityUncertain']:assert r['ontologyLabel']=='Not supplied';continue
 assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'])
baseline=(D/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];old=R(D/e['preservation']['baseline']);assert len(old['assets'])==41
for a in old['assets']:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.30.0','sourceSelections':18,'identifiedSourceConcepts':17,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'positionOnlyDuplicatesEitherWinding':positionDuplicates,'positionOnlyOverlapsEitherWinding':positionOverlaps,'sourceIndexBoundaryEdges':boundaries,'sourceIndexNonManifoldEdges':nonmanifold,'assets':assets,'prior3DAssetsPreserved':41,'medicalApproval':False,'browserTested':False,'limitations':['Independent source-byte/identity/topology checks only. No scientific or actual browser3D/device acceptance. Unidentified source object, donor wording conflict, original assembly and open surfaces remain qualified.']};(D/'data/uterus-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if not isinstance(v,dict)}))
