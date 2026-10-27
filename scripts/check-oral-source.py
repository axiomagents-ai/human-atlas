"""Independent original-GLB parser versus retained selection and projected-object registers."""
from pathlib import Path
import json,hashlib,gzip,io,struct,collections
import numpy as np
R=Path(__file__).resolve().parents[1];D=R/'dist';S=R/'docs/source-archive/hra-oral';H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_text())
assert H((S/'manifest.json').read_bytes())=='8519b20c95759bdeb244bc370fb510b2b7f055c53d2533eba61c23070bf87d3c'
for packet in [S,R/'docs/source-archive/tongue-references']:
 for x in J(packet/'manifest.json')['files']:
  name=x.get('file',x.get('path'));assert '..' not in Path(name).parts;b=(packet/name).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256']
chunks=sorted((R/'docs/source-archive/hra-vagina/archive').glob('3d-vh-f-united.glb.gz.part*'));assert len(chunks)==6
compressed=b''.join(p.read_bytes() for p in chunks);assert H(compressed)=='03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7';original=gzip.decompress(compressed);del compressed
assert len(original)==374505632 and H(original)=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422'
def decode(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;assert struct.unpack_from('<I',raw,24+size)[0]==0x004e4942;return json.loads(raw[20:20+size]),memoryview(raw)[28+size:]
def array(doc,buf,i):
 ac=doc['accessors'][i];bv=doc['bufferViews'][ac['bufferView']];dt={5126:'<f4',5125:'<u4',5123:'<u2'}[ac['componentType']];w={'VEC3':3,'SCALAR':1}[ac['type']];assert 'sparse' not in ac and not ac.get('normalized',False);assert bv.get('byteStride',np.dtype(dt).itemsize*w)==np.dtype(dt).itemsize*w
 return np.frombuffer(buf,dtype=dt,count=ac['count']*w,offset=bv.get('byteOffset',0)+ac.get('byteOffset',0)).reshape(-1,w)
def topology(f,vertices):
 edges,counts=np.unique(np.sort(np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),axis=1),axis=0,return_counts=True);parent=np.arange(vertices)
 def root(x):
  while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
  return x
 for a,b in edges:
  a=root(a);b=root(b)
  if a!=b:parent[b]=a
 return {'boundaries':int(np.count_nonzero(counts==1)),'nonmanifold':int(np.count_nonzero(counts>2)),'components':len({root(x) for x in np.unique(f)}),'euler':vertices-len(edges)+len(f)}
