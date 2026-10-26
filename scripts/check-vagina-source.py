"""Independent original-assembly GLB decoder, source identity and topology validation."""
from pathlib import Path
from collections import Counter
import json,struct,hashlib,math,zlib,tempfile,mmap
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-vagina';A=ROOT/'docs/source-archive/hra-vagina';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
PIN='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422'
e=J(D/'data/vagina-evidence.json');records=J(D/'data/vagina.json');manifest=J(S/'delivery-manifest.json')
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
am=J(S/'archive-manifest.json');decompress=zlib.decompressobj(31);originalHash=hashlib.sha256();compressedHash=hashlib.sha256();originalBytes=0;temp=tempfile.TemporaryFile()
for part in am['parts']:
 with (A/part['file']).open('rb') as fh:
  while chunk:=fh.read(65536):
   compressedHash.update(chunk);out=decompress.decompress(chunk);temp.write(out);originalHash.update(out);originalBytes+=len(out)
out=decompress.flush();temp.write(out);originalHash.update(out);originalBytes+=len(out)
assert decompress.eof and compressedHash.hexdigest()==am['compressedSHA256'] and originalHash.hexdigest()==am['originalSHA256']==PIN and originalBytes==am['originalBytes']==374505632
temp.flush();mm=mmap.mmap(temp.fileno(),0,access=mmap.ACCESS_READ);assert struct.unpack_from('<III',mm)==(0x46546c67,2,originalBytes);n,k=struct.unpack_from('<II',mm,12);assert k==0x4e4f534a;bn,bk=struct.unpack_from('<II',mm,20+n);assert bk==0x004e4942 and bn==originalBytes-28-n;doc=json.loads(mm[20:20+n]);binary=memoryview(mm)[28+n:];assert len(doc['meshes'])>400
asset=e['assets'][0];runtime=(D/asset['file']).read_bytes();assert len(runtime)==asset['bytes'] and H(runtime)==asset['sha256'];rd,rb=glb(runtime);assert len(rd['nodes'])==len(rd['meshes'])==1 and not any(any(k in x for k in ['matrix','translation','rotation','scale']) for x in rd['nodes'])
assert len(records)==1;r=records[0];assert r['sourceNode']==437 and r['sourceMesh']==406 and r['sourceConcept']=='UBERON:0000996' and r['group']=='organ' and not r['identityUncertain'];sn=doc['nodes'][437];assert sn['name']==r['sourceName']=='VH_F_vagina' and sn['extras']==r['sourceExtras'];assert sn['extras']['label']=='vagina' and sn['extras']['ontologyid']=='UBERON:0000996' and sn['extras']['representation_of']=='http://purl.obolibrary.org/obo/UBERON_0000996' and sn['extras']['source_spatial_entity']=='#VHFemaleOrgans'
parents={c:i for i,x in enumerate(doc['nodes']) for c in x.get('children',[])};chain=[437];parent=parents.get(437)
while parent is not None:chain.append(parent);parent=parents.get(parent)
assert chain==r['sourceAncestorChain']==[437,426,0] and parents[437]==r['sourceParent'];assert all(not any(k in doc['nodes'][a] for k in ['matrix','translation','rotation','scale']) for a in chain)
pr,p,normal,idx=packet(doc,binary,437);assert pr['attributes']==r['sourceAttributes'] and set(pr['attributes'])=={'POSITION','NORMAL'} and doc['accessors'][pr['indices']]['componentType']==5123
rp,pa,na,ia=packet(rd,rb,0);assert set(rp['attributes'])=={'POSITION','NORMAL'} and rd['accessors'][rp['indices']]['componentType']==5125
for x,y,key in [(p,pa,'positionSHA256'),(normal,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert x==y and H(y)==r[key]
for key,value in [('structure_id',r['id']),('tissue_group','organ'),('source_file',r['sourceFile']),('source_node',437),('source_name','VH_F_vagina'),('reference','female')]:assert rd['nodes'][0]['extras'][key]==value
points=list(struct.iter_unpack('<fff',p));normals=list(struct.iter_unpack('<fff',normal));faces=list(struct.iter_unpack('<III',idx));assert len(points)==len(normals)==4461 and len(faces)==8780 and len(set(points))==4461 and all(math.isfinite(x) for a in points+normals for x in a)
for face in faces:
 assert len(set(face))==3 and max(face)<len(points);a,b,c=[points[i] for i in face];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)];cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];assert sum(x*x for x in cross)>0
