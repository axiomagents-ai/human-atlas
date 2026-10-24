#!/usr/bin/env python3
"""Reproduce bounded ovary source audit. Python 3 + NumPy. No network calls.
Raw fallback for repository deployment: ../../../docs/source-archive/hra-ovary/.
Audits every node and primitive before selecting the two whole-organ objects.
"""
from pathlib import Path
import json,hashlib,struct,collections
import numpy as np
S=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def W(file,value): (S/file).write_text(json.dumps(value,indent=2)+'\n')
FILES=[('VH_F_Ovary_L.glb','left','hra-ovary-left','ed91414a667dec5e4e14aeaa2f8641731f06725dbc914bc0da3dd8b5d77f5062'),('VH_F_Ovary_R.glb','right','hra-ovary-right','99cc2b91602feacaee08ec1771b993fc0f8b0e32a08bdd7fd6b990a6736aa53b')]
def locate(file):
 for p in [S/file,S.parents[2]/'docs/source-archive/hra-ovary'/file]:
  if p.exists(): return p
 raise FileNotFoundError(file)
def decode(raw):
 magic,version,total=struct.unpack_from('<4sII',raw,0);assert magic==b'glTF' and version==2 and total==len(raw)
 off=12;chunks=[]
 while off<len(raw):
  length,kind=struct.unpack_from('<II',raw,off);chunks.append((kind,raw[off+8:off+8+length]));off+=8+length
 assert chunks[0][0]==0x4e4f534a and chunks[1][0]==0x004e4942 and len(chunks)==2
 d=json.loads(chunks[0][1]);binary=chunks[1][1]
 def arr(i):
  a=d['accessors'][i];assert 'sparse' not in a and not a.get('normalized',False);v=d['bufferViews'][a['bufferView']];assert v.get('buffer',0)==0
  dt=np.dtype({5120:'i1',5121:'u1',5122:'<i2',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
  return np.ndarray((a['count'],w),dtype=dt,buffer=binary,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dt.itemsize*w),dt.itemsize)).copy()
 return d,arr

def topology(f,n):
 edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)))
 directions=collections.Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)))
 adjacency=collections.defaultdict(set)
 for a,b in edges:adjacency[a].add(b);adjacency[b].add(a)
 unseen=set(adjacency);components=0
 while unseen:
  components+=1;todo=[unseen.pop()]
  while todo:
   for nxt in adjacency[todo.pop()]:
    if nxt in unseen:unseen.remove(nxt);todo.append(nxt)
 return {'uniquePositionsOrIndices':n,'usedVertices':len(adjacency),'edges':len(edges),'faces':len(f),'boundaryEdges':sum(x==1 for x in edges.values()),'nonManifoldEdges':sum(x>2 for x in edges.values()),'maximumEdgeIncidence':max(edges.values(),default=0),'inconsistentWindingEdges':sum(1 for (a,b),count in edges.items() if count==2 and directions[(a,b)]!=directions[(b,a)]),'connectedComponents':components,'eulerCharacteristic':len(adjacency)-len(edges)+len(f)}

def counters(v,n,f):
 position=collections.Counter();orientedPN=collections.Counter();unorientedPN=collections.Counter()
 for face in f:
  ps=[tuple(float(x) for x in v[k]) for k in face];position[tuple(sorted(ps))]+=1
  pn=[ps[j]+tuple(float(x) for x in n[k]) for j,k in enumerate(face)]
  orientedPN[min(tuple(pn[j:]+pn[:j]) for j in range(3))]+=1;unorientedPN[tuple(sorted(pn))]+=1
 return position,orientedPN,unorientedPN
