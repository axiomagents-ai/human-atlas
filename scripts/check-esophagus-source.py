"""Independent OBJ parser and runtime decoder; no importer functions reused."""
from pathlib import Path
import json,struct,hashlib,collections
import numpy as np
D=Path(__file__).resolve().parents[1]/'dist';H=lambda b:hashlib.sha256(b).hexdigest();records=json.loads((D/'data/esophagus.json').read_text());e=json.loads((D/'data/esophagus-evidence.json').read_text());raw=(D/e['assets'][0]['file']).read_bytes();assert H(raw)==e['assets'][0]['sha256'];size=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+size]);binary=raw[28+size:]
def array(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];width=3 if a['type']=='VEC3' else 1;return np.frombuffer(binary,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*width,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
vertices=triangles=0;topology={}
for r in records:
 b=(D/'sources/bp3d-stomach'/r['sourceFile']).read_bytes();assert H(b)==r['sourceSHA256'];v=[];n=[];faces=[]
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
 topology[r['id']]={'sourceIndexBoundaryEdges':sum(x==1 for x in edges.values()),'sourceIndexNonManifoldEdges':sum(x>2 for x in edges.values())}
 adj={i:set() for i in range(len(p))}
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 unseen=set(adj);components=[]
 while unseen:
  stack=[unseen.pop()];count=0
  while stack:
   x=stack.pop();count+=1
   for y in adj[x]&unseen:unseen.remove(y);stack.append(y)
  components.append(count)
 topology[r['id']].update(sourceIndexComponents=len(components),componentVertexCounts=sorted(components,reverse=True),sourceIndexEuler=len(p)-len(edges)+len(f),bounds=p.min(0).tolist()+p.max(0).tolist(),extentMetres=(p.max(0)-p.min(0)).tolist())

 # Exact source-coordinate equivalence is analysis only; stored indexed geometry is unchanged.
 unique,inv=np.unique(v,axis=0,return_inverse=True);cf=inv[f];ce=collections.Counter(tuple(sorted(z)) for a,b,c in cf for z in [(a,b),(b,c),(c,a)]);ca={i:set() for i in range(len(unique))}
 for a,b in ce:ca[a].add(b);ca[b].add(a)
 unseen=set(ca);cc=0
 while unseen:
  cc+=1;stack=[unseen.pop()]
  while stack:
   x=stack.pop()
   for y in ca[x]&unseen:unseen.remove(y);stack.append(y)
 topology[r['id']]['exactSourceCoordinateAnalysis']={'uniquePositions':len(unique),'components':cc,'euler':len(unique)-len(ce)+len(cf),'boundaryEdges':sum(x==1 for x in ce.values()),'nonManifoldEdges':sum(x>2 for x in ce.values()),'runtimeWelded':False}
 assert np.array_equal(np.array(r['bounds'],dtype='<f4'),np.stack([p.min(0),p.max(0)]))
 assert r['sourceConcept'] in {'FMA7131','FMA7148'}
 table=(D/'sources/bp3d-detail/isa_element_parts.txt').read_bytes();assert H(table)==e['metadata']['sha256']
 assert (r['sourceConcept']+'\t'+r['sourceName'].lower()+'\t'+r['sourceMesh']) in table.decode().splitlines();vertices+=len(p);triangles+=len(f)
assert (vertices,triangles)==(1237,2388) and len(records)==2 and all(r['reference']=='male' for r in records)
b=(D/e['preservation']['baseline']).read_bytes();assert H(b)==e['preservation']['sha256'];prior=json.loads(b)['assets'];assert len(prior)==51
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.41.0','entries':2,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'topology':topology,'earlier3DAssetsPreserved':51,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False,'limitations':['Source-index topology and extent are computational properties, not anatomical completeness, organ length, closed lumen, tissue segmentation or patent junction. Original source normals and all ordered triangles retained. No runtime welding or geometry edits.']};(D/'data/esophagus-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
