from pathlib import Path
import json,struct,hashlib,collections
import numpy as np
P=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();out={};catalogue=[]
for sex,c in [('female','F'),('male','M')]:
 raw=(P/f'NIH_{c}_Lymph_Node.glb').read_bytes();sz=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+sz]);bin=raw[28+sz:];parents={child:i for i,n in enumerate(doc['nodes']) for child in n.get('children',[])}
 def rd(i):
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];dt=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];return np.ndarray((a['count'],w),dtype=dt,buffer=bin,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',w*dt.itemsize),dt.itemsize)).copy()
 records=[];sets=[]
 for ni,node in enumerate(doc['nodes']):
  if 'mesh' not in node:continue
  for pi,pr in enumerate(doc['meshes'][node['mesh']]['primitives']):
   p=rd(pr['attributes']['POSITION']);n=rd(pr['attributes']['NORMAL']);f=rd(pr['indices']).astype('<u4').reshape(-1,3)
   assert f.max()<len(p) and len(n)==len(p)
   edges=collections.Counter(tuple(sorted((int(a),int(b)))) for tri in f for a,b in zip(tri,np.roll(tri,-1)))
   tris=[min(b''.join((p[j].tobytes()+n[j].tobytes()) for j in np.roll(tri,k)) for k in range(3)) for tri in f];st=set(tris);sets.append((ni,st))
   rec={'reference':sex,'sourceNode':ni,'sourceMesh':node['mesh'],'primitive':pi,'name':node.get('name'),'extras':node.get('extras'),'parent':parents.get(ni),'attributes':pr['attributes'],'material':pr.get('material'),'vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexUInt32SHA256':H(f.tobytes()),'bounds':[p.min(0).tolist(),p.max(0).tolist()],'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'degenerateTriangles':int(np.sum(np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)==0)),'duplicateOrientedPNtriangles':len(tris)-len(st),'finite':bool(np.isfinite(p).all() and np.isfinite(n).all())};records.append(rec)
 overlaps=[{'a':a,'b':b,'triangles':len(x&y)} for j,(a,x) in enumerate(sets) for b,y in sets[j+1:] if x&y]
 out[sex]={'nodes':doc['nodes'],'asset':doc['asset'],'extensionsUsed':doc.get('extensionsUsed',[]),'transformNodes':[i for i,n in enumerate(doc['nodes']) if any(k in n for k in ['matrix','translation','rotation','scale'])],'images':len(doc.get('images',[])),'records':records,'overlaps':overlaps,'totals':{'objects':len(records),'vertices':sum(x['vertices'] for x in records),'triangles':sum(x['triangles'] for x in records)}}
(P/'audit.json').write_text(json.dumps(out,indent=2));print(json.dumps({s:{'totals':x['totals'],'transforms':x['transformNodes'],'records':x['records'],'overlaps':x['overlaps']} for s,x in out.items()},indent=2))
