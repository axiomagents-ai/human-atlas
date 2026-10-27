"""Independent source-versus-selection verifier; does not invoke extractor."""
from pathlib import Path
import argparse,gzip,hashlib,json,struct,collections
import numpy as np
ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,default=Path('/workspace/sites/human-atlas'));ap.add_argument('--archive',type=Path,default=Path(__file__).resolve().parent);a=ap.parse_args();R=a.repo;O=a.archive;H=lambda b:hashlib.sha256(b).hexdigest()
parts=sorted((R/'docs/source-archive/hra-vagina/archive').glob('3d-vh-f-united.glb.gz.part*'));gz=b''.join(x.read_bytes() for x in parts);assert len(parts)==6 and H(gz)=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7';original=gzip.decompress(gz);del gz;assert H(original)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422';selected=(O/'selected-source.glb').read_bytes();audit=json.loads((O/'audit.json').read_text());inventory=json.loads((O/'inventory.json').read_text());assert H(selected)==audit['selectedSourceGLB']['sha256'] and len(selected)==audit['selectedSourceGLB']['bytes']
def decode(raw):
 magic,version,total=struct.unpack_from('<III',raw);assert magic==0x46546c67 and version==2 and total==len(raw);length,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bl,bk=struct.unpack_from('<II',raw,20+length);assert bk==0x004e4942 and 28+length+bl==len(raw);return json.loads(raw[20:20+length]),memoryview(raw)[28+length:]
s,sb=decode(original);d,db=decode(selected);width={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4};itemsize={5123:2,5125:4,5126:4}
def bytes_for(doc,binary,ai):
 ac=doc['accessors'][ai];view=doc['bufferViews'][ac['bufferView']];size=ac['count']*width[ac['type']]*itemsize[ac['componentType']];assert 'sparse' not in ac and view.get('buffer',0)==0 and view.get('byteStride',width[ac['type']]*itemsize[ac['componentType']])==width[ac['type']]*itemsize[ac['componentType']];offset=view.get('byteOffset',0)+ac.get('byteOffset',0);assert offset+size<=view.get('byteOffset',0)+view['byteLength'];return bytes(binary[offset:offset+size])
name_map={n['name']:i for i,n in enumerate(d['nodes'])};assert len(name_map)==len(d['nodes'])==10 and len(d['meshes'])==6;checks=0
for r,inv in zip(audit['records'],inventory):
 si=r['sourceNode'];src=s['nodes'][si];dst=d['nodes'][name_map[src['name']]];assert src.get('extras')==dst.get('extras');assert inv['id']=='sg-female-'+str(si) and inv['sourceConcept']==src['extras']['ontologyid'];sp=s['meshes'][src['mesh']]['primitives'][0];dp=d['meshes'][dst['mesh']]['primitives'][0];assert set(sp['attributes'])==set(dp['attributes'])=={'POSITION','TANGENT','NORMAL','TEXCOORD_0'};assert s['materials'][sp['material']]==d['materials'][dp['material']]==r['sourceMaterial'];assert all(t not in src and t not in dst for t in ['matrix','translation','rotation','scale']);checks+=5
 for key in [*sp['attributes'],'indices']:
  sai=sp['indices'] if key=='indices' else sp['attributes'][key];dai=dp['indices'] if key=='indices' else dp['attributes'][key];b1=bytes_for(s,sb,sai);b2=bytes_for(d,db,dai);assert b1==b2==(O/r['attributes'][key]['file']).read_bytes();assert H(b1)==r['attributes'][key]['sha256'];assert {k:v for k,v in s['accessors'][sai].items() if k not in ['bufferView','byteOffset']}=={k:v for k,v in d['accessors'][dai].items() if k not in ['bufferView','byteOffset']};checks+=3
 # Separate edge dictionary traversal verifies indexed boundaries/nonmanifold/components.
 faces=np.frombuffer(bytes_for(s,sb,sp['indices']),dtype='<u2').reshape(-1,3);edges=collections.Counter();adj=collections.defaultdict(set)
 for face in faces:
  for u,v in [(int(face[0]),int(face[1])),(int(face[1]),int(face[2])),(int(face[2]),int(face[0]))]:edges[tuple(sorted((u,v)))]+=1;adj[u].add(v);adj[v].add(u)
 unseen=set(adj);sizes=[]
 while unseen:
  stack=[unseen.pop()];count=0
  while stack:
   u=stack.pop();count+=1
   for v in adj[u]:
    if v in unseen:unseen.remove(v);stack.append(v)
  sizes.append(count)
 t=r['indexedTopology'];assert t['edges']==len(edges) and t['boundaryEdges']==sum(n==1 for n in edges.values()) and t['nonManifoldEdges']==sum(n>2 for n in edges.values()) and t['componentSizes']==sorted(sizes,reverse=True);checks+=4
for i in [494,495,498,501]:
 sn=s['nodes'][i];dn=d['nodes'][name_map[sn['name']]];assert [s['nodes'][c]['name'] for c in sn['children']]==[d['nodes'][c]['name'] for c in dn['children']];checks+=1
parents={c:i for i,n in enumerate(s['nodes']) for c in n.get('children',[])}
for r in audit['records']:
 i=r['sourceNode'];anc=[]
 while i in parents:i=parents[i];anc.append(i);assert all(t not in s['nodes'][i] for t in ['matrix','translation','rotation','scale'])
 assert anc==r['sourceAncestors'];checks+=1
assert sum(r['positions'] for r in audit['records'])==79452 and sum(r['triangles'] for r in audit['records'])==39470 and all(r['indexComponentType']==5123 for r in audit['records']);checks+=3
result={'status':'passed','independentAssertions':checks,'sourceGLBSHA256':H(original),'selectedGLBSHA256':H(selected),'objects':6,'positions':79452,'triangles':39470,'attributesCompared':30,'originalAttributeBytesMatched':True,'orderedIndicesAndTypesUnchanged':True,'materialValuesAndSourceHierarchyPreserved':True,'indexedTopologyIndependentlyChecked':True,'sourceAndAncestorTransformsAbsent':True,'triangleIntersectionsCalculated':False,'browserTested':False,'scientificApproval':False};(O/'independent-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
