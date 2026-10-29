"""Independent GLB/source-array/hierarchy/topology verifier; never imports the producer."""
from pathlib import Path
import argparse,gzip,hashlib,json,struct
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('/workspace/sites/human-atlas'));ap.add_argument('--archive',type=Path,default=Path(__file__).resolve().parent);a=ap.parse_args();R=a.repo;O=a.archive;H=lambda b:hashlib.sha256(b).hexdigest();checks=0

def expect(condition):
 global checks
 assert condition
 checks+=1

parts=sorted((R/'docs/source-archive/hra-vagina/archive').glob('3d-vh-f-united.glb.gz.part*'));expect(len(parts)==6);gz=b''.join(p.read_bytes() for p in parts);expect(H(gz)=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7');raw=gzip.decompress(gz);del gz;expect(len(raw)==374505632);expect(H(raw)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422')
import sys,importlib.util
sys.dont_write_bytecode=True
if (O/'selected-source.glb').is_file():selected=(O/'selected-source.glb').read_bytes()
else:
 spec=importlib.util.spec_from_file_location('segmental_payload',O/'read_payload.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);payloads=mod.payload(verify_all=True);selected=payloads['selected-source.glb']
audit=json.loads((O/'audit.json').read_text());inventory=json.loads((O/'inventory.json').read_text())
def unpack(b):
 magic,version,total=struct.unpack_from('<III',b);expect((magic,version,total)==(0x46546c67,2,len(b)));chunks=[];offset=12
 while offset<len(b):
  length,kind=struct.unpack_from('<II',b,offset);payload=memoryview(b)[offset+8:offset+8+length];expect(len(payload)==length);chunks.append((kind,payload));offset+=length+8
 expect(offset==len(b) and [x[0] for x in chunks]==[0x4e4f534a,0x004e4942]);return json.loads(bytes(chunks[0][1])),chunks[1][1],bytes(chunks[0][1])
s,sb,sjson=unpack(raw);d,db,djson=unpack(selected);expect(H(sjson)=='452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08');expect(H(selected)==audit['selectedSourceGLB']['sha256']);expect(len(selected)==audit['selectedSourceGLB']['bytes']);expect(len(d['meshes'])==22 and len(d['nodes'])==30);expect(d['scene']==0 and d['scenes']==[{'nodes':[0]}]);expect(not d.get('images') and not d.get('textures'));expect(d['materials']==[s['materials'][87],s['materials'][91],s['materials'][93]]);expect(d['buffers']==[{'byteLength':len(db)}])
chosen=[951,*range(956,966),969,*range(975,985)];selected_names={n['name']:i for i,n in enumerate(d['nodes'])};expect(len(selected_names)==30);expect([r['sourceNode'] for r in audit['records']]==chosen);expect([r['sourceNode'] for r in inventory]==chosen)
parents={c:i for i,n in enumerate(s['nodes']) for c in n.get('children',[])};expected_hierarchy=sorted(chosen+[937,942,948,949,955,966,967,974])
for i in expected_hierarchy:
 original=s['nodes'][i];local=d['nodes'][selected_names[original['name']]];expect({k:v for k,v in original.items() if k not in ['children','mesh']}=={k:v for k,v in local.items() if k not in ['children','mesh']});expect([s['nodes'][c]['name'] for c in original.get('children',[]) if c in expected_hierarchy]==[d['nodes'][c]['name'] for c in local.get('children',[])])
 expect(all(k not in original for k in ['matrix','rotation','translation','scale']))

def bytes_for(doc,buf,ai):
 ac=doc['accessors'][ai];v=doc['bufferViews'][ac['bufferView']];w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[ac['type']];size={5123:2,5125:4,5126:4}[ac['componentType']]*w;expect(v.get('buffer',0)==0 and 'sparse' not in ac);expect(v.get('byteStride',size)==size);offset=v.get('byteOffset',0)+ac.get('byteOffset',0);length=ac['count']*size;expect(ac.get('byteOffset',0)+length<=v['byteLength']);return bytes(buf[offset:offset+length])

def topo(f,vertices):
 pairs=np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]));pairs.sort(axis=1);edges=np.ascontiguousarray(pairs).view([('a','<i8'),('b','<i8')]).reshape(-1);_,counts=np.unique(edges,return_counts=True);used=np.unique(f)
 graph=coo_matrix((np.ones(len(pairs),dtype=np.uint8),(pairs[:,0],pairs[:,1])),shape=(vertices,vertices)).tocsr();_,labels=connected_components(graph,directed=False);_,sizes=np.unique(labels[used],return_counts=True)
 return {'usedVertices':len(used),'unreferencedVertices':vertices-len(used),'edges':len(counts),'boundaryEdges':int((counts==1).sum()),'nonManifoldEdges':int((counts>2).sum()),'components':len(sizes),'componentSizes':sorted(sizes.tolist(),reverse=True),'euler':len(used)-len(counts)+len(f)}
