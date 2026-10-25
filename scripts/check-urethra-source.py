"""Independent GLB decoder/identity/topology checks, without importer functions."""
from pathlib import Path
from collections import Counter
import json,struct,hashlib,math
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-urethra';A=ROOT/'docs/source-archive/hra-urethra';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
PIN='5cd26495cb6c674e04393ea3ed467c0ab29af870a591623f822b7e0adde4d62d';OLDPIN='b58ba1b626d1f18957821578931a39666aa15797da31d9d554c038395eece5d8';NODES={1,2}
e=J(D/'data/urethra-evidence.json');records=J(D/'data/urethra.json');manifest=J(S/'delivery-manifest.json')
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
 remaining=set(used);cc=0
 while remaining:
  todo=[remaining.pop()];cc+=1
  while todo:
   for n in adj[todo.pop()]:
    if n in remaining:remaining.remove(n);todo.append(n)
 return {'uniquePositionsOrIndices':len(used),'usedVertices':len(used),'edges':len(edges),'faces':len(faces),'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'maximumEdgeIncidence':max(edges.values()),'inconsistentWindingEdges':sum(v==2 and directed[a,b]!=directed[b,a] for (a,b),v in edges.items()),'connectedComponents':cc,'eulerCharacteristic':len(used)-len(edges)+len(faces)}
raw=(A/records[0]['sourceFile']).read_bytes();assert H(raw)==PIN;doc,binary=glb(raw);assert sum('mesh' in n for n in doc['nodes'])==2 and len(doc['nodes'])==3
historicalFiles=[p for p in A.rglob('*.glb') if H(p.read_bytes())==OLDPIN];assert historicalFiles;hd,hb=glb(historicalFiles[0].read_bytes())
asset=e['assets'][0];runtime=(D/asset['file']).read_bytes();assert H(runtime)==asset['sha256'];rd,rb=glb(runtime);assert len(rd['nodes'])==len(rd['meshes'])==2 and not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in rd['nodes'])
assert len(records)==2 and {r['sourceNode'] for r in records}==NODES and sum(r['identityUncertain'] for r in records)==1
parents={c:i for i,n in enumerate(doc['nodes']) for c in n.get('children',[])};counts={};positionCounters={};vertices=triangles=0;boundaryTotal=0;colourOmissions=[]
for r in records:
 ni=r['sourceNode'];n=doc['nodes'][ni];assert n['name']==r['sourceName'] and n['extras']==r['sourceExtras'] and n['mesh']==r['sourceMesh'] and parents.get(ni)==r['sourceParent'];chain=[ni];p=parents.get(ni)
 while p is not None:chain.append(p);p=parents.get(p)
 assert all(not any(k in doc['nodes'][a] for k in ['matrix','translation','rotation','scale']) for a in chain)
 assert n['extras']['source_spatial_entity']=='#VHMaleOrgans' and n['extras']['ontologyid']==r['sourceConcept']
 if ni==1:assert r['identityUncertain'] and r['sourceConcept']==n['extras']['label']==n['extras']['representation_of']=='-' and r['group']=='unidentified'
 else:assert not r['identityUncertain'] and r['sourceConcept']=='UBERON:0001335' and n['extras']['representation_of']=='http://purl.obolibrary.org/obo/UBERON_0001335' and r['group']=='region'
 sp,p,norm,idx=packet(doc,binary,ni);assert sp['attributes']==r['sourceAttributes'];colourOmissions.append(ni)
 assert 'COLOR_0' in sp['attributes'];col=unpack(doc,binary,sp['attributes']['COLOR_0']);assert H(col)==r['sourceColorSHA256']
 hp,oldp,oldn,oldi=packet(hd,hb,ni);assert oldp!=p and oldn!=norm and oldi==idx and unpack(hd,hb,hp['attributes']['COLOR_0'])==col
 rni=next(i for i,n in enumerate(rd['nodes']) if n['name']==r['id']);rn=rd['nodes'][rni];rp,pa,na,ia=packet(rd,rb,rni);assert set(rp['attributes'])=={'POSITION','NORMAL'}
 for a,b,key in [(p,pa,'positionSHA256'),(norm,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert a==b and H(b)==r[key]
 for key,value in [('source_file',r['sourceFile']),('source_node',ni),('source_name',r['sourceName']),('source_side',r['sourceSide']),('reference','male'),('tissue_group',r['group'])]:assert rn['extras'][key]==value
 assert len(p)==len(norm)==r['vertices']*12 and len(idx)==r['triangles']*12
 points=list(struct.iter_unpack('<fff',p));normals=list(struct.iter_unpack('<fff',norm));faces=list(struct.iter_unpack('<III',idx));assert all(math.isfinite(x) for v in points+normals for x in v)
 positionCounters[r['id']]=Counter(b''.join(sorted(p[v*12:v*12+12] for v in face)) for face in faces);assert max(positionCounters[r['id']].values())==1
 lookup={};welded=[]
 for point in points:
  if point not in lookup:lookup[point]=len(lookup)
  welded.append(lookup[point])
 for face in faces:
  assert len(set(face))==3 and max(face)<len(points);a,b,c=[points[i] for i in face];u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)];cross=[u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]];assert sum(x*x for x in cross)>0
 indexed=topo(faces);coordinate=topo([tuple(welded[i] for i in face) for face in faces]);assert indexed==r['sourceIndexTopology'] and coordinate==r['coordinateWeldedTopology'];assert indexed['nonManifoldEdges']==coordinate['nonManifoldEdges']==indexed['inconsistentWindingEdges']==coordinate['inconsistentWindingEdges']==0
 expected={1:327,2:2057}[ni];assert indexed['boundaryEdges']==coordinate['boundaryEdges']==expected
 assert indexed['connectedComponents']==coordinate['connectedComponents']==2 and indexed['eulerCharacteristic']==coordinate['eulerCharacteristic']==(0 if ni==1 else -65)
 counts[r['id']]={'sourceIndex':indexed,'coordinateAnalysis':coordinate};boundaryTotal+=indexed['boundaryEdges'];vertices+=len(points);triangles+=len(faces)
