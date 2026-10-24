from pathlib import Path
import json,hashlib,struct,collections
import numpy as np
S=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n')
FILES=[('VH_F_Uterus.glb','uterus','unspecified','hra-uterus','a484956788ecc2ab05ca7720d9b33d265677e238f144cc28481aad2f7a0c9a95'),('VH_F_Fallopian_Tube_L.glb','tubes','left','hra-uterine-tube-left','5025453048a83c26393b866bc69859a255b4c38816f34ed3a196bfe7d4f33dd1'),('VH_F_Fallopian_Tube_R.glb','tubes','right','hra-uterine-tube-right','17aef41a430e068705dc21ac8ccf746a74f14f47ffc1a31908198b0b026849df')]
report={'date':'2026-10-23','references':{},'totals':{'objects':0,'positions':0,'normals':0,'triangles':0}};entries=[];hierarchy=[];geos={}
for file,group,side,sid,pin in FILES:
 raw=((S/file) if (S/file).exists() else S.parents[2]/'docs/source-archive/hra-uterus'/file).read_bytes();assert H(raw)==pin;length=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+length]);b=raw[28+length:];assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])}
 def arr(i):
  a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];dtype={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];dt=np.dtype(dtype);stride=v.get('byteStride',dt.itemsize*w);offset=v.get('byteOffset',0)+a.get('byteOffset',0);return np.ndarray((a['count'],w),dtype=dt,buffer=b,offset=offset,strides=(stride,dt.itemsize)).copy()
 refs=[]
 for i,n in enumerate(d['nodes']):
  hierarchy.append({'reference':'female','sourceFile':file,'node':i,'name':n.get('name'),'parent':parents.get(i),'children':n.get('children',[]),'mesh':n.get('mesh'),'extras':n.get('extras',{})})
  if 'mesh' not in n:continue
  mesh=d['meshes'][n['mesh']];assert len(mesh['primitives'])==1;p=mesh['primitives'][0];v=arr(p['attributes']['POSITION']);norm=arr(p['attributes']['NORMAL']);f=arr(p['indices']).reshape(-1,3).astype('<u4');assert v.shape==norm.shape and np.isfinite(v).all() and np.isfinite(norm).all() and int(f.max())<len(v)
  item={'reference':'female','sourceFile':file,'sourceNode':i,'sourceName':n.get('name'),'sourceParent':parents.get(i),'sourceMesh':n['mesh'],'sourceLabel':n.get('extras',{}).get('label'),'sourceConcept':n.get('extras',{}).get('ontologyid'),'sourceExtras':n.get('extras',{}),'vertices':len(v),'triangles':len(f),'positionSHA256':H(v.astype('<f4').tobytes()),'normalSHA256':H(norm.astype('<f4').tobytes()),'indexSHA256':H(f.tobytes()),'sourceAttributes':p['attributes'],'sourceIndices':p['indices'],'bounds':[v.min(0).tolist(),v.max(0).tolist()],'sourceId':sid}
  label=item['sourceLabel'];uncertain=item['sourceConcept'] in [None,'-',''] or label in [None,'-',''];item.update(id='ut-female-'+('u' if group=='uterus' else side[0])+'-'+str(i),side=side,sourceSide=side,role=item['sourceConcept'] if not uncertain else 'unidentified-source-object',group=group,sourceSHA256=pin,identityUncertain=uncertain)
  if not uncertain:assert item['sourceExtras']['representation_of']=='http://purl.obolibrary.org/obo/'+item['sourceConcept'].replace(':','_')
  edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));tri=v[f];zero=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0;oriented=collections.Counter()
  for face in f:
   corners=[v[k].astype('<f4').tobytes()+norm[k].astype('<f4').tobytes() for k in face];oriented[min(b''.join(corners[k:]+corners[:k]) for k in range(3))]+=1
  _,vp=np.unique(v,axis=0,return_inverse=True);wf=vp[f];we=collections.Counter(tuple(sorted((int(a),int(b)))) for face in wf for a,b in zip(face,np.roll(face,-1)))
  item.update(coordinateWeldedBoundaryEdges=sum(x==1 for x in we.values()),coordinateWeldedNonManifoldEdges=sum(x>2 for x in we.values()),coordinateWeldedUniquePositions=int(vp.max()+1),sourceIndexBoundaryEdges=sum(x==1 for x in edges.values()),sourceIndexNonManifoldEdges=sum(x>2 for x in edges.values()),maximumEdgeIncidence=max(edges.values()),repeatedIndexTriangles=sum(len(set(x))<3 for x in f.tolist()),zeroAreaConvertedTriangles=int(zero.sum()),duplicateOrientedPositionNormalTriangles=sum(x-1 for x in oriented.values()))
  geos[item['id']]=oriented;refs.append(item);entries.append(item)
 report['references'][file]={'reference':'female','sourceFile':file,'bytes':len(raw),'sha256':pin,'nodes':len(d['nodes']),'meshes':len(d['meshes']),'selected':len(refs),'positions':sum(x['vertices'] for x in refs),'normals':sum(x['vertices'] for x in refs),'triangles':sum(x['triangles'] for x in refs),'boundaryEdges':sum(x['sourceIndexBoundaryEdges'] for x in refs),'nonManifoldEdges':sum(x['sourceIndexNonManifoldEdges'] for x in refs),'coordinateWeldedBoundaryEdges':sum(x['coordinateWeldedBoundaryEdges'] for x in refs),'coordinateWeldedNonManifoldEdges':sum(x['coordinateWeldedNonManifoldEdges'] for x in refs),'bounds':[np.min([x['bounds'][0] for x in refs],axis=0).tolist(),np.max([x['bounds'][1] for x in refs],axis=0).tolist()]}
 for k in ['positions','normals','triangles']:report['totals'][k]+=report['references'][file][k]
 report['totals']['objects']+=len(refs)
overlaps=[]
for k,(x,a) in enumerate(geos.items()):
 for y,b in list(geos.items())[k+1:]:
  c=sum((a&b).values())
  if c:overlaps.append({'a':x,'b':y,'exactOrientedPositionNormalTriangles':c})
report['exactTriangleOverlaps']=overlaps
W(S/'source-hierarchy.json',hierarchy);W(S/'source-primitives.json',entries);W(S/'selected.json',entries);W(S/'audit.json',report);print(json.dumps(report,indent=2))
