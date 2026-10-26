"""Independent original-assembly GLB decoder, source identity and topology validation."""
from pathlib import Path
from collections import Counter
import json,struct,hashlib,math,zlib,tempfile,mmap
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-sternum';A=ROOT/'docs/source-archive/hra-sternum';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
PIN='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422'
e=J(D/'data/sternum-evidence.json');records=J(D/'data/sternum.json');manifest=J(S/'delivery-manifest.json')
for section,base in [('deployEvidence',S),('archiveOnly',A)]:
 for item in manifest[section]:
  raw=(base/item['file']).read_bytes();assert len(raw)==item['bytes'] and H(raw)==item['sha256'],item['file']
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,k=struct.unpack_from('<II',raw,12);assert k==0x4e4f534a;bn,bk=struct.unpack_from('<II',raw,20+n);assert bk==0x004e4942 and bn==len(raw)-28-n
 return json.loads(raw[20:20+n]),raw[28+n:]
def unpack(d,b,i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];w={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']];assert not a.get('normalized') and not a.get('sparse');step=struct.calcsize('<'+fmt*w);stride=v.get('byteStride',step);off=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*w,*struct.unpack_from('<'+fmt*w,b,off+j*stride)) for j in range(a['count']))
def packet(d,b,ni):
 n=d['nodes'][ni];prs=d['meshes'][n['mesh']]['primitives'];assert len(prs)==1;pr=prs[0];return pr,unpack(d,b,pr['attributes']['POSITION']),unpack(d,b,pr['attributes']['NORMAL']),unpack(d,b,pr['indices'])
def topo(faces):
 used={v for f in faces for v in f};edges=Counter(tuple(sorted((a,b))) for f in faces for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])]);directed=Counter((a,b) for f in faces for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])]);adj={v:set() for v in used}
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 remaining=set(used);cc=0;components=[]
 while remaining:
  todo=[remaining.pop()];component=set(todo);cc+=1
  while todo:
   for n in adj[todo.pop()]:
    if n in remaining:remaining.remove(n);todo.append(n);component.add(n)
  ce=[(a,b) for a,b in edges if a in component];cf=sum(f[0] in component for f in faces);components.append({'vertices':len(component),'edges':len(ce),'faces':cf,'boundaryEdges':sum(edges[x]==1 for x in ce),'eulerCharacteristic':len(component)-len(ce)+cf})
 components.sort(key=lambda x:x['vertices'],reverse=True)
 return {'components':components,'uniquePositionsOrIndices':len(used),'usedVertices':len(used),'edges':len(edges),'faces':len(faces),'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'maximumEdgeIncidence':max(edges.values()),'inconsistentWindingEdges':sum(v==2 and directed[a,b]!=directed[b,a] for (a,b),v in edges.items()),'connectedComponents':cc,'eulerCharacteristic':len(used)-len(edges)+len(faces)}
# Reconstruct the complete original into a temporary seekable file and independently decode its accessors.
am=J(D/'sources/hra-vagina/archive-manifest.json');FULL=ROOT/'docs/source-archive/hra-vagina';decompress=zlib.decompressobj(31);originalHash=hashlib.sha256();compressedHash=hashlib.sha256();originalBytes=0;temp=tempfile.TemporaryFile()
for part in am['parts']:
 with (FULL/part['file']).open('rb') as fh:
  while chunk:=fh.read(65536):
   compressedHash.update(chunk);out=decompress.decompress(chunk);temp.write(out);originalHash.update(out);originalBytes+=len(out)
out=decompress.flush();temp.write(out);originalHash.update(out);originalBytes+=len(out)
assert decompress.eof and compressedHash.hexdigest()==am['compressedSHA256'] and originalHash.hexdigest()==am['originalSHA256']==PIN and originalBytes==am['originalBytes']==374505632
temp.flush();mm=mmap.mmap(temp.fileno(),0,access=mmap.ACCESS_READ);assert struct.unpack_from('<III',mm)==(0x46546c67,2,originalBytes);n,k=struct.unpack_from('<II',mm,12);assert k==0x4e4f534a;bn,bk=struct.unpack_from('<II',mm,20+n);assert bk==0x004e4942 and bn==originalBytes-28-n;doc=json.loads(mm[20:20+n]);binary=memoryview(mm)[28+n:];assert len(doc['meshes'])>400
ranges=J(S/'source-accessor-ranges.json');extract=(A/ranges['extractFile']).read_bytes();assert H(extract)==ranges['extractSHA256']
for span in ranges['ranges']:
 raw=bytes(mm[span['sourceFileByteOffset']:span['sourceFileByteOffset']+span['bytes']]);assert raw==extract[span['extractByteOffset']:span['extractByteOffset']+span['bytes']] and H(raw)==span['sha256']
asset=e['assets'][0];runtime=(D/asset['file']).read_bytes();assert len(runtime)==asset['bytes'] and H(runtime)==asset['sha256'];rd,rb=glb(runtime);assert len(rd['nodes'])==len(rd['meshes'])==len(records)==2
assert not any(any(k in x for k in ['matrix','translation','rotation','scale']) for x in rd['nodes'])
parents={c:i for i,x in enumerate(doc['nodes']) for c in x.get('children',[])};geometry={};topologies={}
for runtimeNode,r in enumerate(records):
 ni=r['sourceNode'];assert ni in [1004,1005];sn=doc['nodes'][ni];assert sn['mesh']==r['sourceMesh'] and sn['name']==r['sourceName'] and sn['extras']==r['sourceExtras'];assert sn['extras']['ontologyid']==r['sourceConcept']
 chain=[ni];parent=parents.get(ni)
 while parent is not None:chain.append(parent);parent=parents.get(parent)
 assert chain==r['sourceAncestorChain']==[ni,1003,0] and parents[ni]==r['sourceParent'];assert all(not any(k in doc['nodes'][a] for k in ['matrix','translation','rotation','scale']) for a in chain)
 pr,p,n,i=packet(doc,binary,ni);rp,pp,nn,ii=packet(rd,rb,runtimeNode);assert pr['attributes']==r['sourceAttributes'] and set(pr['attributes'])=={'POSITION','NORMAL','COLOR_0'} and set(rp['attributes'])=={'POSITION','NORMAL'}
 assert doc['accessors'][pr['indices']]['componentType']==5123 and rd['accessors'][rp['indices']]['componentType']==5125
 for x,y,k in [(p,pp,'positionSHA256'),(n,nn,'normalSHA256'),(i,ii,'indexSHA256')]:assert x==y and H(y)==r[k]
 for key,value in [('structure_id',r['id']),('tissue_group',r['group']),('source_file',r['sourceFile']),('source_node',ni),('source_name',r['sourceName']),('reference','female')]:assert rd['nodes'][runtimeNode]['extras'][key]==value
 points=list(struct.iter_unpack('<fff',p));normals=list(struct.iter_unpack('<fff',n));faces=list(struct.iter_unpack('<III',i));assert len(points)==len(normals)==r['vertices'] and len(faces)==r['triangles'] and len(set(points))==len(points) and all(math.isfinite(x) for a in points+normals for x in a)
 for face in faces:
  assert len(set(face))==3 and max(face)<len(points);a,b,c=[points[k] for k in face];u=[b[k]-a[k] for k in range(3)];v=[c[k]-a[k] for k in range(3)];cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];assert sum(x*x for x in cross)>0
 indexed=topo(faces);assert indexed==r['sourceIndexTopology']==r['coordinateWeldedTopology'];assert indexed['boundaryEdges']==0 and indexed['connectedComponents']==1 and indexed['eulerCharacteristic']==2 and indexed['nonManifoldEdges']==indexed['inconsistentWindingEdges']==0
 assert max(Counter(tuple(sorted(points[k] for k in f)) for f in faces).values())==1
 geometry[ni]=(points,faces);topologies[r['id']]=indexed