indexed=topo(faces);assert indexed==r['sourceIndexTopology']==r['coordinateWeldedTopology'],(indexed,r['sourceIndexTopology']);assert indexed['boundaryEdges']==138 and indexed['connectedComponents']==2 and indexed['eulerCharacteristic']==2 and indexed['nonManifoldEdges']==indexed['inconsistentWindingEdges']==0
positionFaces=Counter(tuple(sorted(points[i] for i in f)) for f in faces);assert max(positionFaces.values())==1
# Independently inspect the excluded child and coincident boundary without assigning an anatomical identity.
excluded=J(S/'excluded.json');assert len(excluded)==1 and excluded[0]['sourceNode']==438;child=doc['nodes'][438];assert parents[438]==437 and child['extras']['label']==child['extras']['ontologyid']==child['extras']['representation_of']=='-' and child['extras']['anatomical_structure_of']=='#VHFUterus'
cp,pp,nn,ii=packet(doc,binary,438);cpoints=list(struct.iter_unpack('<fff',pp));cfaces=list(struct.iter_unpack('<III',ii));assert topo(cfaces)==excluded[0]['sourceIndexTopology'];assert len(set(points)&set(cpoints))==138;assert not (set(positionFaces)&{tuple(sorted(cpoints[i] for i in f)) for f in cfaces})
def boundaryEdges(ps,fs):
 edges=Counter(tuple(sorted((a,b))) for f in fs for a,b in [(f[0],f[1]),(f[1],f[2]),(f[2],f[0])]);return {tuple(sorted((ps[a],ps[b]))) for (a,b),count in edges.items() if count==1}
assert len(boundaryEdges(points,faces)&boundaryEdges(cpoints,cfaces))==138
term=J(S/'ontology/UBERON-0000996.json')['_embedded']['terms'];assert len(term)==1 and term[0]['is_obsolete'] is False and term[0]['label']=='vagina'
md=J(S/'source-metadata.json');assert md['sourceAssemblyVersion']=='v1.10' and md['sourceAssemblyCreationDate']=='2026-06-15' and md['graphCreationDate']=='2026-06-09' and md['sourceAssemblyDOI']=='https://doi.org/10.48539/HBM637.DWBM.744' and md['licenseURL']=='https://creativecommons.org/licenses/by/4.0/' and all(md[k] is None for k in ['dedicatedModelVersion','dedicatedModelCreationDate','dedicatedModelDOI','dedicatedModelReviewer']) and md['upstreamReviewIsAppApproval'] is False
old=J(D/e['preservation']['baseline']);assert H((D/e['preservation']['baseline']).read_bytes())==e['preservation']['sha256'] and len(old['assets'])==49
for a in old['assets']:assert H((D/a['file']).read_bytes())==a['sha256']
assert e['medicalApproval'] is False and e['expertReviewer'] is None and e['browserTested'] is False
result={'status':'passed','release':'0.37.0','sourceSelections':1,'identifiedSourceSelections':1,'identifiedSourceConcepts':1,'unidentifiedSourceObjectsImported':0,'excludedNeighborObjects':1,'verticesCompared':4461,'normalsCompared':4461,'orderedTrianglesCompared':8780,'sourceIndexBoundaryEdges':138,'coordinateBoundaryEdges':138,'topology':{r['id']:indexed},'sourceOriginalBytesVerified':originalBytes,'sourceOriginalSHA256':PIN,'selectedNodeAncestorTransformsAbsent':True,'sharedExcludedBoundaryEdges':138,'sharedExcludedPositions':138,'sharedExcludedTriangles':0,'runtimeWelded':False,'prior3DAssetsPreserved':49,'assets':{asset['file']:asset['sha256']},'medicalApproval':False,'browserTested':False,'limitations':['Independent complete original-byte, identity, topology and CPU geometry evidence. No actual browser3D/device or independent scientific acceptance; shared boundaries do not resolve the excluded child or establish patency.']};(D/'data/vagina-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result));del binary;mm.close();temp.close()
