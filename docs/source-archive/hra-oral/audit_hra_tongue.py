"""Extract/audit exact retained current HRA female tongue arrays. No source mutation."""
from pathlib import Path
import json,struct,hashlib,collections,itertools,argparse,gzip,shutil
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('/workspace/sites/human-atlas'));ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);ap.add_argument('--source',type=Path);args=ap.parse_args();O=args.out;O.mkdir(parents=True,exist_ok=True);H=lambda b:hashlib.sha256(b).hexdigest();source=args.source or O/'archive/3d-vh-f-united.glb'
if not source.exists():
 archive=args.repo/'docs/source-archive/hra-vagina/archive';parts=sorted(archive.glob('3d-vh-f-united.glb.gz.part*'));assert len(parts)==6
 gz=O/'archive/3d-vh-f-united.glb.gz';gz.parent.mkdir(parents=True,exist_ok=True);hh=hashlib.sha256()
 with gz.open('wb') as dest:
  for part in parts:
   block=part.read_bytes();hh.update(block);dest.write(block)
 assert hh.hexdigest()=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7'
 source.parent.mkdir(parents=True,exist_ok=True)
 with gzip.open(gz,'rb') as src,source.open('wb') as dest:shutil.copyfileobj(src,dest)
raw=source.read_bytes();assert H(raw)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422';n=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+n]);assert struct.unpack_from('<I',raw,24+n)[0]==0x004e4942;binary=raw[28+n:];nodes=d['nodes'];parents={c:i for i,node in enumerate(nodes) for c in node.get('children',[])};out=O/'hra-tongue';out.mkdir(exist_ok=True)
(O/'source-glb-json.bin').write_bytes(raw[20:20+n])
def a(i):
 ac=d['accessors'][i];v=d['bufferViews'][ac['bufferView']];dt={5126:'<f4',5125:'<u4',5123:'<u2'}[ac['componentType']];w={'VEC3':3,'SCALAR':1}[ac['type']];off=v.get('byteOffset',0)+ac.get('byteOffset',0);size=ac['count']*w*np.dtype(dt).itemsize;assert v.get('byteStride',w*np.dtype(dt).itemsize)==w*np.dtype(dt).itemsize and 'sparse' not in ac;return np.frombuffer(binary,dtype=dt,count=ac['count']*w,offset=off).reshape(-1,w).copy(),binary[off:off+size]
def topo(f,vertexCount):
 edges=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1);u,c=np.unique(edges,axis=0,return_counts=True);used=np.unique(f);parent=np.arange(vertexCount,dtype=np.int64)
 def root(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 for x,y in u:
  x=root(x);y=root(y)
  if x!=y:parent[y]=x
 comp=collections.Counter(root(x) for x in used);return {'usedVertices':len(used),'unreferencedVertices':vertexCount-len(used),'edges':len(u),'boundaryEdges':int(np.count_nonzero(c==1)),'nonManifoldEdges':int(np.count_nonzero(c>2)),'connectedComponentsOnUsedVertices':len(comp),'componentSizes':sorted(comp.values(),reverse=True),'eulerOnUsedVertices':len(used)-len(u)+len(f)}
records=[];ps=[];fs=[];buffers=[];glb={'asset':{'version':'2.0','generator':'Human Atlas exact HRA source selection; no geometry reduction'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[{'name':nodes[512]['name'],'children':list(range(1,6))}],'meshes':[],'accessors':[],'bufferViews':[],'buffers':[{'byteLength':0}],'materials':[d['materials'][69]]};offset=0
for k,i in enumerate(range(513,518)):
 node=nodes[i];pr=d['meshes'][node['mesh']]['primitives'][0];assert set(pr['attributes'])=={'POSITION','NORMAL'};p,pb=a(pr['attributes']['POSITION']);normal,nb=a(pr['attributes']['NORMAL']);index,ib=a(pr['indices']);f=index.reshape(-1,3).astype(np.int64);assert p.dtype==np.float32 and normal.dtype==np.float32;assert np.isfinite(p).all() and np.isfinite(normal).all();assert f.max()<len(p) and f.min()>=0
 ps.append(p);fs.append(f)
 anc=[];j=i
 while j in parents:
  j=parents[j];anc.append(j)
  assert all(t not in nodes[j] for t in ['matrix','translation','rotation','scale'])
 assert all(t not in node for t in ['matrix','translation','rotation','scale'])
 unique,inv=np.unique(p,axis=0,return_inverse=True);area=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1);fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]);windingBad=0
 # Topology checks quantify original index seams and numeric-exact coordinate equivalence; no runtime welding.
 record={'sourceNode':i,'sourceMesh':node['mesh'],'sourceName':node['name'],'sourceExtras':node.get('extras',{}),'sourcePrimitive':pr,'sourceNodeRecord':node,'sourceMeshRecord':d['meshes'][node['mesh']],'sourceMaterial':d['materials'][pr['material']],'sourceAncestorNodes':anc,'ancestorTransformsAbsent':True,'positions':len(p),'normals':len(normal),'triangles':len(f),'indexComponentType':d['accessors'][pr['indices']]['componentType'],'positionSHA256':H(pb),'normalSHA256':H(nb),'sourceIndexSHA256':H(ib),'positionBytes':len(pb),'normalBytes':len(nb),'sourceIndexBytes':len(ib),'bounds':[p.min(0).tolist(),p.max(0).tolist()],'extent':(p.max(0)-p.min(0)).tolist(),'degenerateTrianglesFloat32':int(np.count_nonzero(area==0)),'sourceIndexTopology':topo(f,len(p)),'coordinateAnalysis':{'uniquePositions':len(unique),**topo(inv[f],len(unique)),'runtimeWelded':False}}
 for attr,bytes_,ai in [('position',pb,pr['attributes']['POSITION']),('normal',nb,pr['attributes']['NORMAL']),('index',ib,pr['indices'])]:
  fn=f'{i}-{attr}.bin';(out/fn).write_bytes(bytes_);record[attr+'File']=fn;record[attr+'Accessor']=d['accessors'][ai];record[attr+'BufferView']=d['bufferViews'][d['accessors'][ai]['bufferView']]
 localpr={'attributes':{},'material':0};glb['nodes'].append({**node,'mesh':k});glb['meshes'].append({'name':node['name'],'primitives':[localpr]})
 for attr,bytes_,ai in [('POSITION',pb,pr['attributes']['POSITION']),('NORMAL',nb,pr['attributes']['NORMAL']),('indices',ib,pr['indices'])]:
  pad=(-offset)%4
  if pad:buffers.append(bytes(pad));offset+=pad
  v={'buffer':0,'byteOffset':offset,'byteLength':len(bytes_)};vi=len(glb['bufferViews']);glb['bufferViews'].append(v);ac=dict(d['accessors'][ai]);ac['bufferView']=vi;ac.pop('byteOffset',None);aci=len(glb['accessors']);glb['accessors'].append(ac)
  if attr=='indices':localpr['indices']=aci
  else:localpr['attributes'][attr]=aci
  buffers.append(bytes_);offset+=len(bytes_)
 records.append(record)
 print(i,len(p),len(f),record['coordinateAnalysis']['boundaryEdges'],record['coordinateAnalysis']['connectedComponentsOnUsedVertices'],flush=True)
