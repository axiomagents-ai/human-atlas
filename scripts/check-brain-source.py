"""Independent source decoder and topology/subset audit; no importer reuse."""
from pathlib import Path
from collections import Counter
import hashlib,json,struct
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';H=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_text())
e=read(OUT/'data/brain-evidence.json');records=read(OUT/'data/brain.json')
pins={'3d-vh-f-allen-brain.glb':'c5711a1a8bc62ca930b8bcf076def15315c11f5ad9bc7901e51f698406d38dbc','3d-vh-m-allen-brain.glb':'2b9ad5b53e40e9f0936da74f7be38d2eed15604e26358c3870a0ea13499b9a35'}
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a
 bn,bkind=struct.unpack_from('<II',raw,20+n);assert bkind==0x004e4942 and bn==len(raw)-28-n
 return json.loads(raw[20:20+n]),raw[28+n:]
def unpack(d,b,index):
 a=d['accessors'][index];v=d['bufferViews'][a['bufferView']];fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']];width={'SCALAR':1,'VEC3':3}[a['type']]
 assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
 size=struct.calcsize('<'+fmt*width);stride=v.get('byteStride',size);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*width,*struct.unpack_from('<'+fmt*width,b,offset+i*stride)) for i in range(a['count']))
def packet(d,b,ni):
 n=d['nodes'][ni];p=d['meshes'][n['mesh']]['primitives'];assert len(p)==1;p=p[0]
 return p,unpack(d,b,p['attributes']['POSITION']),unpack(d,b,p['attributes']['NORMAL']),unpack(d,b,p['indices'])
def oriented(d,b,ni):
 _,p,n,indices=packet(d,b,ni);f=[x[0] for x in struct.iter_unpack('<I',indices)];out=Counter()
 for i in range(0,len(f),3):
  c=[p[j*12:j*12+12]+n[j*12:j*12+12] for j in f[i:i+3]];out[min(b''.join(c[k:]+c[:k]) for k in range(3))]+=1
 return out
originals={};runtime={};source_objects=0
for i in e['inputs']:
 raw=(OUT/'sources/hra-brain'/i['file']).read_bytes();assert H(raw)==pins[i['file']]==i['sha256'] and len(raw)==i['bytes'];assert H((OUT/'sources/hra-brain'/i['metadata']).read_bytes())==i['metadataSHA256']
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
 originals[i['file']]=(d,b);source_objects+=sum('mesh' in n for n in d['nodes'])
for a in e['assets']:
 raw=(OUT/a['file']).read_bytes();assert H(raw)==a['sha256'] and len(raw)==a['bytes'];d,b=glb(raw)
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
 runtime[a['source'].removeprefix('hra-brain-')]=(d,b)
assert source_objects==566 and len(records)==40
catalogue=read(OUT/'sources/hra-brain/source-primitives.json');hierarchy=read(OUT/'sources/hra-brain/source-hierarchy.json');assert len(catalogue)==40 and all(c['retained'] for c in catalogue)
vertices=normals=triangles=0;boundaries={};nonmanifold={};keys=set()
for r in records:
 d,b=originals[r['sourceFile']];n=d['nodes'][r['sourceNode']];assert n['name']==r['sourceName'] and n['mesh']==r['sourceMesh'] and n['extras']==r['sourceExtras'];assert n['extras']['label']==r['sourceLabel'] and n['extras']['ontologyid']==r['sourceConcept']
 parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])};assert parents.get(r['sourceNode'])==r['sourceParent'];anc=[];cur=r['sourceParent']
 while cur is not None:anc.append(cur);cur=parents.get(cur)
 assert anc==r['sourceAncestors'] and hierarchy[r['reference']]==d['nodes']
 sp,p,nm,idx=packet(d,b,r['sourceNode']);a,ab=runtime[r['reference']];an=next(n for n in a['nodes'] if n['name']==r['id']);ap,pa,na,ia=packet(a,ab,a['nodes'].index(an))
 assert set(ap['attributes'])=={'POSITION','NORMAL'} and sp['attributes']==r['sourceAttributes']
 assert an['extras']['source_node']==r['sourceNode'] and an['extras']['source_file']==r['sourceFile'] and an['extras']['source_name']==r['sourceName'] and an['extras']['tissue_group']==r['group']
 for before,after,name in [(p,pa,'positionSHA256'),(nm,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert before==after and H(after)==r[name],(r['id'],name)
 c=next(x for x in catalogue if x['id']==r['id']);assert all(c[k]==r[k] for k in c if k!='retained')
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key)
 assert len(p)==r['vertices']*12 and len(idx)==r['triangles']*12;vertices+=r['vertices'];normals+=r['vertices'];triangles+=r['triangles']
 edges=Counter();f=[v[0] for v in struct.iter_unpack('<I',idx)]
 for i in range(0,len(f),3):
  x,y,z=f[i:i+3]
  for u,v in [(x,y),(y,z),(z,x)]:edges[tuple(sorted([u,v]))]+=1
 boundaries[r['id']]=sum(n==1 for n in edges.values());assert boundaries[r['id']]==r['sourceIndexBoundaryEdges']
 assert r['sourceName'].endswith('_'+r['sourceSide'].upper())
 # Original boundary counts retained.
 nonmanifold[r['id']]=sum(n>2 for n in edges.values());assert nonmanifold[r['id']]==r['sourceIndexNonManifoldEdges']
assert (vertices,normals,triangles)==(119164,119164,238312)
assert sum(nonmanifold.values())==120 and sum(boundaries.values())==0
terms=read(OUT/'sources/hra-brain/ontology-check.json');assert len(terms)==11
assert {t['curie'] for t in terms}=={r['sourceConcept'] for r in records}
assert all(len(t['terms'])==1 and t['terms'][0]['isObsolete'] is False for t in terms)
for t in terms:
 response=(OUT/'sources/hra-brain/ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(response)==t['sha256']
for i in e['inputs']:
 md=(OUT/'sources/hra-brain'/i['metadata']).read_text();assert 'Brain' in md and 'v1.3' in md and 'CC BY 4.0' in md
 assert 'were mirrored' in md and 'resized to fit' in md
 for r in records:
  if r['reference']==i['reference']:assert r['sourceExtras']['representation_of'] in [r['sourceConcept'],'http://purl.obolibrary.org/obo/'+r['sourceConcept'].replace(':','_')]

for r in records:assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'])
for d,b in originals.values():
 ts=[oriented(d,b,r['sourceNode']) for r in records if r['sourceFile'] in originals and originals[r['sourceFile']][0] is d]
 for i,t in enumerate(ts):
  for other in ts[i+1:]:assert not (t&other)
base=(OUT/e['preservation']['baseline']).read_bytes();assert H(base)==e['preservation']['sha256'];prior=json.loads(base)['assets'];assert len(prior)==37
for a in prior:assert H((OUT/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.28.0','entries':len(records),'originalFiles':2,'verticesCompared':vertices,'normalsCompared':normals,'orderedTrianglesCompared':triangles,'sourceIndexBoundaryEdges':boundaries,'sourceIndexNonManifoldEdges':nonmanifold,'earlier3DAssetsPreserved':37,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False}
(OUT/'data/brain-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='sourceIndexBoundaryEdges'},indent=2))
