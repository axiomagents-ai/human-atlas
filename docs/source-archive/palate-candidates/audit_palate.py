"""Audit/extract exact retained female HRA palate and selected oral-lining surfaces; no geometry alteration.
Run from any directory: python audit_palate.py --repo /workspace/sites/human-atlas
Source chunks remain authoritative; reconstructed full source stays in memory only.
"""
from pathlib import Path
import argparse,collections,copy,gzip,hashlib,json,struct
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('/workspace/sites/human-atlas'));ap.add_argument('--out',type=Path,default=Path(__file__).resolve().parent);args=ap.parse_args();R=args.repo;O=args.out;O.mkdir(parents=True,exist_ok=True);H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_text());save=lambda p,d:p.write_text(json.dumps(d,indent=2)+'\n')
archive=R/'docs/source-archive/hra-vagina/archive';parts=sorted(archive.glob('3d-vh-f-united.glb.gz.part*'));assert len(parts)==6
compressed=b''.join(p.read_bytes() for p in parts);assert H(compressed)=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7';raw=gzip.decompress(compressed);del compressed
assert len(raw)==374505632 and H(raw)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422';assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,jtype=struct.unpack_from('<II',raw,12);assert jtype==0x4e4f534a;d=json.loads(raw[20:20+n]);assert H(raw[20:20+n])=='452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08';assert struct.unpack_from('<I',raw,24+n)[0]==0x004e4942;binary=memoryview(raw)[28+n:]
nodes=d['nodes'];parents={child:i for i,node in enumerate(nodes) for child in node.get('children',[])};chosen=[504,506,507,508,519,521];containers=[493,505,518,520];node_order=[493,504,505,506,507,508,518,519,520,521];node_map={v:i for i,v in enumerate(node_order)};material_ids=[3,67,68,70];mat_map={v:i for i,v in enumerate(material_ids)}
assert nodes[493]['name']=='VH_F_mouth' and nodes[505]['name']=='VH_F_frenulum_of_lip' and nodes[518]['name']=='VH_F_secondary_palate' and nodes[520]['name']=='VH_F_soft_palate';assert 'textures' not in d and 'images' not in d
for i in node_order:
 assert all(k not in nodes[i] for k in ['translation','rotation','scale','matrix'])
 j=i
 while j in parents:
  j=parents[j];assert all(k not in nodes[j] for k in ['translation','rotation','scale','matrix'])
for i in material_ids:assert set(d['materials'][i]).issubset({'name','pbrMetallicRoughness','alphaMode'}) and set(d['materials'][i]['pbrMetallicRoughness']).issubset({'baseColorFactor','metallicFactor','roughnessFactor'})
model={'asset':{'version':'2.0','generator':'Human Atlas exact retained HRA palate-and-oral-lining selection; geometry unchanged'},'scene':0,'scenes':[{'nodes':[0]}],'nodes':[],'meshes':[],'materials':[copy.deepcopy(d['materials'][i]) for i in material_ids],'accessors':[],'bufferViews':[],'buffers':[{'byteLength':0}]};payload=bytearray();records=[]
width={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4};dtype={5123:'<u2',5125:'<u4',5126:'<f4'}
def accessor(ai):
 ac=d['accessors'][ai];v=d['bufferViews'][ac['bufferView']];assert v.get('buffer',0)==0 and 'sparse' not in ac;w=width[ac['type']];dt=np.dtype(dtype[ac['componentType']]);assert v.get('byteStride',w*dt.itemsize)==w*dt.itemsize;offset=v.get('byteOffset',0)+ac.get('byteOffset',0);size=ac['count']*w*dt.itemsize;assert ac.get('byteOffset',0)+size<=v['byteLength'];b=bytes(binary[offset:offset+size]);return np.frombuffer(b,dtype=dt).reshape(-1,w),b