# Exact cross-object coordinate triangle identity either winding.
allp=np.concatenate(ps);unique,ids=np.unique(allp,axis=0,return_inverse=True);sets=[];positionSets=[];off=0
for p,f in zip(ps,fs):
 local=ids[off:off+len(p)];off+=len(p);positionSets.append(set(local));sets.append(set(map(tuple,np.sort(local[f],axis=1).tolist())))
overlaps=[]
for i,j in itertools.combinations(range(5),2):overlaps.append({'sourceNodes':[i+513,j+513],'sharedExactCoordinatePositions':len(positionSets[i]&positionSets[j]),'sharedExactCoordinateTrianglesEitherWinding':len(sets[i]&sets[j]),'triangleIntersectionsCalculated':False})
b=b''.join(buffers);b+=bytes((-len(b))%4);glb['buffers'][0]['byteLength']=len(b);jb=json.dumps(glb,separators=(',',':')).encode();jb+=b' '*((-len(jb))%4);g=struct.pack('<4sII',b'glTF',2,28+len(jb)+len(b))+struct.pack('<II',len(jb),0x4e4f534a)+jb+struct.pack('<II',len(b),0x004e4942)+b;(out/'selected-source.glb').write_bytes(g)
report={'sourceFile':'3d-vh-f-united.glb','sourceBytes':len(raw),'sourceSHA256':H(raw),'sourceJSONSHA256':H(raw[20:20+n]),'selectedRoot':512,'sourceFrameUnchanged':True,'selectedNodes':list(range(513,518)),'records':records,'overlapAnalysis':overlaps,'selectedSourceGLB':{'file':'hra-tongue/selected-source.glb','bytes':len(g),'sha256':H(g),'originalArrayBytesPreserved':True,'materials':'original material69 remapped0; no changes','indices':'original UInt32/UInt16 kept'},'limitations':['Source surfaces and source-named papilla objects are not microscopic taste buds, muscle fibre histology, functional innervation or clinical anatomy.','Exact coordinate identity findings do not prove non-intersection, proper joins, complete closed surfaces or anatomical correctness. Surface intersection tests are not performed.','Current female assembly retains catalogue source identity; this does not establish sex-specific differences or register it to BodyParts3D male geometry.','Papilla labels are source identities only; counts and layout are not population norms or microscopic completeness.']}
(O/'hra-tongue-audit.json').write_text(json.dumps(report,indent=2)+'\n');print('GLB',len(g),H(g));print(json.dumps(overlaps,indent=2))
