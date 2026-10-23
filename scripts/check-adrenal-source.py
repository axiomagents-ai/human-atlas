"""Independent OBJ parser and runtime decoder; no importer functions reused."""
from pathlib import Path
import json,struct,hashlib,collections,subprocess,sys
import numpy as np
D=Path(__file__).resolve().parents[1]/'dist';H=lambda b:hashlib.sha256(b).hexdigest();records=json.loads((D/'data/adrenal.json').read_text());e=json.loads((D/'data/adrenal-evidence.json').read_text());raw=(D/e['assets'][0]['file']).read_bytes();assert H(raw)==e['assets'][0]['sha256'];size=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+size]);binary=raw[28+size:]
def array(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];width=3 if a['type']=='VEC3' else 1;return np.frombuffer(binary,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*width,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
vertices=triangles=0;topology={}
for r in records:
 b=(D/'sources/bp3d-adrenal'/r['sourceFile']).read_bytes();assert H(b)==r['sourceSHA256'];v=[];n=[];faces=[]
 for line in b.decode().splitlines():
  x=line.split()
  if not x:continue
  if x[0]=='v':v.append(list(map(float,x[1:])))
  elif x[0]=='vn':n.append(list(map(float,x[1:])))
  elif x[0]=='f':
   assert len(x)==4 and all(a.split('/')[0]==a.split('/')[-1] for a in x[1:]);faces.append([int(a.split('/')[0])-1 for a in x[1:]])
 v=np.array(v,dtype='<f8');n=np.array(n,dtype='<f8');f=np.array(faces,dtype='<u4');p=np.column_stack([v[:,0]/1000,v[:,2]/1000,-v[:,1]/1000]).astype('<f4');normal=np.column_stack([n[:,0],n[:,2],-n[:,1]]).astype('<f4')
 # Multiplication/division can differ in Float64 before Float32; the source conversion contract is multiplication.
 p=(v[:,[0,2,1]]*np.array([.001,.001,-.001])).astype('<f4')
 node=next(x for x in d['nodes'] if x['name']==r['id']);pr=d['meshes'][node['mesh']]['primitives'][0]
 for a,expected,k in [(pr['attributes']['POSITION'],p,'positionSHA256'),(pr['attributes']['NORMAL'],normal,'normalSHA256'),(pr['indices'],f.reshape(-1,1),'indexSHA256')]:
  actual=array(a);assert actual.tobytes()==expected.tobytes() and H(actual.tobytes())==r[k],(r['id'],k)
 assert H(v.tobytes())==r['sourcePositionFloat64SHA256'] and H(n.tobytes())==r['sourceNormalFloat64SHA256'];assert np.isfinite(p).all() and np.isfinite(normal).all() and f.max()<len(p)
 edges=collections.Counter(tuple(sorted(z)) for a,b,c in faces for z in [(a,b),(b,c),(c,a)]);assert all(v<=2 for v in edges.values());assert len(set(tuple(x) for x in faces))==len(faces);assert np.all(np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)>0)
 topology[r['id']]={'sourceIndexBoundaryEdges':sum(x==1 for x in edges.values()),'sourceIndexNonManifoldEdges':sum(x>2 for x in edges.values())};vertices+=len(p);triangles+=len(f)
assert (vertices,triangles)==(3149,6290) and len(records)==2 and all(r['reference']=='male' for r in records)
b=(D/e['preservation']['baseline']).read_bytes();assert H(b)==e['preservation']['sha256'];prior=json.loads(b)['assets'];assert len(prior)==35
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.26.0','entries':2,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'topology':topology,'earlier3DAssetsPreserved':35,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False};(D/'data/adrenal-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))

# Independently retained source topology/overlap and ontology identities.
S=D/'sources/bp3d-adrenal'
subprocess.run([sys.executable,str(S/'audit.py')],check=True,capture_output=True)
audit=json.loads((S/'audit.json').read_text());assert audit['exactTriangleOverlaps']==[]
for entry in audit['entries']:
 assert entry['zeroAreaConvertedTriangles']==entry['duplicateOrientedPositionNormalTriangles']==entry['repeatedIndexTriangles']==0
for term in json.loads((S/'ontology-check.json').read_text()):
 response=(S/'ontology'/(term['curie'].replace(':','-')+'.json')).read_bytes();assert H(response)==term['sha256']
 assert len(term['terms'])==1 and term['terms'][0]['isObsolete'] is False
assert {r['sourceConcept'] for r in records}=={'FMA15630','FMA15629'}
