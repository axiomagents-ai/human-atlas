"""Exact retained HRA laryngeal cartilage selection. No geometry, array or material-value edits.
Run from any directory: python audit_larynx.py --repo /workspace/sites/human-atlas
Original 374MB assembly is reconstructed in memory only. Seal manifest after the independent verifier.
"""
from pathlib import Path
import argparse,collections,copy,gzip,hashlib,json,struct
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('/workspace/sites/human-atlas'));ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);a=ap.parse_args();R=a.repo;O=a.out;O.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest();save=lambda p,d:p.write_text(json.dumps(d,indent=2)+'\n')
parts=sorted((R/'docs/source-archive/hra-vagina/archive').glob('3d-vh-f-united.glb.gz.part*'));assert len(parts)==6
gz=b''.join(p.read_bytes() for p in parts);assert H(gz)=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7';original=gzip.decompress(gz);del gz
assert len(original)==374505632 and H(original)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422';assert struct.unpack_from('<III',original)==(0x46546c67,2,len(original))
n,kind=struct.unpack_from('<II',original,12);assert kind==0x4e4f534a;assert H(original[20:20+n])=='452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08';d=json.loads(original[20:20+n]);assert struct.unpack_from('<I',original,24+n)[0]==0x004e4942;binary=memoryview(original)[28+n:]
nodes=d['nodes'];parents={c:i for i,node in enumerate(nodes) for c in node.get('children',[])};chosen=[929,930,931,932,933,935,936];containers=[926,927,928,934];node_order=sorted(chosen+containers);node_map={v:i for i,v in enumerate(node_order)}
assert nodes[926]['name']=='VH_F_larynx';assert nodes[927]['name']=='VH_F_laryngeal_cartilage';assert nodes[928]['name']=='VH_F_arytenoid_cartilage';assert nodes[934]['name']=='VH_F_corniculate_cartilage'
material_ids=sorted({p['material'] for i in chosen for p in d['meshes'][nodes[i]['mesh']]['primitives']});assert material_ids==[86];mat_map={v:i for i,v in enumerate(material_ids)}
assert set(d['materials'][86])=={'name','pbrMetallicRoughness'} and d['materials'][86]['name']=='cartilage_mat';assert not d.get('textures') and not d.get('images')
for i in node_order:
 j=i
 while True:
  assert all(k not in nodes[j] for k in ['matrix','translation','rotation','scale'])
  if j not in parents:break
  j=parents[j]
model={'asset':{'version':'2.0','generator':'Human Atlas exact retained HRA laryngeal cartilage selection; geometry unchanged'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[],'meshes':[],'materials':[copy.deepcopy(d['materials'][i]) for i in material_ids],'accessors':[],'bufferViews':[],'buffers':[{'byteLength':0}]};blob=bytearray();records=[];widths={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4};types={5123:'<u2',5125:'<u4',5126:'<f4'}
def decode(index):
 ac=d['accessors'][index];v=d['bufferViews'][ac['bufferView']];assert v.get('buffer',0)==0 and 'sparse' not in ac;w=widths[ac['type']];dt=np.dtype(types[ac['componentType']]);assert v.get('byteStride',w*dt.itemsize)==w*dt.itemsize;off=v.get('byteOffset',0)+ac.get('byteOffset',0);size=ac['count']*w*dt.itemsize;assert ac.get('byteOffset',0)+size<=v['byteLength'];b=bytes(binary[off:off+size]);assert len(b)==size;return np.frombuffer(b,dtype=dt).reshape(-1,w),b

def topology(f,vertices):
 edges=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1);u,counts=np.unique(edges,axis=0,return_counts=True);used=np.unique(f);parent=np.arange(vertices)
 def root(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 for x,y in u:
  x=root(x);y=root(y)
  if x!=y:parent[y]=x
 sizes=collections.Counter(root(x) for x in used)
 return {'usedVertices':len(used),'unreferencedVertices':vertices-len(used),'edges':len(u),'boundaryEdges':int((counts==1).sum()),'nonManifoldEdges':int((counts>2).sum()),'components':len(sizes),'componentSizes':sorted(sizes.values(),reverse=True),'euler':len(used)-len(u)+len(f)}
for i in node_order:
 node=copy.deepcopy(nodes[i])
 if 'children' in node:
  assert all(c in node_map for c in node['children']);node['children']=[node_map[c] for c in node['children']]
 if 'mesh' in node:
  mi=node['mesh'];mesh=copy.deepcopy(d['meshes'][mi]);assert len(mesh['primitives'])==1;pr=mesh['primitives'][0];source_pr=copy.deepcopy(pr);assert pr.get('mode',4)==4 and set(pr['attributes'])=={'POSITION','NORMAL','COLOR_0'};assert d['accessors'][pr['indices']]['componentType']==5123;assert not mesh.get('weights') and 'targets' not in pr;pr['material']=mat_map[pr['material']];arrays={};meta={}
  for key,ai in [*source_pr['attributes'].items(),('indices',source_pr['indices'])]:
   ac=copy.deepcopy(d['accessors'][ai]);view=copy.deepcopy(d['bufferViews'][ac['bufferView']]);arr,b=decode(ai);assert np.isfinite(arr).all();arrays[key]=arr;file=f'{i}-{key}.bin';(O/file).write_bytes(b);meta[key]={'file':file,'bytes':len(b),'sha256':H(b),'sourceAccessorIndex':ai,'sourceAccessor':copy.deepcopy(ac),'sourceBufferView':copy.deepcopy(view)}
   blob.extend(bytes((-len(blob))%4));view['buffer']=0;view['byteOffset']=len(blob);view['byteLength']=len(b);view.pop('byteStride',None);ac.pop('byteOffset',None);blob.extend(b);ac['bufferView']=len(model['bufferViews']);model['bufferViews'].append(view);mapped=len(model['accessors']);model['accessors'].append(ac)
   if key=='indices':pr['indices']=mapped
   else:pr['attributes'][key]=mapped
  p=arrays['POSITION'];f=arrays['indices'].reshape(-1,3).astype(np.int64);assert arrays['NORMAL'].shape==p.shape and arrays['COLOR_0'].shape==(len(p),4);assert f.min()>=0 and f.max()<len(p)
  unique,inv=np.unique(p,axis=0,return_inverse=True);area=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1);anc=[];j=i
  while j in parents:j=parents[j];anc.append(j)
  label=nodes[i]['extras']['label'];side='right' if label.startswith('Right ') else 'left' if label.startswith('Left ') else None
  records.append({'sourceNode':i,'sourceMesh':mi,'sourceName':nodes[i]['name'],'sourceNodeRecord':nodes[i],'sourceMeshRecord':d['meshes'][mi],'sourceAncestors':anc,'ancestorTransformsAbsent':True,'sourceExtras':nodes[i]['extras'],'sideFromExactSourceLabel':side,'sourceMaterialIndex':source_pr['material'],'sourceMaterial':d['materials'][source_pr['material']],'positions':len(p),'triangles':len(f),'indexComponentType':d['accessors'][source_pr['indices']]['componentType'],'attributes':meta,'bounds':[p.min(0).tolist(),p.max(0).tolist()],'degenerateTrianglesFloat32':int((area==0).sum()),'indexedTopology':topology(f,len(p)),'exactCoordinateTopology':{'uniquePositions':len(unique),**topology(inv[f],len(unique)),'runtimeWelded':False}})
  node['mesh']=len(model['meshes']);model['meshes'].append(mesh)
 model['nodes'].append(node)