report={'date':'2026-10-24','selectionPolicy':'All nodes and primitives audited first; both identifiable whole-organ surfaces selected. No substructures invented.','references':{},'totals':{'objects':0,'positions':0,'normals':0,'triangles':0},'sourceTransformsApplied':False}
entries=[];hierarchy=[];geos={};aliases=[]
for file,side,sid,pin in FILES:
 raw=locate(file).read_bytes();assert H(raw)==pin;d,arr=decode(raw)
 parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])};refs=[]
 for i,node in enumerate(d['nodes']):
  transforms={k:node[k] for k in ['matrix','translation','rotation','scale'] if k in node};assert not transforms
  hierarchy.append({'reference':'female','sourceFile':file,'node':i,'name':node.get('name'),'parent':parents.get(i),'children':node.get('children',[]),'mesh':node.get('mesh'),'extras':node.get('extras',{}),'transforms':transforms})
  if 'mesh' not in node:continue
  mesh=d['meshes'][node['mesh']]
  for pi,p in enumerate(mesh['primitives']):
   assert p.get('mode',4)==4 and set(p['attributes'])=={'POSITION','NORMAL'}
   assert d['accessors'][p['attributes']['POSITION']]['componentType']==5126 and d['accessors'][p['attributes']['NORMAL']]['componentType']==5126
   v=arr(p['attributes']['POSITION']).astype('<f4');norm=arr(p['attributes']['NORMAL']).astype('<f4');f=arr(p['indices']).reshape(-1,3).astype('<u4')
   assert v.shape==norm.shape and np.isfinite(v).all() and np.isfinite(norm).all() and int(f.max())<len(v)
   extras=node.get('extras',{});concept=extras.get('ontologyid');label=extras.get('label');uncertain=concept in [None,'','-'] or label in [None,'','-']
   item={'reference':'female','sourceFile':file,'sourceNode':i,'sourceName':node.get('name'),'sourceParent':parents.get(i),'sourceMesh':node['mesh'],'sourcePrimitive':pi,'sourceLabel':label,'sourceConcept':concept,'sourceExtras':extras,'extras':extras,'vertices':len(v),'triangles':len(f),'positionSHA256':H(v.tobytes()),'normalSHA256':H(norm.tobytes()),'indexSHA256':H(f.tobytes()),'sourceAttributes':p['attributes'],'attrs':p['attributes'],'sourceIndices':p['indices'],'sourceIndexComponentType':d['accessors'][p['indices']]['componentType'],'bounds':[v.min(0).tolist(),v.max(0).tolist()],'sourceId':sid,'id':'ov-female-'+side[0]+'-'+str(i),'side':side,'sourceSide':side,'role':concept if not uncertain else 'unidentified-source-object','group':side,'sourceSHA256':pin,'identityUncertain':uncertain,'provenanceConflict':False,'sourceFrame':'#VHFemaleOrgans; raw glTF coordinates retained','sourceTransforms':transforms}
   assert extras['representation_of']=='http://purl.obolibrary.org/obo/'+concept.replace(':','_')
   assert side in label.lower() and side in node['name'].lower();assert len(mesh['primitives'])==1
   si=topology(f,len(v));unique,vp=np.unique(v,axis=0,return_inverse=True);wf=vp[f];cw=topology(wf,len(unique));pos,pn,upn=counters(v,norm,f);tri=v[f]
   item.update(sourceIndexTopology=si,coordinateWeldedTopology=cw,coordinateWeldedBoundaryEdges=cw['boundaryEdges'],coordinateWeldedNonManifoldEdges=cw['nonManifoldEdges'],coordinateWeldedUniquePositions=len(unique),sourceIndexBoundaryEdges=si['boundaryEdges'],sourceIndexNonManifoldEdges=si['nonManifoldEdges'],maximumEdgeIncidence=si['maximumEdgeIncidence'],repeatedIndexTriangles=sum(len(set(x))<3 for x in f.tolist()),zeroAreaConvertedTriangles=int((np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0).sum()),duplicatePositionOnlyTriangles=sum(x-1 for x in pos.values()),duplicateOrientedPositionNormalTriangles=sum(x-1 for x in pn.values()),duplicateUnorientedPositionNormalTriangles=sum(x-1 for x in upn.values()),normalLengthRange=[float(np.linalg.norm(norm,axis=1).min()),float(np.linalg.norm(norm,axis=1).max())])
   geos[item['id']]=(pos,pn,upn);entries.append(item);refs.append(item)
   aliases.append({'sourceId':sid,'sourceConcept':concept,'sourceLiteralIRI':extras['representation_of'],'canonicalFMALookupIRI':'http://purl.org/sig/ont/fma/fma'+concept.split(':')[1],'currentCrosswalkConcept':'UBERON:0002119' if side=='left' else 'UBERON:0002118','currentCrosswalkFile':'current/official-'+side+'-crosswalk.csv','relation':'Current HRA crosswalk mapping for same source node, not an app-created ontology replacement.'})
 report['references'][file]={'reference':'female','sourceFile':file,'bytes':len(raw),'sha256':pin,'nodes':len(d['nodes']),'meshes':len(d['meshes']),'primitives':sum(len(m['primitives']) for m in d['meshes']),'selected':len(refs),'positions':sum(x['vertices'] for x in refs),'normals':sum(x['vertices'] for x in refs),'triangles':sum(x['triangles'] for x in refs),'boundaryEdges':sum(x['sourceIndexBoundaryEdges'] for x in refs),'nonManifoldEdges':sum(x['sourceIndexNonManifoldEdges'] for x in refs),'coordinateWeldedBoundaryEdges':sum(x['coordinateWeldedBoundaryEdges'] for x in refs),'coordinateWeldedNonManifoldEdges':sum(x['coordinateWeldedNonManifoldEdges'] for x in refs),'bounds':[np.min([x['bounds'][0] for x in refs],axis=0).tolist(),np.max([x['bounds'][1] for x in refs],axis=0).tolist()],'nodeTransforms':False,'sourceAsset':d['asset']}
 for k in ['positions','normals','triangles']:report['totals'][k]+=report['references'][file][k]
 report['totals']['objects']+=len(refs)
