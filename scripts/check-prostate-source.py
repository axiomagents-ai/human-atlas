"""Independent GLB decoder/identity/topology checks, without importer functions."""
from pathlib import Path
from collections import Counter
import json,struct,hashlib,math
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-prostate';A=ROOT/'docs/source-archive/hra-prostate';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
PIN='b456bf89571b8ad46f7c01941cdc45d6c2176c1554849755b009819231142321';OLDPIN='ec1023e0a1b81f71865872bb720404abc7bb6378a54ac71fa9f24579b097f48a';NODES={8,9,11,12,13,14,16,17,19,20,22,23,25,26}
e=J(D/'data/prostate-evidence.json');records=J(D/'data/prostate.json');manifest=J(S/'delivery-manifest.json')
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
raw=(A/records[0]['sourceFile']).read_bytes();assert H(raw)==PIN;doc,binary=glb(raw);assert sum('mesh' in n for n in doc['nodes'])==18 and len(doc['nodes'])==27
historicalFiles=[p for p in A.rglob('*.glb') if H(p.read_bytes())==OLDPIN];assert historicalFiles;hd,hb=glb(historicalFiles[0].read_bytes())
asset=e['assets'][0];runtime=(D/asset['file']).read_bytes();assert H(runtime)==asset['sha256'];rd,rb=glb(runtime);assert len(rd['nodes'])==len(rd['meshes'])==14 and not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in rd['nodes'])
assert len(records)==14 and {r['sourceNode'] for r in records}==NODES and sum(r['identityUncertain'] for r in records)==1
parents={c:i for i,n in enumerate(doc['nodes']) for c in n.get('children',[])};counts={};positionCounters={};vertices=triangles=0;boundaryTotal=0;colourOmissions=[]
for r in records:
 ni=r['sourceNode'];n=doc['nodes'][ni];assert n['name']==r['sourceName'] and n['extras']==r['sourceExtras'] and n['mesh']==r['sourceMesh'] and parents.get(ni)==r['sourceParent'];chain=[ni];p=parents.get(ni)
 while p is not None:chain.append(p);p=parents.get(p)
 assert all(not any(k in doc['nodes'][a] for k in ['matrix','translation','rotation','scale']) for a in chain)
 assert n['extras']['source_spatial_entity']=='#VHMaleOrgans' and n['extras']['ontologyid']==r['sourceConcept']
 if ni==12:assert r['identityUncertain'] and r['sourceConcept']==n['extras']['representation_of']=='-' and r['group']=='unidentified'
 else:assert not r['identityUncertain'] and n['extras']['representation_of']==('http://purl.org/sig/ont/fma/fma'+r['sourceConcept'].split(':')[1] if r['sourceConcept'].startswith('FMA:') else 'http://purl.obolibrary.org/obo/'+r['sourceConcept'].replace(':','_'))
 sp,p,norm,idx=packet(doc,binary,ni);assert sp['attributes']==r['sourceAttributes'];
 if 'COLOR_0' in sp['attributes']:colourOmissions.append(ni)
 assert packet(hd,hb,ni)[1:]==(p,norm,idx)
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
 expected={9:126,13:84,14:179,22:16,23:18}.get(ni,0);assert indexed['boundaryEdges']==coordinate['boundaryEdges']==expected
 if ni in [11,12]:assert indexed['connectedComponents']==coordinate['connectedComponents']==15 and indexed['eulerCharacteristic']==coordinate['eulerCharacteristic']==0
 counts[r['id']]={'sourceIndex':indexed,'coordinateAnalysis':coordinate};boundaryTotal+=indexed['boundaryEdges'];vertices+=len(points);triangles+=len(faces)
for i,(id,c) in enumerate(positionCounters.items()):
 for other,d in list(positionCounters.items())[i+1:]:assert not (c&d),(id,other)
assert (vertices,triangles,boundaryTotal)==(70351,140231,423) and colourOmissions==[9]
terms=J(S/'ontology-check.json');known={t['curie']:t for t in terms}
for term in terms:
 raw=(S/'ontology'/(term['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==term['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['is_obsolete'] is False and actual[0]['label']==term['terms'][0]['label'] and actual[0]['iri']==term['terms'][0]['iri']
for r in records:
 if not r['identityUncertain']:assert r['ontologyLabel']==known[r['sourceConcept']]['terms'][0]['label']
comparison=J(S/'current-comparison.json');assert comparison['currentSHA256']==PIN and comparison['historicalSHA256']==OLDPIN and comparison['selectedGeometryArraysAllEqual'] and not comparison['allObjectsGeometryEqual']
# Check the two actually changed/transform-bearing neighbors were excluded, not silently baked.
for ni in [3,4]:
 assert ni not in NODES and packet(doc,binary,ni)[1:3]!=packet(hd,hb,ni)[1:3] and 'scale' in doc['nodes'][ni] and 'rotation' in doc['nodes'][ni]
baseline=(D/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];prior=json.loads(baseline)['assets'];assert len(prior)==47
for a in prior:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.35.0','sourceSelections':14,'identifiedSourceSelections':13,'identifiedSourceConcepts':len({r['sourceConcept'] for r in records if not r['identityUncertain']}),'unidentifiedSourceObjects':1,'originalSourceObjectsAudited':18,'excludedNeighborObjects':4,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'sourceIndexBoundaryEdges':boundaryTotal,'coordinateBoundaryEdges':423,'topology':counts,'positionOnlyDuplicatesEitherWinding':0,'positionOnlySharedTrianglesEitherWinding':0,'sourceColorDisplayAttributesOmittedNodes':colourOmissions,'historicalGeometryComparisons':14,'ontologyTermsVerified':len(terms),'prior3DAssetsPreserved':47,'assets':{asset['file']:asset['sha256']},'medicalApproval':False,'browserTested':False,'limitations':['Independent source-byte/identity/topology and CPU geometry only; no actual browser3D/device or independent scientific acceptance.']};(D/'data/prostate-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
