"""Independent raw OBJ/metadata and GLB decoder; no importer functions reused."""
from pathlib import Path
from collections import Counter
import csv,json,struct,hashlib
import numpy as np
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/bp3d-testis';A=ROOT/'docs/source-archive/bp3d-testis';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
PINS={'FJ3138.obj':'bb9e548f7059fb21370b8c9612ce10fe70aa9b96945c1faea33d7cc9ed113639','FJ3142.obj':'1dc84c4d16139902662f08c97bc2581cb698cf8411855bcca5474e154f4ad86e'}
e=J(D/'data/testis-evidence.json');records=J(D/'data/testis.json');manifest=J(S/'delivery-manifest.json')
for section,base in [('deployEvidence',S),('archiveOnly',A)]:
 for x in manifest[section]:
  b=(base/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'],x['file']
assert len(records)==2 and {r['sourceConcept'] for r in records}=={'FMA7211','FMA7212'}
raw=(D/e['assets'][0]['file']).read_bytes();assert H(raw)==e['assets'][0]['sha256'];assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bn,bkind=struct.unpack_from('<II',raw,20+size);assert bkind==0x004e4942 and bn==len(raw)-size-28;d=json.loads(raw[20:20+size]);binary=raw[28+size:]
assert len(d['nodes'])==len(d['meshes'])==2 and not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
def arr(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];width=3 if a['type']=='VEC3' else 1;assert not a.get('sparse') and not a.get('normalized') and not v.get('byteStride');return np.frombuffer(binary,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*width,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
table=list(csv.DictReader((A/'isa_element_parts.txt').open(),delimiter='\t'));assert {x['element file id'] for x in table if x['concept id']=='FMA7210'}=={'FJ3138','FJ3142'}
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
 assert {x['element file id'] for x in table if x['concept id']==r['sourceConcept']}=={r['sourceMesh']};assert r['sourceSide']==r['group']==('left' if r['sourceConcept']=='FMA7212' else 'right') and r['reference']=='male' and not r['identityUncertain']
 v=np.array(v,dtype='<f8');n=np.array(n,dtype='<f8');f=np.array(faces,dtype='<u4');p=(v[:,[0,2,1]]*np.array([.001,.001,-.001])).astype('<f4');normal=np.column_stack([n[:,0],n[:,2],-n[:,1]]).astype('<f4');assert len(v)==len(n)==r['vertices'] and len(f)==r['triangles']
 node=next(x for x in d['nodes'] if x['name']==r['id']);pr=d['meshes'][node['mesh']]['primitives'][0];assert set(pr['attributes'])=={'POSITION','NORMAL'}
 for a,expected,key in [(pr['attributes']['POSITION'],p,'positionSHA256'),(pr['attributes']['NORMAL'],normal,'normalSHA256'),(pr['indices'],f.reshape(-1,1),'indexSHA256')]:
  actual=arr(a);assert actual.tobytes()==expected.tobytes() and H(actual.tobytes())==r[key]
 assert H(v.tobytes())==r['sourcePositionFloat64SHA256'] and H(n.tobytes())==r['sourceNormalFloat64SHA256'];assert np.isfinite(p).all() and np.isfinite(normal).all() and f.max()<len(p) and len(np.unique(p,axis=0))==len(p)
 for key,value in [('source_file',r['sourceFile']),('source_node',None),('source_name',r['sourceName']),('reference','male'),('tissue_group',r['group']),('source_side',r['sourceSide'])]:assert node['extras'][key]==value
 assert np.all(np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)>0)
 edges=Counter(tuple(sorted(z)) for a,b,c in faces for z in [(a,b),(b,c),(c,a)]);assert all(z==2 for z in edges.values()) and len(v)-len(edges)+len(f)==2
 # Position-only keys deliberately ignore source normal and winding differences.
 pc=Counter(b''.join(sorted(p[k].tobytes() for k in face)) for face in f);assert max(pc.values())==1;positionCounters[r['id']]=pc
 topology[r['id']]={'sourceIndexBoundaryEdges':sum(z==1 for z in edges.values()),'sourceIndexNonManifoldEdges':sum(z>2 for z in edges.values()),'positionOnlyDuplicateTrianglesEitherWinding':sum(z-1 for z in pc.values()),'eulerCharacteristic':len(v)-len(edges)+len(f)};vertices+=len(p);triangles+=len(f)
assert not (positionCounters[records[0]['id']] & positionCounters[records[1]['id']])
assert (vertices,triangles)==(215,422)
terms=J(S/'ontology-check.json');assert {t['curie'] for t in terms}=={'FMA:7210','FMA:7211','FMA:7212'}
for t in terms:
 raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['is_obsolete'] is False and actual[0]['label']==t['terms'][0]['label'] and actual[0]['iri']==t['terms'][0]['iri']
for r in records:assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'].replace('FMA','FMA:'))
b=(D/e['preservation']['baseline']).read_bytes();assert H(b)==e['preservation']['sha256'];prior=json.loads(b)['assets'];assert len(prior)==43
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.32.0','entries':2,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'topology':topology,'positionOnlySharedTrianglesEitherWinding':0,'ontologyTermsVerified':3,'aggregateConceptDuplicated':False,'prior3DAssetsPreserved':43,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False,'limitations':['Independent original/source conversion, metadata and CPU geometry checks only; no scientific or actual browser3D/device acceptance.']};(D/'data/testis-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