blob.extend(bytes((-len(blob))%4));model['buffers'][0]['byteLength']=len(blob);js=json.dumps(model,separators=(',',':')).encode();js+=b' '*((-len(js))%4);selected=struct.pack('<III',0x46546c67,2,12+8+len(js)+8+len(blob))+struct.pack('<II',len(js),0x4e4f534a)+js+struct.pack('<II',len(blob),0x004e4942)+blob;(O/'selected-source.glb').write_bytes(selected)
report={'source':'HRA united-female v1.10 retained assembly','sourceGLBSHA256':H(original),'sourceGLBBytes':len(original),'sourceJSONSHA256':H(original[20:20+n]),'sourceAssemblyDOI':'https://doi.org/10.48539/HBM637.DWBM.744','sourceAssemblyCreationDate':'2026-06-15','graphCreationDate':'2026-06-09','sourceCreators':['Kristen Browne','Heidi Schlehlein'],'licence':'CC BY 4.0','dedicatedLarynxModelMetadataAcquired':False,'sourceRootNode':926,'sourceLarynxNode':926,'objects':len(records),'positions':sum(r['positions'] for r in records),'triangles':sum(r['triangles'] for r in records),'records':records,'sourceHierarchy':{str(i):nodes[i] for i in node_order},'selectedSourceGLB':{'file':'selected-source.glb','bytes':len(selected),'sha256':H(selected),'allSourceAttributesAndOrderedIndicesByteIdentical':True,'sourceMaterialsPreserved':True,'sourceTexturesPresent':False,'selectedHierarchyPreservedWithExcludedSiblingBranches':True},'checks':{'sourceAndCompressedPins':True,'allAttributesFinite':True,'allIndicesInRange':True,'sourceTransformsAbsent':True,'triangleIntersectionsCalculated':False,'microscopicRegistration':False,'functionalMotionTested':False},'limitations':['Seven source-named cartilage objects do not establish a complete larynx, vocal folds, mucosal layers, muscles, nerves, vessels, joints or phonation/swallowing mechanics.','Cartilage source naming, the common material name and vertex colours do not independently type cartilage histology or cell populations.','Original shared coordinates, hierarchy, ordered indices and all POSITION/NORMAL/COLOR_0 bytes are retained without registration, welding, reduction or repair.','Source-index/exact-coordinate topology counts are numerical descriptions, not biological join, patency, motion or nonintersection findings.','Source left/right labels are retained; independent laterality, anatomical registration, female population coverage and target-device/scientific acceptance remain open.','Original VH_F_epiglotic_cartilage spelling and glb_file_of_single_organs strings are retained metadata. A dedicated older larynx file or its complete metadata is not claimed acquired.','Upstream assembly review does not approve Human Atlas.']};save(O/'audit.json',report)
inventory=[{'id':'lx-female-'+str(r['sourceNode']),'name':r['sourceExtras']['label'],'sourceName':r['sourceName'],'sourceConcept':r['sourceExtras']['ontologyid'],'reference':'female','side':r['sideFromExactSourceLabel'],'region':'larynx-cartilage','sourceNode':r['sourceNode'],'sourceMesh':r['sourceMesh'],'vertices':r['positions'],'triangles':r['triangles'],'sourceIndexComponentType':r['indexComponentType'],'sourceMaterialIndex':r['sourceMaterialIndex'],'bounds':r['bounds'],'ancestorTransformsAbsent':True,'sourceAttributeHashes':{k:v['sha256'] for k,v in r['attributes'].items()}} for r in records];save(O/'inventory.json',inventory)
print(json.dumps({'objects':len(records),'positions':report['positions'],'triangles':report['triangles'],'selectedSourceGLB':report['selectedSourceGLB'],'attributes':['POSITION','NORMAL','COLOR_0','indices']}))
