from pathlib import Path
import json,hashlib,struct,collections,sys
import numpy as np
S=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n')
report={'date':'2026-10-23','references':{},'totals':{'objects':0,'positions':0,'normals':0,'triangles':0}};entries=[];allprimitives=[];hierarchy=[]
for sex,cap in [('female','F'),('male','M')]:
 file='VH_'+cap+'_Spinal_Cord.glb';raw=((S/file) if (S/file).exists() else S.parents[2]/'docs/source-archive/hra-spinal'/file).read_bytes();assert H(raw)=={'female':'d9bfc840783a415068e34b8a1a9343fff40ad03d0025fafabf74f9d8664887f8','male':'a7858d88c2237aa7d559c4c1d638923d213d2a9f46c575dea03d6ba67a9975c0'}[sex];length=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+length]);b=raw[28+length:];assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])}
 def arr(i):
  a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];dtype={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];dt=np.dtype(dtype);stride=v.get('byteStride',dt.itemsize*w);offset=v.get('byteOffset',0)+a.get('byteOffset',0);return np.ndarray((a['count'],w),dtype=dt,buffer=b,offset=offset,strides=(stride,dt.itemsize)).copy()
 geos={};refs=[]
 for i,n in enumerate(d['nodes']):
  hierarchy.append({'reference':sex,'node':i,'name':n.get('name'),'parent':parents.get(i),'children':n.get('children',[]),'mesh':n.get('mesh'),'extras':n.get('extras',{})})
  if 'mesh' not in n:continue
  mesh=d['meshes'][n['mesh']];assert len(mesh['primitives'])==1;p=mesh['primitives'][0];v=arr(p['attributes']['POSITION']);norm=arr(p['attributes']['NORMAL']);f=arr(p['indices']).reshape(-1,3).astype('<u4');assert v.shape==norm.shape and np.isfinite(v).all() and np.isfinite(norm).all() and int(f.max())<len(v)
  item={'reference':sex,'sourceFile':file,'sourceNode':i,'sourceName':n.get('name'),'sourceParent':parents.get(i),'sourceMesh':n['mesh'],'sourceLabel':n.get('extras',{}).get('label'),'sourceConcept':n.get('extras',{}).get('ontologyid'),'sourceExtras':n.get('extras',{}),'vertices':len(v),'triangles':len(f),'positionSHA256':H(v.astype('<f4').tobytes()),'normalSHA256':H(norm.astype('<f4').tobytes()),'indexSHA256':H(f.tobytes()),'sourceAttributes':p['attributes'],'sourceIndices':p['indices'],'bounds':[v.min(0).tolist(),v.max(0).tolist()]}
  allprimitives.append(item)
  label=item['sourceLabel'];group='cervical' if 'cervical' in label else 'thoracic' if 'thoracic' in label else 'lumbar' if 'lumbar' in label else 'sacral'
  assert item['sourceConcept'] and item['sourceConcept']!='-';assert item['sourceLabel'] and item['sourceLabel']!='-';item.update(id=f'sc-{sex}-{i}',side='midline',sourceSide='midline',role=item['sourceConcept'],group=group,sourceSHA256=H(raw),identityUncertain=False)
  ordinals={'first':1,'second':2,'third':3,'fourth':4,'fifth':5,'sixth':6,'seventh':7,'eighth':8,'ninth':9,'tenth':10,'eleventh':11,'twelfth':12}
  item['segmentLabel']=(label.split()[0] if group=='cervical' else dict(thoracic='T',lumbar='L',sacral='S')[group]+str(ordinals[label.split()[0]]))
  assert item['sourceExtras']['representation_of']=='http://purl.obolibrary.org/obo/'+item['sourceConcept'].replace(':','_')
  edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));tri=v[f];zero=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0
  oriented=collections.Counter()
  for face in f:
   corners=[v[k].astype('<f4').tobytes()+norm[k].astype('<f4').tobytes() for k in face];oriented[min(b''.join(corners[k:]+corners[:k]) for k in range(3))]+=1
  _,vp=np.unique(v,axis=0,return_inverse=True);wf=vp[f];we=collections.Counter(tuple(sorted((int(a),int(b)))) for face in wf for a,b in zip(face,np.roll(face,-1)))
  item.update(coordinateWeldedBoundaryEdges=sum(x==1 for x in we.values()),coordinateWeldedNonManifoldEdges=sum(x>2 for x in we.values()),coordinateWeldedUniquePositions=int(vp.max()+1))
  item.update(sourceIndexBoundaryEdges=sum(x==1 for x in edges.values()),sourceIndexNonManifoldEdges=sum(x>2 for x in edges.values()),maximumEdgeIncidence=max(edges.values()),repeatedIndexTriangles=sum(len(set(x))<3 for x in f.tolist()),zeroAreaConvertedTriangles=int(zero.sum()),duplicateOrientedPositionNormalTriangles=sum(x-1 for x in oriented.values()))
  geos[i]=oriented;refs.append(item);entries.append(item)
 overlaps=[]
 for k,(x,a) in enumerate(geos.items()):
  for y,bn in list(geos.items())[k+1:]:
   c=sum((a&bn).values())
   if c:overlaps.append({'a':x,'b':y,'exactOrientedPositionNormalTriangles':c})
 report['references'][sex]={'sourceFile':file,'bytes':len(raw),'sha256':H(raw),'nodes':len(d['nodes']),'meshes':len(d['meshes']),'selected':len(refs),'positions':sum(x['vertices'] for x in refs),'normals':sum(x['vertices'] for x in refs),'triangles':sum(x['triangles'] for x in refs),'exactTriangleOverlaps':overlaps,'boundaryEdges':sum(x['sourceIndexBoundaryEdges'] for x in refs),'nonManifoldEdges':sum(x['sourceIndexNonManifoldEdges'] for x in refs)}
 for k in ['positions','normals','triangles']:report['totals'][k]+=report['references'][sex][k]
 report['totals']['objects']+=len(refs)
W(S/'source-hierarchy.json',hierarchy);W(S/'source-primitives.json',allprimitives);W(S/'selected.json',entries);W(S/'audit.json',report);print(json.dumps(report,indent=2))