def topology(f,vertices):
 edges=np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1);u,count=np.unique(edges,axis=0,return_counts=True);used=np.unique(f);parent=np.arange(vertices)
 def root(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 for a,b in u:
  a=root(a);b=root(b)
  if a!=b:parent[b]=a
 components=collections.Counter(root(x) for x in used)
 return {'usedVertices':len(used),'unreferencedVertices':vertices-len(used),'edges':len(u),'boundaryEdges':int((count==1).sum()),'nonManifoldEdges':int((count>2).sum()),'components':len(components),'componentSizes':sorted(components.values(),reverse=True),'euler':len(used)-len(u)+len(f)}
for i in node_order:
 node=copy.deepcopy(nodes[i])
 if 'children' in node:node['children']=[node_map[c] for c in node['children'] if c in node_map]
 if 'mesh' in node:
  original_mesh=node['mesh'];mesh=copy.deepcopy(d['meshes'][original_mesh]);assert len(mesh['primitives'])==1;pr=mesh['primitives'][0];assert pr.get('mode',4)==4 and set(pr['attributes'])=={'POSITION','NORMAL'};source_pr=copy.deepcopy(pr);array_records={};arrays={};pr['material']=mat_map[pr['material']]
  for name,ai in [*source_pr['attributes'].items(),('indices',source_pr['indices'])]:
   ac=copy.deepcopy(d['accessors'][ai]);view=copy.deepcopy(d['bufferViews'][ac['bufferView']]);arr,b=accessor(ai);assert np.isfinite(arr).all();arrays[name]=arr;file=f'{i}-{name}.bin';(O/file).write_bytes(b);array_records[name]={'file':file,'sha256':H(b),'bytes':len(b),'sourceAccessorIndex':ai,'sourceAccessor':copy.deepcopy(ac),'sourceBufferView':copy.deepcopy(view)}
   # Copy exact contiguous accessor bytes. Original views span much of the assembly; repoint only offsets/references.
   view_bytes=b;payload.extend(bytes((-len(payload))%4));view['byteOffset']=len(payload);view['byteLength']=len(b);view['buffer']=0;view.pop('byteStride',None);ac.pop('byteOffset',None);payload.extend(view_bytes);ac['bufferView']=len(model['bufferViews']);model['bufferViews'].append(view);mapped=len(model['accessors']);model['accessors'].append(ac)
   if name=='indices':pr['indices']=mapped
   else:pr['attributes'][name]=mapped
  p=arrays['POSITION'];f=arrays['indices'].reshape(-1,3).astype(np.int64);assert arrays['NORMAL'].shape==p.shape;assert f.min()>=0 and f.max()<len(p);unique,inv=np.unique(p,axis=0,return_inverse=True);area=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1)
  ancestry=[];j=i
  while j in parents:j=parents[j];ancestry.append(j)
  records.append({'sourceNode':i,'sourceMesh':original_mesh,'sourceName':nodes[i]['name'],'sourceNodeRecord':nodes[i],'sourceMeshRecord':d['meshes'][original_mesh],'sourceAncestors':ancestry,'ancestorTransformsAbsent':True,'sourceExtras':nodes[i].get('extras',{}),'sourceMaterialIndex':source_pr['material'],'sourceMaterial':d['materials'][source_pr['material']],'positions':len(p),'triangles':len(f),'indexComponentType':d['accessors'][source_pr['indices']]['componentType'],'attributes':array_records,'bounds':[p.min(0).tolist(),p.max(0).tolist()],'degenerateTrianglesFloat32':int((area==0).sum()),'indexedTopology':topology(f,len(p)),'exactCoordinateTopology':{'uniquePositions':len(unique),**topology(inv[f],len(unique)),'runtimeWelded':False}})
  node['mesh']=len(model['meshes']);model['meshes'].append(mesh)
 model['nodes'].append(node)
payload.extend(bytes((-len(payload))%4));model['buffers'][0]['byteLength']=len(payload);js=json.dumps(model,separators=(',',':')).encode();js+=b' '*((-len(js))%4);selected=struct.pack('<III',0x46546c67,2,12+8+len(js)+8+len(payload))+struct.pack('<II',len(js),0x4e4f534a)+js+struct.pack('<II',len(payload),0x004e4942)+payload;(O/'selected-source.glb').write_bytes(selected)
# Independently decode the selected document and compare each exact array byte slice.
sn=struct.unpack_from('<I',selected,12)[0];sd=json.loads(selected[20:20+sn]);sb=selected[28+sn:]
for ri,record in enumerate(records):
 pr=sd['meshes'][ri]['primitives'][0]
 for name,meta in record['attributes'].items():
  ai=pr['indices'] if name=='indices' else pr['attributes'][name];ac=sd['accessors'][ai];v=sd['bufferViews'][ac['bufferView']];offset=v['byteOffset']+ac.get('byteOffset',0);assert H(sb[offset:offset+meta['bytes']])==meta['sha256']
 assert sd['materials'][pr['material']]==record['sourceMaterial']