checks=[]
for k,(x,a) in enumerate(geos.items()):
 for y,b in list(geos.items())[k+1:]:checks.append({'a':x,'b':y,'exactPositionOnlyTriangles':sum((a[0]&b[0]).values()),'exactOrientedPositionNormalTriangles':sum((a[1]&b[1]).values()),'exactUnorientedPositionNormalTriangles':sum((a[2]&b[2]).values())})
report['exactTrianglePairChecks']=checks;report['exactTriangleOverlaps']=[r for r in checks if any(r[k] for k in ['exactPositionOnlyTriangles','exactOrientedPositionNormalTriangles','exactUnorientedPositionNormalTriangles'])]
report['unidentifiedNodes']=[x['id'] for x in entries if x['identityUncertain']];report['provenanceConflicts']=[];report['selected']=len(entries);report['unselectedPrimitiveCount']=0
if (S/'ontology-check.json').exists():
 ont={x['curie']:x['terms'][0]['label'] for x in json.loads((S/'ontology-check.json').read_text())}
 for item in entries:item['ontologyLabel']=ont[item['sourceConcept']]
for file,value in [('source-hierarchy.json',hierarchy),('source-primitives.json',entries),('selected.json',entries),('source-aliases.json',aliases),('audit.json',report)]:W(file,value)
print(json.dumps({'totals':report['totals'],'pairChecks':checks,'objects':[{k:x[k] for k in ['id','sourceConcept','sourceIndexTopology','coordinateWeldedTopology','duplicatePositionOnlyTriangles','duplicateOrientedPositionNormalTriangles','zeroAreaConvertedTriangles']} for x in entries]},indent=2))
# Verify declared current v1.3 raw payloads against historical geometry. Current
# originals may live only in the non-deployed repository archive.
comparison=[]
CURRENT_PINS={'left':'defd5cdc4b053b4e92193c5864bab2abae1807864ffde8bde7a7cb57f4736609','right':'381df741bf3d2511716e68db3ff70d94c0eda770d28a503af2d9fcb7b65113f8'}
for file,side,sid,pin in FILES:
 old=locate(file).read_bytes();new=locate('current/official-'+side+'.glb').read_bytes();assert H(new)==CURRENT_PINS[side]
 od,oa=decode(old);nd,na=decode(new)
 def payload(d,a):
  p=d['meshes'][0]['primitives'][0]
  return {**{k:a(i).astype('<f4') for k,i in p['attributes'].items()},'indices':a(p['indices']).astype('<u4')}
 op=payload(od,oa);npayload=payload(nd,na);equal={k:np.array_equal(op[k],npayload[k]) for k in op};assert all(equal.values())
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in nd['nodes'])
 comparison.append({'side':side,'historicalBytes':len(old),'currentBytes':len(new),'byteIdentical':old==new,'geometryArrayEquality':equal,'geometrySHA256':{k:H(v.tobytes()) for k,v in npayload.items()},'changedGltfKeys':sorted(k for k in set(od)|set(nd) if od.get(k)!=nd.get(k)),'historicalNode':od['nodes'][0],'currentNode':nd['nodes'][0],'historicalAsset':od['asset'],'currentAsset':nd['asset']})
W('current-comparison.json',{'date':'2026-10-24','recommendation':'Retain historical immutable GLB pins: current v1.3 geometry arrays are exact matches; preserve current metadata, crosswalks, raw GLBs and identity receipts separately.','references':comparison})
# Validate raw retained metadata and ontology receipts without network access.
if (S/'inputs.json').exists():
 for x in json.loads((S/'inputs.json').read_text()):assert H(locate(x['file']).read_bytes())==x['sha256'] and H(locate(x['metadata']).read_bytes())==x['metadataSHA256']
for check in ['ontology-check.json','current-ontology-check.json']:
 if (S/check).exists():
  for x in json.loads((S/check).read_text()):
   raw=locate('ontology/'+x['curie'].replace(':','-')+'.json').read_bytes();assert H(raw)==x['sha256'];terms=json.loads(raw)['_embedded']['terms'];assert len(terms)==1 and terms[0]['is_obsolete'] is False
   side='left' if x['curie'] in ['FMA:7214','UBERON:0002119'] else 'right';assert terms[0]['label'].lower()==side+' ovary'
print('Current source array identity, metadata pins and four exact nonobsolete OLS labels verified.')
