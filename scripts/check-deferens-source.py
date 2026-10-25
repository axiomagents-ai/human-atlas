"""Independent raw OBJ/metadata and GLB decoder; no importer functions reused."""
from pathlib import Path
from collections import Counter
import csv,json,struct,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/bp3d-deferens';A=ROOT/'docs/source-archive/bp3d-deferens';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
CONFIG=J(ROOT/'scripts/paired-reproductive-config.json')['deferens']
PINS={'FJ3135.obj': '75091a49ea2b9d0074eab9564d9d484094c82006a2e10bcb7d4f5f1c4e2b5648', 'FJ3140.obj': 'f5fa6eca33541ceffdd87a910e4fb2e804f3bcd4418ee06555dcbb0b60aa581d'}
e=J(D/'data/deferens-evidence.json');records=J(D/'data/deferens.json');manifest=J(S/'delivery-manifest.json')
for section,base in [('deployEvidence',S),('archiveOnly',A)]:
 for x in manifest[section]:
  b=(base/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'],x['file']
assert len(records)==2 and {r['sourceConcept'] for r in records}=={'FMA19236', 'FMA19235'}
raw=(D/e['assets'][0]['file']).read_bytes();assert H(raw)==e['assets'][0]['sha256'];assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bn,bkind=struct.unpack_from('<II',raw,20+size);assert bkind==0x004e4942 and bn==len(raw)-size-28;d=json.loads(raw[20:20+size]);binary=raw[28+size:]
assert len(d['nodes'])==len(d['meshes'])==2 and not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
def arr(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];width=3 if a['type']=='VEC3' else 1;assert not a.get('sparse') and not a.get('normalized') and not v.get('byteStride');return np.frombuffer(binary,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*width,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
table=list(csv.DictReader((A/'isa_element_parts.txt').open(),delimiter='\t'));assert {x['element file id'] for x in table if x['concept id']=='FMA19234'}=={'FJ3135', 'FJ3140'}
def topo(faces):
 used=set(int(v) for f in faces for v in f);edges=Counter(tuple(sorted((int(a),int(b)))) for f in faces for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])]);directed=Counter((int(a),int(b)) for f in faces for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])]);adj={v:set() for v in used}
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 remaining=set(used);components=0
 while remaining:
  todo=[remaining.pop()];components+=1
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in remaining:remaining.remove(nxt);todo.append(nxt)
 return {'vertices':len(used),'usedVertices':len(used),'edges':len(edges),'faces':len(faces),'boundaryEdges':sum(n==1 for n in edges.values()),'nonManifoldEdges':sum(n>2 for n in edges.values()),'maximumEdgeIncidence':max(edges.values()),'inconsistentWindingEdges':sum(n==2 and directed[a,b]!=directed[b,a] for (a,b),n in edges.items()),'connectedComponents':components,'eulerCharacteristic':len(used)-len(edges)+len(faces)}