report={'source':'HRA united-female v1.10 retained assembly','sourceGLBSHA256':H(raw),'sourceGLBBytes':len(raw),'sourceJSONSHA256':H(raw[20:20+n]),'sourceAssemblyDOI':'https://doi.org/10.48539/HBM637.DWBM.744','sourceAssemblyCreationDate':'2026-06-15','graphCreationDate':'2026-06-09','sourceCreators':['Kristen Browne','Heidi Schlehlein'],'licence':'CC BY 4.0','dedicatedMouthModelMetadataAcquired':False,'sourceRootNode':493,'sourceMouthNode':493,'objects':len(records),'positions':sum(r['positions'] for r in records),'triangles':sum(r['triangles'] for r in records),'records':records,'sourceHierarchy':{str(i):nodes[i] for i in node_order},'selectedSourceGLB':{'file':'selected-source.glb','bytes':len(selected),'sha256':H(selected),'allSourceAttributesAndOrderedIndicesByteIdentical':True,'sourceMaterialsPreserved':True,'sourceTexturesPresent':False,'selectedHierarchyPreservedWithExcludedSiblingBranches':True},'checks':{'sourceAndCompressedPins':True,'allAttributesFinite':True,'allIndicesInRange':True,'allOriginalArrayByteHashesMatchedSelectedGLB':True,'sourceTransformsAbsent':True,'triangleIntersectionsCalculated':False,'microscopicRegistration':False,'ductPatencyTested':False},'limitations':['Six selected source-named palate/oral-lining objects do not establish complete mucosal coverage, a segmented bony palate, all soft-palate muscles, microscopic layers, nerves, vessels, functional movement, patency or scientific acceptance.','Source regional labels and ontology assignments are retained identity fields, not independent anatomical validation.','Original shared coordinates are preserved without registration, welding, mirroring or repair. Topology counts are source-mesh descriptions, not anatomical completeness findings.','Current female-named assembly does not establish sex-specific oral anatomy or spatial registration to older female overview or BodyParts3D male geometry.','All surfaces remain draft source candidates until independent scientific/device review; upstream assembly review is not Human Atlas approval.']};save(O/'audit.json',report)
inventory=[{'id':'pl-female-'+str(r['sourceNode']),'name':r['sourceExtras']['label'],'sourceName':r['sourceName'],'sourceConcept':r['sourceExtras']['ontologyid'],'reference':'female','side':None,'region':'palate' if r['sourceNode'] in [519,521] else 'oral-lining','sourceNode':r['sourceNode'],'sourceMesh':r['sourceMesh'],'vertices':r['positions'],'triangles':r['triangles'],'sourceIndexComponentType':r['indexComponentType'],'sourceMaterialIndex':r['sourceMaterialIndex'],'bounds':r['bounds'],'ancestorTransformsAbsent':r['ancestorTransformsAbsent'],'sourceAttributeHashes':{k:v['sha256'] for k,v in r['attributes'].items()}} for r in records];save(O/'inventory.json',inventory)
files=[{'file':str(p.relative_to(O)),'bytes':p.stat().st_size,'sha256':H(p.read_bytes())} for p in sorted(O.rglob('*')) if p.is_file() and p.name!='manifest.json' and '__pycache__' not in p.parts];save(O/'manifest.json',{'files':files,'manifestSelfHashExcluded':True,'sourceGLBPin':report['sourceGLBSHA256'],'noGeometryReduction':True});print(json.dumps({'objects':len(records),'positions':report['positions'],'triangles':report['triangles'],'selectedSourceGLB':report['selectedSourceGLB'],'archiveFiles':len(files)}))
