#!/usr/bin/env python3
"""Bounded HRA prostate v1.2 audit; Python3+NumPy, offline. SourceTRS retained in
hierarchy, never baked into selected14 untransformed meshes. Original GLBs may
live in ../../../docs/source-archive/hra-prostate after installation."""
from pathlib import Path
from collections import Counter,defaultdict
import json,hashlib,struct,csv
import numpy as np
S=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
W=lambda f,j:(S/f).write_text(json.dumps(j,indent=2)+'\n')
RAW='3d-vh-m-prostate.glb';PIN='b456bf89571b8ad46f7c01941cdc45d6c2176c1554849755b009819231142321';OLDPIN='ec1023e0a1b81f71865872bb720404abc7bb6378a54ac71fa9f24579b097f48a'
SELECT={8,9,11,12,13,14,16,17,19,20,22,23,25,26}
def locate(f):
 for p in [S/f,S.parents[2]/'docs/source-archive/hra-prostate'/f]:
  if p.exists():return p
 raise FileNotFoundError(f)
def decode(raw):
 assert struct.unpack_from('<4sII',raw)==(b'glTF',2,len(raw));size,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bn,bkind=struct.unpack_from('<II',raw,20+size);assert bkind==0x004e4942 and bn==len(raw)-size-28
 d=json.loads(raw[20:20+size]);buf=raw[28+size:]
 def a(i):
  x=d['accessors'][i];v=d['bufferViews'][x['bufferView']];assert not x.get('sparse') and not x.get('normalized');dt=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[x['componentType']]);w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[x['type']]
  return np.ndarray((x['count'],w),dtype=dt,buffer=buf,offset=v.get('byteOffset',0)+x.get('byteOffset',0),strides=(v.get('byteStride',dt.itemsize*w),dt.itemsize)).copy()
 return d,a
