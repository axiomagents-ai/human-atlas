#!/usr/bin/env python3
"""Pinned historical HRA urethra release-v1.2 audit, offline Python3 + NumPy.
Originals may live under docs/source-archive/hra-urethra after installation.
No repair, registration, transform baking or identity inference.
"""
from pathlib import Path
from collections import Counter,defaultdict
import json,struct,hashlib
import numpy as np
S=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda f,j:(S/f).write_text(json.dumps(j,indent=2)+'\n')
RAW='VH_M_Urethra.glb';PIN='5cd26495cb6c674e04393ea3ed467c0ab29af870a591623f822b7e0adde4d62d';OLD='historical/VH_M_Urethra-v1.1.glb';OLDPIN='b58ba1b626d1f18957821578931a39666aa15797da31d9d554c038395eece5d8'
def locate(f):
 for p in [S/f,S.parents[2]/'docs/source-archive/hra-urethra'/f]:
  if p.exists():return p
 raise FileNotFoundError(f)
def decode(raw):
 assert struct.unpack_from('<4sII',raw)==(b'glTF',2,len(raw));sz,k=struct.unpack_from('<II',raw,12);assert k==0x4e4f534a;bn,bk=struct.unpack_from('<II',raw,20+sz);assert bk==0x004e4942 and bn==len(raw)-28-sz;d=json.loads(raw[20:20+sz]);buf=raw[28+sz:]
 def arr(i):
  a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];assert not a.get('sparse') and not a.get('normalized');dt=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
  return np.ndarray((a['count'],w),dtype=dt,buffer=buf,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',dt.itemsize*w),dt.itemsize)).copy()
 return d,arr
def topo(f,n):
 edges=Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));directions=Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)));adj=defaultdict(set)
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 remaining=set(adj);cc=0
 while remaining:
  cc+=1;todo=[remaining.pop()]
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in remaining:remaining.remove(nxt);todo.append(nxt)
 return {'uniquePositionsOrIndices':n,'usedVertices':len(adj),'edges':len(edges),'faces':len(f),'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'maximumEdgeIncidence':max(edges.values(),default=0),'inconsistentWindingEdges':sum(v==2 and directions[a,b]!=directions[b,a] for (a,b),v in edges.items()),'connectedComponents':cc,'eulerCharacteristic':len(adj)-len(edges)+len(f)}
def counts(p,n,f):
 pc=Counter();pn=Counter();upn=Counter()
 for face in f:
  pts=[p[k].tobytes() for k in face];pc[b''.join(sorted(pts))]+=1;pair=[pts[j]+n[k].tobytes() for j,k in enumerate(face)];pn[min(b''.join(pair[j:]+pair[:j]) for j in range(3))]+=1;upn[b''.join(sorted(pair))]+=1
 return pc,pn,upn
raw=locate(RAW).read_bytes();assert H(raw)==PIN;old=locate(OLD).read_bytes();assert H(old)==OLDPIN;d,a=decode(raw);od,oa=decode(old);assert len(d['nodes'])==3 and len(d['meshes'])==2;assert not any(any(k in n for k in ['translation','scale','rotation','matrix']) for n in d['nodes']);parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])}
terms=json.loads((S/'ontology-check.json').read_text());labels={t['curie']:t['terms'][0]['label'] for t in terms};hier=[];entries=[];geo={};comparison=[]
for ni,node in enumerate(d['nodes']):
 hier.append({'reference':'male','sourceFile':RAW,'node':ni,'name':node.get('name'),'parent':parents.get(ni),'children':node.get('children',[]),'mesh':node.get('mesh'),'extras':node.get('extras',{}),'transforms':{}})
 if 'mesh' not in node:continue
 pr=d['meshes'][node['mesh']]['primitives'];assert len(pr)==1;pr=pr[0];assert pr.get('mode',4)==4 and set(pr['attributes'])=={'POSITION','NORMAL','COLOR_0'}
 p=a(pr['attributes']['POSITION']).astype('<f4');n=a(pr['attributes']['NORMAL']).astype('<f4');f=a(pr['indices']).astype('<u4').reshape(-1,3);c=a(pr['attributes']['COLOR_0']);assert len(p)==len(n)==len(c) and np.isfinite(p).all() and np.isfinite(n).all() and f.max()<len(p)
 extras=node['extras'];concept=extras['ontologyid'];unknown=concept=='-';assert extras['source_spatial_entity']=='#VHMaleOrgans'
 assert (ni==1 and unknown and extras['label']==extras['representation_of']=='-' and node['name']=='VH_M_other_urethra') or (ni==2 and concept=='UBERON:0001335' and extras['label']==labels[concept] and extras['representation_of']=='http://purl.obolibrary.org/obo/UBERON_0001335')
 si=topo(f,len(p));unique,inverse=np.unique(p,axis=0,return_inverse=True);co=topo(inverse[f],len(unique));pc,pnc,upnc=counts(p,n,f);geo[ni]=(pc,pnc,upnc);tri=p[f]
 r={'id':'ur-male-'+str(ni),'reference':'male','group':'unidentified' if unknown else 'region','side':'unspecified','sourceSide':'unspecified','role':'unidentified-source-object' if unknown else concept,'sourceId':'hra-urethra','sourceFile':RAW,'sourceSHA256':PIN,'sourceNode':ni,'sourceParent':parents.get(ni),'sourceMesh':node['mesh'],'sourcePrimitive':0,'sourceName':node['name'],'sourceLabel':extras['label'],'sourceConcept':concept,'sourceExtras':extras,'sourceAttributes':pr['attributes'],'sourceIndices':pr['indices'],'sourceIndexComponentType':d['accessors'][pr['indices']]['componentType'],'sourceTransforms':{},'sourceFrame':'#VHMaleOrgans; raw glTF coordinates/metre-scale values retained; no source node or ancestor transforms. No app placement or registration applied.','vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexSHA256':H(f.tobytes()),'sourceIndexSHA256':H(a(pr['indices']).tobytes()),'sourceColorSHA256':H(c.tobytes()),'sourceColorCount':len(c),'runtimeColorPolicy':'Original COLOR_0 remains in raw GLB; omitted from runtime derivative and replaced with teaching colours.','bounds':[p.min(0).tolist(),p.max(0).tolist()],'sourceIndexTopology':si,'coordinateWeldedTopology':co,'sourceIndexBoundaryEdges':si['boundaryEdges'],'sourceIndexNonManifoldEdges':si['nonManifoldEdges'],'coordinateWeldedBoundaryEdges':co['boundaryEdges'],'coordinateWeldedNonManifoldEdges':co['nonManifoldEdges'],'coordinateWeldedUniquePositions':len(unique),'repeatedIndexTriangles':sum(len(set(face))<3 for face in f.tolist()),'zeroAreaConvertedTriangles':int((np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0).sum()),'duplicatePositionOnlyTriangles':sum(v-1 for v in pc.values()),'duplicateOrientedPositionNormalTriangles':sum(v-1 for v in pnc.values()),'duplicateUnorientedPositionNormalTriangles':sum(v-1 for v in upnc.values()),'normalLengthRange':[float(np.linalg.norm(n,axis=1).min()),float(np.linalg.norm(n,axis=1).max())],'identityUncertain':unknown,'ontologyLabel':None if unknown else labels[concept],'provenanceConflict':False,'selected':True}
 entries.append(r);op=od['meshes'][od['nodes'][ni]['mesh']]['primitives'][0];eq={k:np.array_equal(a(idx),oa(op['attributes'][k])) for k,idx in pr['attributes'].items()};eq['orderedIndices']=np.array_equal(f,oa(op['indices']).astype('<u4').reshape(-1,3));comparison.append({'positionsMaximumAbsoluteDifference':float(np.abs(p-oa(op['attributes']['POSITION']).astype('<f4')).max()),'normalsMaximumAbsoluteDifference':float(np.abs(n-oa(op['attributes']['NORMAL']).astype('<f4')).max()),'node':ni,'sourceName':node['name'],'arrayEquality':eq,'sourceExtras':extras,'historicalExtras':od['nodes'][ni]['extras']})