arrays_compared=0
for r,inv in zip(audit['records'],inventory):
 i=r['sourceNode'];sn=s['nodes'][i];dn=d['nodes'][selected_names[sn['name']]];sm=s['meshes'][sn['mesh']];dm=d['meshes'][dn['mesh']];expect({k:v for k,v in sm.items() if k!='primitives'}=={k:v for k,v in dm.items() if k!='primitives'});expect(len(sm['primitives'])==len(dm['primitives'])==1);sp=sm['primitives'][0];dp=dm['primitives'][0];expect(set(sp['attributes'])==set(dp['attributes'])==({'POSITION','NORMAL'} if i not in [951,969] else {'POSITION','NORMAL','COLOR_0'}));expect({k:v for k,v in sp.items() if k not in ['attributes','indices','material']}=={k:v for k,v in dp.items() if k not in ['attributes','indices','material']});expect(s['materials'][sp['material']]==d['materials'][dp['material']]==r['sourceMaterial']);expect(sp['material']==(91 if i==951 else 93 if i==969 else 87) and dp['material']==(1 if i==951 else 2 if i==969 else 0))
 attrs={}
 for key in [*sp['attributes'],'indices']:
  ai=sp['indices'] if key=='indices' else sp['attributes'][key];bi=dp['indices'] if key=='indices' else dp['attributes'][key];b1=bytes_for(s,sb,ai);b2=bytes_for(d,db,bi);expect(b1==b2);expect(b1==((O/r['attributes'][key]['file']).read_bytes() if (O/r['attributes'][key]['file']).is_file() else payloads[r['attributes'][key]['file']]));expect(H(b1)==r['attributes'][key]['sha256']==inv['sourceAttributeHashes'][key]);expect(len(b1)==r['attributes'][key]['bytes']);expect({k:v for k,v in s['accessors'][ai].items() if k not in ['byteOffset','bufferView']}=={k:v for k,v in d['accessors'][bi].items() if k not in ['byteOffset','bufferView']});expect(r['attributes'][key]['sourceAccessorIndex']==ai);expect(r['attributes'][key]['sourceAccessor']==s['accessors'][ai]);expect(r['attributes'][key]['sourceBufferView']==s['bufferViews'][s['accessors'][ai]['bufferView']]);expect({k:v for k,v in s['bufferViews'][s['accessors'][ai]['bufferView']].items() if k not in ['buffer','byteOffset','byteLength','byteStride']}=={k:v for k,v in d['bufferViews'][d['accessors'][bi]['bufferView']].items() if k not in ['buffer','byteOffset','byteLength','byteStride']});expect(s['accessors'][ai]['count']>0 and d['accessors'][bi]['count']>0);attrs[key]=b1;arrays_compared+=1
 expect(s['accessors'][sp['indices']]['componentType']==d['accessors'][dp['indices']]['componentType']==r['indexComponentType']==(5125 if i in [951,969] else 5123))
 pos=np.frombuffer(attrs['POSITION'],dtype='<f4').reshape(-1,3);normal=np.frombuffer(attrs['NORMAL'],dtype='<f4').reshape(-1,3);colour=np.frombuffer(attrs['COLOR_0'],dtype='<f4').reshape(-1,4) if 'COLOR_0' in attrs else None;faces=np.frombuffer(attrs['indices'],dtype=('<u4' if i in [951,969] else '<u2')).reshape(-1,3).astype(np.int64)
 expect(np.isfinite(pos).all() and np.isfinite(normal).all() and (colour is None or np.isfinite(colour).all()));expect(len(pos)==len(normal)==r['positions']==inv['vertices'] and (colour is None or len(colour)==len(pos)));expect(len(faces)==r['triangles']==inv['triangles']);expect(faces.min()>=0 and faces.max()<len(pos));expect([pos.min(0).tolist(),pos.max(0).tolist()]==r['bounds']==inv['bounds']);expect(topo(faces,len(pos))==r['indexedTopology']);u,m=np.unique(pos,axis=0,return_inverse=True);expect({'uniquePositions':len(u),**topo(m[faces],len(u)),'runtimeWelded':False}==r['exactCoordinateTopology'])
 area=np.linalg.norm(np.cross(pos[faces[:,1]]-pos[faces[:,0]],pos[faces[:,2]]-pos[faces[:,0]]),axis=1);expect(int((area==0).sum())==r['degenerateTrianglesFloat32']);anc=[];ancestor=i
 while ancestor in parents:
  ancestor=parents[ancestor];anc.append(ancestor);expect(all(k not in s['nodes'][ancestor] for k in ['matrix','rotation','translation','scale']))
 expect(anc==r['sourceAncestors']);label=sn['extras']['label'];side='left' if 948 in anc else 'right' if 966 in anc else None;basis={'branchNode':948 if side=='left' else 966,'branchName':s['nodes'][948 if side=='left' else 966]['name'],'sourceNodeName':sn['name'],'labelContainsSide':side in label.lower()};expect(inv['side']==side and inv['sideBasis']==basis and r['lateralityBasis']==basis);expect(not sn.get('children'));expect(inv['sourceConcept']==sn['extras']['ontologyid']);expect(inv['id']=='sg-female-'+str(i));expect(r['sourceNodeRecord']==sn and r['sourceMeshRecord']==sm);expect(r['sourceMesh']==sn['mesh']==inv['sourceMesh']);expect(r['sourceMaterialIndex']==inv['sourceMaterialIndex']==sp['material'])
expect(sum(x['positions'] for x in audit['records'])==395507);expect(sum(x['triangles'] for x in audit['records'])==207636);expect(arrays_compared==68);expect(s['materials'][91]['emissiveFactor']==s['materials'][93]['emissiveFactor']==[0.5,0.5,0.5])
result={'status':'passed','independentAssertions':checks,'sourceGLBSHA256':H(raw),'selectedGLBSHA256':H(selected),'objects':22,'positions':395507,'triangles':207636,'attributesCompared':68,'originalAttributeBytesMatched':True,'orderedIndicesAndTypesUnchanged':True,'sourceVertexColoursPreservedWherePresent':True,'sourceVertexColoursAbsentOnTwentyAirwayMeshes':True,'lateralityGroundedInSourceBranches':True,'cartilageNotAssignedToIndividualAirwaysOrTerritories':True,'materialValuesAndSourceHierarchyPreserved':True,'indexedAndExactCoordinateTopologyIndependentlyChecked':True,'sourceAndAncestorTransformsAbsent':True,'triangleIntersectionsCalculated':False,'browserTested':False,'scientificApproval':False};(O/'independent-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