def topo(f,n):
 edges=Counter(tuple(sorted((int(a),int(b)))) for q in f for a,b in zip(q,np.roll(q,-1)));directed=Counter((int(a),int(b)) for q in f for a,b in zip(q,np.roll(q,-1)));adj=defaultdict(set)
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 left=set(adj);components=0
 while left:
  components+=1;todo=[left.pop()]
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in left:left.remove(nxt);todo.append(nxt)
 return {'uniquePositionsOrIndices':n,'usedVertices':len(adj),'edges':len(edges),'faces':len(f),'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'maximumEdgeIncidence':max(edges.values(),default=0),'inconsistentWindingEdges':sum(v==2 and directed[a,b]!=directed[b,a] for (a,b),v in edges.items()),'connectedComponents':components,'eulerCharacteristic':len(adj)-len(edges)+len(f)}
def counters(v,n,f):
 pos=Counter();pn=Counter();upn=Counter()
 for face in f:
  p=[v[k].tobytes() for k in face];pos[b''.join(sorted(p))]+=1;vns=[p[j]+n[k].tobytes() for j,k in enumerate(face)];pn[min(b''.join(vns[j:]+vns[:j]) for j in range(3))]+=1;upn[b''.join(sorted(vns))]+=1
 return pos,pn,upn
raw=locate(RAW).read_bytes();assert H(raw)==PIN;d,a=decode(raw);assert len(d['nodes'])==27 and len(d['meshes'])==18
parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])};hier=[];entries=[];selected=[];geo={};arrays={};crosswalk=list(csv.DictReader((S/'current/latest-crosswalk.csv').open()));cw={r['node_name']:r for r in crosswalk};ont=json.loads((S/'ontology-check.json').read_text());labels={t['curie']:t['terms'][0]['label'] for t in ont}
for ni,node in enumerate(d['nodes']):
 transforms={k:node[k] for k in ['matrix','rotation','scale','translation'] if k in node};hier.append({'reference':'male','sourceFile':RAW,'node':ni,'name':node.get('name'),'parent':parents.get(ni),'children':node.get('children',[]),'mesh':node.get('mesh'),'extras':node.get('extras',{}),'transforms':transforms})
 if 'mesh' not in node:continue
 mesh=d['meshes'][node['mesh']];assert len(mesh['primitives'])==1;p=mesh['primitives'][0];assert p.get('mode',4)==4 and {'POSITION','NORMAL'}<=set(p['attributes'])<={'POSITION','NORMAL','COLOR_0'}
 v=a(p['attributes']['POSITION']).astype('<f4');norm=a(p['attributes']['NORMAL']).astype('<f4');f=a(p['indices']).reshape(-1,3).astype('<u4');assert len(v)==len(norm) and np.isfinite(v).all() and np.isfinite(norm).all() and f.max()<len(v)
 extras=node.get('extras',{});concept=extras.get('ontologyid');label=extras.get('label');uncertain=concept in [None,'','-'];side='left' if node['name'].endswith('_L') else 'right' if node['name'].endswith('_R') else 'unspecified';group='unidentified' if uncertain else 'zones' if ni in {16,17,19,20,22,23,25,26} else 'ends' if ni in {13,14} else 'ducts' if ni in {11,12} else 'landmarks' if ni in {8,9} else 'withheld-context'
 if ni in SELECT:assert not transforms
 if not uncertain:
  assert concept in labels and extras['representation_of']==('http://purl.org/sig/ont/fma/fma'+concept.split(':')[1] if concept.startswith('FMA:') else 'http://purl.obolibrary.org/obo/'+concept.replace(':','_'))
  if node['name'] in cw:assert cw[node['name']]['OntologyID']==concept and cw[node['name']]['label']==label
 si=topo(f,len(v));unique,inverse=np.unique(v,axis=0,return_inverse=True);co=topo(inverse[f],len(unique));pc,pnc,upnc=counters(v,norm,f);geo[ni]=(pc,pnc,upnc);arrays[ni]=(v,norm,f)
 tri=v[f];item={'id':'pr-male-'+str(ni),'reference':'male','group':group,'side':side,'sourceSide':side,'role':concept if not uncertain else 'unidentified-source-object','sourceId':'hra-prostate','sourceFile':RAW,'sourceSHA256':PIN,'sourceNode':ni,'sourceParent':parents.get(ni),'sourceMesh':node['mesh'],'sourcePrimitive':0,'sourceName':node['name'],'sourceLabel':label,'sourceConcept':concept,'sourceExtras':extras,'extras':extras,'sourceAttributes':p['attributes'],'attrs':p['attributes'],'sourceIndices':p['indices'],'sourceIndexComponentType':d['accessors'][p['indices']]['componentType'],'sourceTransforms':transforms,'sourceFrame':'#VHMaleOrgans; raw glTF coordinates retained; selected14 have no node/ancestor transforms','vertices':len(v),'triangles':len(f),'positionSHA256':H(v.tobytes()),'normalSHA256':H(norm.tobytes()),'indexSHA256':H(f.tobytes()),'sourceIndexSHA256':H(a(p['indices']).tobytes()),'bounds':[v.min(0).tolist(),v.max(0).tolist()],'sourceIndexTopology':si,'coordinateWeldedTopology':co,'sourceIndexBoundaryEdges':si['boundaryEdges'],'sourceIndexNonManifoldEdges':si['nonManifoldEdges'],'coordinateWeldedBoundaryEdges':co['boundaryEdges'],'coordinateWeldedNonManifoldEdges':co['nonManifoldEdges'],'coordinateWeldedUniquePositions':len(unique),'repeatedIndexTriangles':sum(len(set(q))<3 for q in f.tolist()),'zeroAreaConvertedTriangles':int((np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0).sum()),'duplicatePositionOnlyTriangles':sum(c-1 for c in pc.values()),'duplicateOrientedPositionNormalTriangles':sum(c-1 for c in pnc.values()),'duplicateUnorientedPositionNormalTriangles':sum(c-1 for c in upnc.values()),'normalLengthRange':[float(np.linalg.norm(norm,axis=1).min()),float(np.linalg.norm(norm,axis=1).max())],'identityUncertain':uncertain,'ontologyLabel':labels.get(concept),'provenanceConflict':False,'sourceNodeType':extras.get('node_type'),'selected':ni in SELECT,'withheldReason':None if ni in SELECT else 'Neighboring duct/gland context excluded from this bounded prostate-core assembly; separate modules remain separate.'}
 if 'COLOR_0' in p['attributes']:color=a(p['attributes']['COLOR_0']);item['sourceColorSHA256']=H(color.tobytes());item['sourceColorCount']=len(color);item['runtimeColorPolicy']='Source vertex color omitted; original retained, teaching material colors replace it.'
 entries.append(item)
 if ni in SELECT:selected.append(item)
checks=[]
for ni,(pc,pnc,upnc) in geo.items():
 for nj,(qc,qnc,uqnc) in geo.items():
  if nj<=ni:continue
  # Exact local-coordinate pairs are scientifically comparable only when neither
  # source node has a transform. The selected14 all satisfy that condition.
  transformed=bool(d['nodes'][ni].get('scale') or d['nodes'][nj].get('scale'))
  checks.append({'a':'pr-male-'+str(ni),'b':'pr-male-'+str(nj),'selectedPair':ni in SELECT and nj in SELECT,'coordinateFrame':'raw local attributes; incomparable for source-TRS nodes' if transformed else 'shared untransformed source coordinates','sourceTransformPresent':transformed,'exactPositionOnlyTriangles':sum((pc&qc).values()),'exactOrientedPositionNormalTriangles':sum((pnc&qnc).values()),'exactUnorientedPositionNormalTriangles':sum((upnc&uqnc).values())})