pairs=[]
for ni,cs in geo.items():
 for nj,ds in geo.items():
  if nj<=ni:continue
  pairs.append({'a':'ur-male-'+str(ni),'b':'ur-male-'+str(nj),'exactPositionOnlyTriangles':sum((cs[0]&ds[0]).values()),'exactOrientedPositionNormalTriangles':sum((cs[1]&ds[1]).values()),'exactUnorientedPositionNormalTriangles':sum((cs[2]&ds[2]).values())})
report={'date':'2026-10-25','dataset':'Historical HRA release-container v1.2 standalone VH_M_Urethra.glb, not a current dedicated urethra catalogue model','sourceFile':RAW,'sourceSHA256':PIN,'sourceBytes':len(raw),'sourceAsset':d['asset'],'sourceMaterialNames':[x.get('name') for x in d.get('materials',[])],'entries':entries,'sourceNodeCount':3,'sourceMeshCount':2,'selectedTotals':{'objects':2,'positions':sum(x['vertices'] for x in entries),'normals':sum(x['vertices'] for x in entries),'triangles':sum(x['triangles'] for x in entries)},'identityCoverage':{'identified':1,'unidentified':1,'defaultVisible':1},'referenceCoverage':{'male':2,'female':0},'exactTrianglePairChecks':pairs,'exactTriangleOverlaps':[p for p in pairs if any(p[k] for k in ['exactPositionOnlyTriangles','exactOrientedPositionNormalTriangles','exactUnorientedPositionNormalTriangles'])],'gaps':['Only one resolved prostatic-part identity; other named object has no source anatomical label or ontology identity.','No source-defined membranous/spongy/terminal regional segmentation, epithelial cells or wall layers.','No female urethra model in bounded checked HRA paths/catalogue. This is source availability, not an anatomical absence claim.','No complete source continuity or registered connection to app bladder/prostate/other modules; no patent lumen or functional voiding/transport model.','Material name ureter_mat3 is a display-material name, not an anatomical identity. No ureter substitution.','No dedicated urethra model DOI, date or reviewer was found; archived release/library provenance and global licence remain explicit.']}
comparisonDoc={'date':'2026-10-25','historicalRelease':'v1.1','importedRelease':'v1.2','historicalFile':OLD,'historicalSHA256':OLDPIN,'historicalBytes':len(old),'importedFile':RAW,'importedSHA256':PIN,'importedBytes':len(raw),'allGeometryArraysEqual':all(all(x['arrayEquality'].values()) for x in comparison),'objects':comparison,'metadataChanges':'v1.2 prostatic urethra glb_file_of_single_organs no longer names the separate prostate GLB; material name changes ureter_mat6 to ureter_mat3. No anatomical identity is inferred from material naming.'}
for t in terms:
 raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['label']==t['terms'][0]['label'] and actual[0]['is_obsolete'] is False
for pin in json.loads((S/'source-pins.json').read_text())['files']:
 b=locate(pin['file']).read_bytes();assert len(b)==pin['bytes'] and H(b)==pin['sha256']
for file,j in [('selected.json',entries),('source-primitives.json',entries),('source-hierarchy.json',hier),('audit.json',report),('historical-comparison.json',comparisonDoc)]:W(file,j)
print(json.dumps({'totals':report['selectedTotals'],'entries':[{k:r[k] for k in ['id','sourceConcept','vertices','triangles','sourceIndexTopology','coordinateWeldedTopology','zeroAreaConvertedTriangles','duplicatePositionOnlyTriangles']} for r in entries],'pairs':pairs,'historicalEqual':comparisonDoc['allGeometryArraysEqual']},indent=2))