vertices=triangles=0;topology={};positionCounters={}
for r in records:
 b=(A/r['sourceFile']).read_bytes();assert H(b)==PINS[r['sourceFile']]==r['sourceSHA256'];v=[];n=[];faces=[];head={}
 for line in b.decode().splitlines():
  x=line.split()
  if line.startswith('# ') and ' : ' in line:k,value=line[2:].split(' : ',1);head[k]=value
  if line.startswith('# Bounds(mm):') or line.startswith('# Volume(cm3):'):
   key,value=line[2:].split(':',1);head[key.strip()]=value.strip()
  if not x:continue
  if x[0]=='v':v.append(list(map(float,x[1:])))
  elif x[0]=='vn':n.append(list(map(float,x[1:])))
  elif x[0]=='f':
   assert len(x)==4 and all(a.split('/')[0]==a.split('/')[-1] for a in x[1:]);faces.append([int(a.split('/')[0])-1 for a in x[1:]])
 assert head==r['sourceExtras'] and head['English name']==r['sourceName']==r['sourceLabel'] and head['File ID']==r['sourceMesh'] and head['Concept ID']==r['sourceConcept']
 assert {x['element file id'] for x in table if x['concept id']==r['sourceConcept']}=={r['sourceMesh']};assert r['sourceSide']==r['group']==('left' if r['sourceConcept']=='FMA19236' else 'right') and r['reference']=='male' and not r['identityUncertain']
 v=np.array(v,dtype='<f8');n=np.array(n,dtype='<f8');f=np.array(faces,dtype='<u4');p=(v[:,[0,2,1]]*np.array([.001,.001,-.001])).astype('<f4');normal=np.column_stack([n[:,0],n[:,2],-n[:,1]]).astype('<f4');assert len(v)==len(n)==r['vertices'] and len(f)==r['triangles']
 node=next(x for x in d['nodes'] if x['name']==r['id']);pr=d['meshes'][node['mesh']]['primitives'][0];assert set(pr['attributes'])=={'POSITION','NORMAL'}
 for a,expected,key in [(pr['attributes']['POSITION'],p,'positionSHA256'),(pr['attributes']['NORMAL'],normal,'normalSHA256'),(pr['indices'],f.reshape(-1,1),'indexSHA256')]:
  actual=arr(a);assert actual.tobytes()==expected.tobytes() and H(actual.tobytes())==r[key]
 assert H(v.tobytes())==r['sourcePositionFloat64SHA256'] and H(n.tobytes())==r['sourceNormalFloat64SHA256'];assert np.isfinite(p).all() and np.isfinite(normal).all() and f.max()<len(p)
 for key,value in [('source_file',r['sourceFile']),('source_node',None),('source_name',r['sourceName']),('reference','male'),('tissue_group',r['group']),('source_side',r['sourceSide'])]:assert node['extras'][key]==value
 assert np.all(np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)>0)
 indexed=topo(f);unique,inverse=np.unique(p,axis=0,return_inverse=True);welded=topo(inverse[f]);assert indexed==r['sourceIndexTopology'] and welded==r['coordinateWeldedTopology']
 assert indexed['nonManifoldEdges']==welded['nonManifoldEdges']==indexed['inconsistentWindingEdges']==welded['inconsistentWindingEdges']==0
 expected=CONFIG['entries'][r['sourceFile']];assert indexed==expected['sourceIndexTopology'] and welded==expected['coordinateWeldedTopology']
 assert len(v)==expected['vertices'] and len(f)==expected['triangles'] and r['sourceConcept']==expected['sourceConcept'] and r['sourceSide']==expected['sourceSide']
 pc=Counter(b''.join(sorted(p[k].tobytes() for k in face)) for face in f);assert max(pc.values())==1;positionCounters[r['id']]=pc
 topology[r['id']]={'sourceIndex':indexed,'coordinateAnalysis':welded,'positionOnlyDuplicateTrianglesEitherWinding':0,'runtimeWelded':False};vertices+=len(p);triangles+=len(f)

assert not (positionCounters[records[0]['id']] & positionCounters[records[1]['id']])
assert (vertices,triangles)==(1650, 2054)
terms=J(S/'ontology-check.json');assert {t['curie'] for t in terms}=={'FMA:19236', 'FMA:19234', 'FMA:19235'}
for t in terms:
 raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['is_obsolete'] is False and actual[0]['label']==t['terms'][0]['label'] and actual[0]['iri']==t['terms'][0]['iri']
for r in records:assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'].replace('FMA','FMA:'))
b=(D/e['preservation']['baseline']).read_bytes();assert H(b)==e['preservation']['sha256'];prior=json.loads(b)['assets'];assert len(prior)==45
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.34.0','entries':2,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'topology':topology,'positionOnlySharedTrianglesEitherWinding':0,'ontologyTermsVerified':3,'aggregateConceptDuplicated':False,'prior3DAssetsPreserved':45,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False,'limitations':['Independent original/source conversion, metadata and CPU geometry checks only; no scientific or actual browser3D/device acceptance.']};(D/'data/deferens-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