src,binary=decode(original);selected=(S/'hra-tongue/selected-source.glb').read_bytes();assert len(selected)==16646736 and H(selected)=='33d747da33bd2c647b268e554e4489b6cea20ae702a428488ecc766a7ff54de4';out,ob=decode(selected);assert out['materials']==[src['materials'][69]];assert len(out['meshes'])==5;assert out['nodes'][0]['name']==src['nodes'][512]['name'];parents={c:i for i,n in enumerate(src['nodes']) for c in n.get('children',[])};records=J(D/'data/oral.json');e=J(D/'data/oral-evidence.json');audit=J(S/'hra-tongue-audit.json');results={};positions=[];triangles=[];totalV=totalT=0
for r,x in zip(records,audit['records']):
 i=r['sourceNode'];assert i==x['sourceNode'] and i in range(513,518);node=src['nodes'][i];assert node['extras']==r['sourceExtras']==x['sourceExtras'];assert r['sourceConcept']==node['extras']['ontologyid'];assert r['sourceName']==node['name'];assert node['mesh']==r['sourceMesh'];j=i
 while True:
  assert all(t not in src['nodes'][j] for t in ['matrix','translation','rotation','scale'])
  if j not in parents:break
  j=parents[j]
 target=next(n for n in out['nodes'] if n.get('name')==node['name']);assert target['extras']==node['extras'];sp=src['meshes'][node['mesh']]['primitives'][0];tp=out['meshes'][target['mesh']]['primitives'][0];assert set(sp['attributes'])==set(tp['attributes'])=={'POSITION','NORMAL'};assert tp['material']==0
 arrays={}
 for semantic,k,hashkey in [('POSITION','position','positionSHA256'),('NORMAL','normal','normalSHA256'),('indices','index','sourceIndexSHA256')]:
  si=sp['indices'] if semantic=='indices' else sp['attributes'][semantic];ti=tp['indices'] if semantic=='indices' else tp['attributes'][semantic];a=array(src,binary,si);b=array(out,ob,ti);assert a.tobytes()==b.tobytes()==(S/'hra-tongue'/x[k+'File']).read_bytes();assert H(a.tobytes())==r[hashkey]==x[hashkey];assert src['accessors'][si]['componentType']==out['accessors'][ti]['componentType'];arrays[semantic]=a
 p=arrays['POSITION'];f=arrays['indices'].reshape(-1,3).astype(np.int64);assert len(p)==r['vertices'] and len(f)==r['triangles'];assert np.array_equal(np.stack([p.min(0),p.max(0)]),np.array(r['bounds'],dtype='<f4'));st=topology(f,len(p));unique,inv=np.unique(p,axis=0,return_inverse=True);ct=topology(inv[f],len(unique));assert st['boundaries']==r['sourceIndexBoundaryEdges'] and st['components']==r['sourceIndexComponents'];assert ct['boundaries']==r['coordinateBoundaryEdges'] and ct['components']==r['coordinateComponents'] and ct['euler']==r['coordinateEuler'];assert st['nonmanifold']==ct['nonmanifold']==0
 assert np.isfinite(p).all() and np.isfinite(arrays['NORMAL']).all();area=np.linalg.norm(np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]),axis=1);assert np.count_nonzero(area==0)==x['degenerateTrianglesFloat32'];results[str(i)]={'sourceIndex':st,'exactCoordinateAnalysis':ct,'runtimeWelded':False};positions.append(p);triangles.append(f);totalV+=len(p);totalT+=len(f)
assert (totalV,totalT)==(555960,276246);allP=np.concatenate(positions);_,inv=np.unique(allP,axis=0,return_inverse=True);sets=[];off=0
for p,f in zip(positions,triangles):ids=inv[off:off+len(p)];off+=len(p);sets.append(set(map(tuple,np.sort(ids[f],axis=1).tolist())))
for i in range(5):
 for j in range(i+1,5):assert not (sets[i]&sets[j])
base=(D/e['preservation']['baseline']).read_bytes();assert H(base)==e['preservation']['sha256'];old=json.loads(base);assert len(old['assets'])==51
for x in old['assets']:assert H((D/x['file']).read_bytes())==x['sha256']
for p in e['projections']:assert H((D/p['file']).read_bytes())==p['sha256'] and p['trianglesProjected']==next(r['triangles'] for r in records if r['id']==p['sourceId'])
assert e['hostedRuntime3DImported'] is False and len(J(D/'data/assets.json'))==51
result={'release':'0.42.0','status':'passed','sourceSelections':5,'originalFullSourceBytesCompared':374505632,'positionsCompared':totalV,'normalsCompared':totalV,'orderedTrianglesCompared':totalT,'fullSelectedGLBBytes':len(selected),'sourceMaterialPreserved':True,'sourceIndexTypesPreserved':True,'sourceTransformsAbsent':True,'retainedSourceManifestMembers':len(J(S/'manifest.json')['files']),'retainedReferenceManifestMembers':len(J(R/'docs/source-archive/tongue-references/manifest.json')['files']),'topology':results,'pairwiseExactTriangleDuplicates':0,'triangleIntersectionsTested':False,'runtime3DImported':False,'priorRuntimeGLBsPreserved':51,'browserTested':False,'medicalApproval':False,'limitations':['Original/retained byte and computational topology comparisons only; no biological papilla counts, patent joins, nonintersection, microscopic registration, browser/device or scientific acceptance.']};(D/'data/oral-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='topology'}))