for i,(id,c) in enumerate(positionCounters.items()):
 for other,d in list(positionCounters.items())[i+1:]:assert not (c&d),(id,other)
assert (vertices,triangles,boundaryTotal)==(3609,4964,2384) and colourOmissions==[1,2]
terms=J(S/'ontology-check.json');known={t['curie']:t for t in terms}
for term in terms:
 raw=(S/'ontology'/(term['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==term['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['is_obsolete'] is False and actual[0]['label']==term['terms'][0]['label'] and actual[0]['iri']==term['terms'][0]['iri']
for r in records:
 if not r['identityUncertain']:assert r['ontologyLabel']==known[r['sourceConcept']]['terms'][0]['label']
comparison=J(S/'historical-comparison.json');assert comparison['importedSHA256']==PIN and comparison['historicalSHA256']==OLDPIN and comparison['allGeometryArraysEqual'] is False
md=J(S/'source-metadata.json');assert md['sourceContainerRelease']=='v1.2' and all(md[k] is None for k in ['dedicatedModelVersion','dedicatedModelCreationDate','dedicatedModelDOI','dedicatedModelReviewer']) and md['licenseURL']=='https://creativecommons.org/licenses/by/4.0/'
original=(A/records[0]['sourceFile']).read_bytes();assert hashlib.sha1(b'blob '+str(len(original)).encode()+b'\0'+original).hexdigest()=='a7ea134891dd3c09950fe4eb6c0e6d656f7aea42'
baseline=(D/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];prior=json.loads(baseline)['assets'];assert len(prior)==48
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.36.0','sourceSelections':2,'identifiedSourceSelections':1,'identifiedSourceConcepts':len({r['sourceConcept'] for r in records if not r['identityUncertain']}),'unidentifiedSourceObjects':1,'originalSourceObjectsAudited':2,'excludedNeighborObjects':0,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'sourceIndexBoundaryEdges':boundaryTotal,'coordinateBoundaryEdges':2384,'topology':counts,'positionOnlyDuplicatesEitherWinding':0,'positionOnlySharedTrianglesEitherWinding':0,'sourceColorDisplayAttributesOmittedNodes':colourOmissions,'historicalGeometryComparisons':2,'historicalGeometryArraysIdentical':False,'ontologyTermsVerified':len(terms),'prior3DAssetsPreserved':48,'assets':{asset['file']:asset['sha256']},'medicalApproval':False,'browserTested':False,'limitations':['Independent source-byte/identity/topology and CPU geometry only; no actual browser3D/device or independent scientific acceptance.']};(D/'data/urethra-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