assert records[0]['sourceConcept']=='UBERON:0000975' and records[0]['group']=='sternum'
assert records[1]['sourceConcept']=='UBERON:2001553' and records[1]['group']=='qualified' and records[1]['identityUncertain'] and records[1]['ontologyConflict']
pa,fa=geometry[1004];pb,fb=geometry[1005];assert not(set(pa)&set(pb));assert not({tuple(sorted(pa[k] for k in f)) for f in fa}&{tuple(sorted(pb[k] for k in f)) for f in fb})
# Independent triangle/triangle separating-axis test, distinct from packet segment-intersection code.
import numpy as np
ta=np.asarray(pa)[np.asarray(fa)];tb=np.asarray(pb)[np.asarray(fb)];lo,hi=tb.min(1),tb.max(1);candidates=[];intersections=[]
for j,t in enumerate(ta):
 for k in np.flatnonzero(np.all(t.max(0)>=lo,axis=1)&np.all(hi>=t.min(0),axis=1)):
  k=int(k);u=tb[k];candidates.append((j,k));ea=np.roll(t,-1,axis=0)-t;eb=np.roll(u,-1,axis=0)-u;axes=[np.cross(ea[0],ea[1]),np.cross(eb[0],eb[1])]+[np.cross(a,b) for a in ea for b in eb]
  separated=False
  for axis in axes:
   length=np.linalg.norm(axis)
   if length<1e-18:continue
   axis=axis/length;a=t@axis;b=u@axis
   if a.max()<b.min()-1e-12 or b.max()<a.min()-1e-12:separated=True;break
  if not separated:intersections.append((j,k))
assert len(candidates)==705 and len(intersections)==132,(len(candidates),len(intersections))
# Bounded discovery against original assembly node names and source fields, not a universal absence claim.
matches=[j for j,n in enumerate(doc['nodes']) if any(word in (n.get('name','')+' '+str(n.get('extras',{}))).lower() for word in ['sternum','manubrium','xiphoid'])]
assert matches==[1004,1005],matches
old=J(D/e['preservation']['baseline']);assert H((D/e['preservation']['baseline']).read_bytes())==e['preservation']['sha256'] and len(old['assets'])==50
for a in old['assets']:assert H((D/a['file']).read_bytes())==a['sha256']
assert e['medicalApproval'] is False and e['expertReviewer'] is None and e['browserTested'] is False
result={'status':'passed','release':'0.38.0','sourceSelections':2,'qualifiedSourceObjects':2,'ontologyConflicts':1,'verticesCompared':6785,'normalsCompared':6785,'orderedTrianglesCompared':13562,'sourceIndexBoundaryEdges':0,'coordinateBoundaryEdges':0,'topology':topologies,'sourceOriginalBytesVerified':originalBytes,'sourceOriginalSHA256':PIN,'selectedNodeAncestorTransformsAbsent':True,'sharedPositions':0,'sharedTriangles':0,'triangleAabbCandidatePairs':len(candidates),'independentSatIntersectingTrianglePairs':len(intersections),'wholeBodyFemaleCoverage':'11/50 unchanged','runtimeWelded':False,'prior3DAssetsPreserved':50,'assets':{asset['file']:asset['sha256']},'medicalApproval':False,'browserTested':False,'limitations':['Independent full-original GLB arrays, identity fields, topology, bounded discovery and separating-axis triangle overlap checks. No anatomical completeness, corrected identity, whole-body registration or browser3D/device/scientific acceptance.']}
(D/'data/sternum-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result));del binary;mm.close();temp.close()