report={'date':'2026-10-25','dataset':'HRA Visible Human Male prostate modelv1.2; underlying creation15June2024','rawFile':RAW,'rawSHA256':PIN,'rawBytes':len(raw),'sourceNodeCount':len(d['nodes']),'sourceMeshCount':len(d['meshes']),'allPrimitivesAudited':len(entries),'selected':len(selected),'identifiedSelected':sum(not x['identityUncertain'] for x in selected),'unidentifiedNodes':[x['id'] for x in selected if x['identityUncertain']],'withheldNodes':[x['id'] for x in entries if not x['selected']],'selectedTotals':{'objects':len(selected),'positions':sum(x['vertices'] for x in selected),'normals':sum(x['vertices'] for x in selected),'triangles':sum(x['triangles'] for x in selected)},'allTotals':{'objects':len(entries),'positions':sum(x['vertices'] for x in entries),'normals':sum(x['vertices'] for x in entries),'triangles':sum(x['triangles'] for x in entries)},'sourceAsset':d['asset'],'selectedNodeTransforms':False,'allHierarchy': 'source-hierarchy.json','exactTrianglePairChecks':checks,'exactTriangleOverlaps':[x for x in checks if not x['sourceTransformPresent'] and any(x[k] for k in ['exactPositionOnlyTriangles','exactOrientedPositionNormalTriangles','exactUnorientedPositionNormalTriangles'])],'gaps':['No urethra geometry. Historicalv1.1 crosswalk named it without geometry; currentv1.2 removes that row.','Left prostate-duct named node12 lacks ontology identity and crosswalk row; do not borrow right identity.','No source microscopic acini, basal/luminal cells, glandular ducts at histological scale, smooth-muscle cells, nerve or blood-vessel trees.','Source zones are model-labelled macroscopic surfaces, not registered histology, measured histological boundaries, disease distribution or functional lumen proof.','No same-donor/app registration to earlier modules.']}
# Compare full authenticcurrent source with immutablehistorical bytes.
old=locate('VH_M_Prostate.glb').read_bytes();assert H(old)==OLDPIN;od,oa=decode(old);comparison=[]
for ni,item in [(x['sourceNode'],x) for x in entries]:
 op=od['meshes'][od['nodes'][ni]['mesh']]['primitives'][0];np_=d['meshes'][d['nodes'][ni]['mesh']]['primitives'][0];equal={k:np.array_equal(oa(i),a(np_['attributes'][k])) for k,i in op['attributes'].items()};equal['orderedIndices']=np.array_equal(oa(op['indices']),a(np_['indices']));assert ni not in SELECT or all(equal.values())
 comparison.append({'node':ni,'name':item['sourceName'],'selected':ni in SELECT,'arrayEquality':equal,'historicalTransforms':{k:od['nodes'][ni][k] for k in ['matrix','translation','rotation','scale'] if k in od['nodes'][ni]},'currentTransforms':item['sourceTransforms'],'historicalExtras':od['nodes'][ni].get('extras',{}),'currentExtras':item['sourceExtras']})
current={'date':'2026-10-25','historicalFile':'VH_M_Prostate.glb','historicalSHA256':OLDPIN,'historicalBytes':len(old),'currentFile':RAW,'currentSHA256':PIN,'currentBytes':len(raw),'selectedGeometryArraysAllEqual':True,'allObjectsGeometryEqual':all(all(c['arrayEquality'].values()) for c in comparison),'recommendation':'Import currentv1.2 selected14core without transforms. AllselectedP/N/indices equal historicalv1.1; currentmetadata corrections retained. Source changed positions/normals and introducedTRS only for excludedvasnodes3/4.','objects':comparison,'historicalOnlyCrosswalkNames':sorted({x['node_name'] for x in csv.DictReader((S/'current/crosswalk.csv').open())}-set(cw)),'currentCrosswalkNamesWithoutRawNodes':sorted(set(cw)-{n.get('name') for n in d['nodes']})}
for t in ont:
 b=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(b)==t['sha256'];terms=json.loads(b)['_embedded']['terms'];assert len(terms)==1 and terms[0]['is_obsolete'] is False and terms[0]['label']==t['terms'][0]['label']
for f,j in [('source-hierarchy.json',hier),('source-primitives.json',entries),('selected.json',selected),('audit.json',report),('current-comparison.json',current)]:W(f,j)
print(json.dumps({'selected':report['selectedTotals'],'topology':[{'id':x['id'],'sourceIndex':x['sourceIndexTopology'],'coordinate':x['coordinateWeldedTopology'],'degenerate':x['zeroAreaConvertedTriangles'],'duplicate':x['duplicatePositionOnlyTriangles']} for x in selected],'selectedOverlaps':[c for c in report['exactTriangleOverlaps'] if c['selectedPair']]},indent=2))
