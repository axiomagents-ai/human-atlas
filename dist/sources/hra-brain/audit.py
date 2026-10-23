from pathlib import Path
import json,hashlib,struct,collections,sys
import numpy as np
S=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n')
selected=['precentral_gyrus','postcentral_gyrus','superior_frontal_gyrus','superior_temporal_gyrus','cuneus','putamen','hypothalamus','corpus_callosum','pontine_tegmentum','superior_colliculus'];groups={x:'cortical' for x in selected[:5]};groups.update(putamen='deep',hypothalamus='deep',corpus_callosum='commissural',pontine_tegmentum='brainstem',superior_colliculus='brainstem')
report={'date':'2026-10-23','selectedStems':selected,'references':{},'totals':{'objects':0,'positions':0,'normals':0,'triangles':0}};entries=[];allprimitives=[];hierarchy=[]
for sex,cap in [('female','F'),('male','M')]:
 file='3d-vh-'+cap.lower()+'-allen-brain.glb';raw=((S/file) if (S/file).exists() else S.parents[2]/'docs/source-archive/hra-brain'/file).read_bytes();assert H(raw)=={'female':'c5711a1a8bc62ca930b8bcf076def15315c11f5ad9bc7901e51f698406d38dbc','male':'2b9ad5b53e40e9f0936da74f7be38d2eed15604e26358c3870a0ea13499b9a35'}[sex];length=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+length]);b=raw[28+length:];assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])}
 def arr(i):
  a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];dtype={5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']];w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];dt=np.dtype(dtype);stride=v.get('byteStride',dt.itemsize*w);offset=v.get('byteOffset',0)+a.get('byteOffset',0);return np.ndarray((a['count'],w),dtype=dt,buffer=b,offset=offset,strides=(stride,dt.itemsize)).copy()
 geos={};refs=[]
 for i,n in enumerate(d['nodes']):
  hierarchy.append({'reference':sex,'node':i,'name':n.get('name'),'parent':parents.get(i),'children':n.get('children',[]),'mesh':n.get('mesh'),'extras':n.get('extras',{})})
  if 'mesh' not in n:continue
  mesh=d['meshes'][n['mesh']];assert len(mesh['primitives'])==1;p=mesh['primitives'][0];v=arr(p['attributes']['POSITION']);norm=arr(p['attributes']['NORMAL']);f=arr(p['indices']).reshape(-1,3).astype('<u4');assert v.shape==norm.shape and np.isfinite(v).all() and np.isfinite(norm).all() and int(f.max())<len(v)
  item={'reference':sex,'sourceFile':file,'sourceNode':i,'sourceName':n.get('name'),'sourceParent':parents.get(i),'sourceMesh':n['mesh'],'sourceLabel':n.get('extras',{}).get('label'),'sourceConcept':n.get('extras',{}).get('ontologyid'),'sourceExtras':n.get('extras',{}),'vertices':len(v),'triangles':len(f),'positionSHA256':H(v.astype('<f4').tobytes()),'normalSHA256':H(norm.astype('<f4').tobytes()),'indexSHA256':H(f.tobytes()),'sourceAttributes':p['attributes'],'sourceIndices':p['indices'],'bounds':[v.min(0).tolist(),v.max(0).tolist()]}
  allprimitives.append(item)
  stem=next((x for x in selected if n['name'] in ['Allen_'+x+'_L','Allen_'+x+'_R']),None)
  if stem is None:continue
  side=n['name'][-1].lower();assert item['sourceConcept'] and item['sourceConcept']!='-';assert item['sourceLabel'] and item['sourceLabel']!='-';item.update(id=f'br-{sex}-{i}',side=side,sourceSide=side,role=stem+'-'+side,group=groups[stem],sourceSHA256=H(raw),identityUncertain=False)
  edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));tri=v[f];zero=np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0
  oriented=collections.Counter()
  for face in f:
   corners=[v[k].astype('<f4').tobytes()+norm[k].astype('<f4').tobytes() for k in face];oriented[min(b''.join(corners[k:]+corners[:k]) for k in range(3))]+=1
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
W(S/'full-source-hierarchy.json',hierarchy);W(S/'full-source-primitives.json',allprimitives);W(S/'selected.json',entries);W(S/'audit.json',report);print(json.dumps(report,indent=2))
