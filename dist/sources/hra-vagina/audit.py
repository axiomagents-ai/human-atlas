#!/usr/bin/env python3
"""Bounded HRA united-female v1.10 vagina audit. Offline Python3 + NumPy.
Full original source is losslessly gzip-compressed and chunked for Git storage.
No registration, repair, transform baking, app approval or patent-join inference.
"""
from pathlib import Path
from collections import Counter,defaultdict
import json,struct,hashlib,gzip,io,csv,re
import numpy as np
S=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda f,j:(S/f).write_text(json.dumps(j,indent=2)+'\n')
def locate(f):
 for p in [S/f,S.parents[2]/'docs/source-archive/hra-vagina'/f]:
  if p.exists():return p
 raise FileNotFoundError(f)
class ChunkStream(io.RawIOBase):
 def __init__(self,paths):self.paths=iter(paths);self.current=None
 def readable(self):return True
 def readinto(self,b):
  while True:
   if self.current is None:
    try:self.current=next(self.paths).open('rb')
    except StopIteration:return 0
   n=self.current.readinto(b)
   if n:return n
   self.current.close();self.current=None
manifest=json.loads((S/'archive-manifest.json').read_text());compressed=hashlib.sha256();csize=0
for part in manifest['parts']:
 p=locate(part['file']);b=p.read_bytes();assert len(b)==part['bytes'] and H(b)==part['sha256'];compressed.update(b);csize+=len(b)
assert compressed.hexdigest()==manifest['compressedSHA256'] and csize==manifest['compressedBytes']
# Verify original SHA and exact retained JSON/accessor ranges streaming, avoiding 374MB RAM expansion.
ranges=json.loads((S/'source-accessor-ranges.json').read_text());extra=locate(ranges['extractFile']).read_bytes();assert H(extra)==ranges['extractSHA256'] and len(extra)==ranges['extractBytes']
rawjson=locate(ranges['sourceJSONFile']).read_bytes();assert H(rawjson)==ranges['sourceJSONSHA256'];d=json.loads(rawjson)
checks=[{'offset':20,'bytes':len(rawjson),'expected':rawjson,'what':'source JSON'}]+[{'offset':r['sourceFileByteOffset'],'bytes':r['bytes'],'expected':extra[r['extractByteOffset']:r['extractByteOffset']+r['bytes']],'what':str((r['node'],r['semantic']))} for r in ranges['ranges']]
rawhash=hashlib.sha256();size=0;head=b'';checked={x['what']:bytearray() for x in checks}
with gzip.GzipFile(fileobj=io.BufferedReader(ChunkStream([locate(p['file']) for p in manifest['parts']])),mode='rb') as g:
 while b:=g.read(1024*1024):
  rawhash.update(b)
  if size==0:head=b
  for c in checks:
   left=max(size,c['offset']);right=min(size+len(b),c['offset']+c['bytes'])
   if right>left:checked[c['what']].extend(b[left-size:right-size])
  size+=len(b)
assert size==manifest['originalBytes']==ranges['sourceBytes'] and rawhash.hexdigest()==manifest['originalSHA256']==ranges['sourceSHA256']
assert struct.unpack_from('<4sII',head)==(b'glTF',2,size) and struct.unpack_from('<II',head,12)==(len(rawjson),0x4e4f534a)
assert struct.unpack_from('<II',head,20+len(rawjson))==(size-28-len(rawjson),0x004e4942)
for r in ranges['ranges']:
 pr=d['meshes'][d['nodes'][r['node']]['mesh']]['primitives'][0];ix=pr['indices'] if r['semantic']=='INDICES' else pr['attributes'][r['semantic']];a=d['accessors'][ix];v=d['bufferViews'][a['bufferView']];element={5126:4,5123:2}[a['componentType']]*{'VEC3':3,'SCALAR':1}[a['type']]
 assert not a.get('sparse') and not a.get('normalized') and v.get('byteStride',element)==element
 assert ix==r['sourceAccessor'] and a['componentType']==r['componentType'] and a['count']==r['count'] and a['type']==r['type']
 assert r['sourceFileByteOffset']==28+len(rawjson)+v.get('byteOffset',0)+a.get('byteOffset',0) and r['bytes']==element*a['count']
for c in checks:assert bytes(checked[c['what']])==c['expected'],c['what']
def arr(ni,semantic):
 r=next(r for r in ranges['ranges'] if r['node']==ni and r['semantic']==semantic);b=extra[r['extractByteOffset']:r['extractByteOffset']+r['bytes']];assert H(b)==r['sha256'];return np.frombuffer(b,dtype='<f4' if r['componentType']==5126 else '<u2').reshape(-1,3) if semantic!='INDICES' else np.frombuffer(b,dtype='<u2').astype('<u4').reshape(-1,3)
def topo(f,n):
 edges=Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));directions=Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)));adj=defaultdict(set)
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 remaining=set(adj);cc=0;components=[]
 while remaining:
  cc+=1;todo=[remaining.pop()];component=set(todo)
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in remaining:remaining.remove(nxt);todo.append(nxt);component.add(nxt)
  ce={edge:v for edge,v in edges.items() if edge[0] in component};nf=sum(int(face[0]) in component for face in f);components.append({'vertices':len(component),'edges':len(ce),'faces':nf,'boundaryEdges':sum(v==1 for v in ce.values()),'eulerCharacteristic':len(component)-len(ce)+nf})
 return {'components':components,'uniquePositionsOrIndices':n,'usedVertices':len(adj),'edges':len(edges),'faces':len(f),'boundaryEdges':sum(v==1 for v in edges.values()),'nonManifoldEdges':sum(v>2 for v in edges.values()),'maximumEdgeIncidence':max(edges.values(),default=0),'inconsistentWindingEdges':sum(v==2 and directions[a,b]!=directions[b,a] for (a,b),v in edges.items()),'connectedComponents':cc,'eulerCharacteristic':len(adj)-len(edges)+len(f)}
def counts(p,n,f):
 pc=Counter();pn=Counter();upn=Counter()
 for face in f:
  pts=[p[k].tobytes() for k in face];pc[b''.join(sorted(pts))]+=1;pair=[pts[j]+n[k].tobytes() for j,k in enumerate(face)];pn[min(b''.join(pair[j:]+pair[:j]) for j in range(3))]+=1;upn[b''.join(sorted(pair))]+=1
 return pc,pn,upn
parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])};entries=[];geo={};hier=[];related={0,426,437,438}
for ni in sorted(related):
 node=d['nodes'][ni];hier.append({'reference':'female','sourceFile':'3d-vh-f-united.glb','node':ni,'name':node.get('name'),'parent':parents.get(ni),'children':node.get('children',[]),'mesh':node.get('mesh'),'extras':node.get('extras',{}),'transforms':{k:node[k] for k in ['translation','rotation','scale','matrix'] if k in node}})
assert all(not n['transforms'] for n in hier)
for ni in [437,438]:
 node=d['nodes'][ni];pr=d['meshes'][node['mesh']]['primitives'];assert len(pr)==1;pr=pr[0];assert pr.get('mode',4)==4 and set(pr['attributes'])=={'POSITION','NORMAL'}
 p=arr(ni,'POSITION');n=arr(ni,'NORMAL');f=arr(ni,'INDICES');assert len(p)==len(n) and np.isfinite(p).all() and np.isfinite(n).all() and f.max()<len(p)
 extras=node['extras'];concept=extras['ontologyid'];unknown=concept=='-';assert extras['source_spatial_entity']=='#VHFemaleOrgans'
 assert (ni==437 and node['name']=='VH_F_vagina' and concept=='UBERON:0000996' and extras['label']=='vagina' and extras['representation_of']=='http://purl.obolibrary.org/obo/UBERON_0000996') or (ni==438 and unknown and extras['label']==extras['representation_of']=='-' and extras['anatomical_structure_of']=='#VHFUterus')
 chain=[];a=ni
 while True:
  chain.append(a)
  if a not in parents:break
  a=parents[a]
 assert all(not any(k in d['nodes'][a] for k in ['translation','rotation','scale','matrix']) for a in chain)
 si=topo(f,len(p));unique,inverse=np.unique(p,axis=0,return_inverse=True);co=topo(inverse[f],len(unique));pc,pnc,upnc=counts(p,n,f);geo[ni]=(pc,pnc,upnc);tri=p[f]
 r={'id':'vg-female-'+str(ni),'reference':'female','group':'excluded' if unknown else 'organ','side':'unspecified','sourceSide':'unspecified','role':'unidentified-excluded-source-child' if unknown else concept,'sourceId':'hra-vagina','sourceFile':'3d-vh-f-united.glb','sourceSHA256':manifest['originalSHA256'],'sourceNode':ni,'sourceParent':parents.get(ni),'sourceMesh':node['mesh'],'sourcePrimitive':0,'sourceName':node['name'],'sourceLabel':extras['label'],'sourceConcept':concept,'sourceExtras':extras,'sourceAttributes':pr['attributes'],'sourceIndices':pr['indices'],'sourceIndexComponentType':d['accessors'][pr['indices']]['componentType'],'sourceTransforms':{},'sourceAncestorChain':chain,'sourceFrame':'#VHFemaleOrgans; exact original glTF coordinates retained, no selected node or ancestor transforms, no app registration or spatial placement applied.','vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexSHA256':H(f.tobytes()),'sourceIndexSHA256':next(r['sha256'] for r in ranges['ranges'] if r['node']==ni and r['semantic']=='INDICES'),'bounds':[p.min(0).tolist(),p.max(0).tolist()],'sourceIndexTopology':si,'coordinateWeldedTopology':co,'sourceIndexBoundaryEdges':si['boundaryEdges'],'sourceIndexNonManifoldEdges':si['nonManifoldEdges'],'coordinateWeldedBoundaryEdges':co['boundaryEdges'],'coordinateWeldedNonManifoldEdges':co['nonManifoldEdges'],'coordinateWeldedUniquePositions':len(unique),'repeatedIndexTriangles':sum(len(set(face))<3 for face in f.tolist()),'zeroAreaConvertedTriangles':int((np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0).sum()),'duplicatePositionOnlyTriangles':sum(v-1 for v in pc.values()),'duplicateOrientedPositionNormalTriangles':sum(v-1 for v in pnc.values()),'duplicateUnorientedPositionNormalTriangles':sum(v-1 for v in upnc.values()),'normalLengthRange':[float(np.linalg.norm(n,axis=1).min()),float(np.linalg.norm(n,axis=1).max())],'identityUncertain':unknown,'ontologyLabel':None if unknown else 'vagina','provenanceConflict':False,'selected':not unknown,'exclusionReason':'Source child has unresolved anatomical identity and source anatomical_structure_of points to uterus; not imported or relabelled from its name.' if unknown else None}
 entries.append(r)
pairs=[{'a':entries[0]['id'],'b':entries[1]['id'],'exactPositionOnlyTriangles':sum((geo[437][0]&geo[438][0]).values()),'exactOrientedPositionNormalTriangles':sum((geo[437][1]&geo[438][1]).values()),'exactUnorientedPositionNormalTriangles':sum((geo[437][2]&geo[438][2]).values())}]
# Exact coincident source boundaries are a computational observation, not anatomical identity or luminal patency.
positionSets=[];boundarySets=[]
for ni in [437,438]:
 p=arr(ni,'POSITION');f=arr(ni,'INDICES');edges=Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)))
 positionSets.append(set(x.tobytes() for x in p));boundarySets.append(set(b''.join(sorted((p[a].tobytes(),p[b].tobytes()))) for (a,b),count in edges.items() if count==1))
pairs[0]['exactSharedPositions']=len(positionSets[0]&positionSets[1]);pairs[0]['exactSharedBoundaryEdges']=len(boundarySets[0]&boundarySets[1]);pairs[0]['interpretation']='Exact boundary coincidence only; unresolved child identity and no patent physical or anatomical join inferred.'
catalog=[{'node':i,'mesh':n.get('mesh'),'name':n.get('name'),'parent':parents.get(i),'label':n.get('extras',{}).get('label'),'ontologyid':n.get('extras',{}).get('ontologyid'),'representation_of':n.get('extras',{}).get('representation_of')} for i,n in enumerate(d['nodes'])]
sourceMatches=[r for r in catalog if re.search(r'vagin',json.dumps(r),re.I)];assert len(sourceMatches)==2
crosswalk=list(csv.DictReader((S/'united-female-v1.10-crosswalk.csv').read_text().splitlines()));matches=[r for r in crosswalk if re.search('vagin',str(r),re.I)];assert matches==[{'node_name':'VH_F_vagina','OntologyID':'UBERON:0000996','label':'vagina'}]
report={'date':'2026-10-26','dataset':'Current HRA united-female whole-body assembly v1.10; selected vagina object, not a standalone vagina model version','sourceFile':'3d-vh-f-united.glb','sourceSHA256':manifest['originalSHA256'],'sourceBytes':size,'sourceAsset':d['asset'],'sourceMaterialNames':[x.get('name') for x in d.get('materials',[])],'sourceNodeCount':len(d['nodes']),'sourceMeshCount':len(d['meshes']),'selectedTotals':{'objects':1,'positions':4461,'normals':4461,'triangles':8780},'auditedExcludedTotals':{'objects':1,'positions':1952,'normals':1952,'triangles':3766},'entries':entries,'sourceIdentityMatches':sourceMatches,'crosswalkMatches':matches,'referenceCoverage':{'female':1,'male':0},'exactTrianglePairChecks':pairs,'gaps':['One selected gross surface, without source-defined tissue layers or epithelial cells, vaginal subdivisions, glands, nerves, vessels, lumen wall thickness or functional measurements.','Excluded child438 is source-name-only cervicovaginal_junction with all anatomical label/ontology/representation fields unresolved and source_structure_of uterus. Hierarchy is retained without treating it as an identified structure or a patent physical join.','Source parent/child relations do not prove registered microscopic anatomy, a patent cervicovaginal join or anatomical accuracy.','No rest/distension state, cycle/age-dependent epithelial thickness, hormonal response, disease, clinical or transport interpretation is supplied.']}
tree=json.loads(locate('archive/hra-tree.json').read_text());retainedCatalog=json.loads((S/'retained-hra-ref-organ-catalog.json').read_text());retainedEntries=retainedCatalog['@graph']
retainedTreeMatches=[r for r in tree['tree'] if re.search('vagin',r['path'],re.I)];retainedCatalogMatches=[r for r in retainedEntries if re.search('vagin',json.dumps(r),re.I)]
tableChecks=[]
for filename in ['isa_parts_list_e.txt','partof_parts_list_e.txt','isa_element_parts.txt','partof_element_parts.txt']:
 lines=locate('archive/'+filename).read_text().splitlines();hits=[line for line in lines if re.search(r'vagin|FMA19949|UBERON.?0000996',line,re.I)];tableChecks.append({'file':'archive/'+filename,'dataRows':len(lines)-1,'matches':hits})
retainedPelvis=list(csv.DictReader((S/'retained-pelvis-female-crosswalk.csv').read_text().splitlines()));retainedPelvisMatches=[r for r in retainedPelvis if re.search('vagin',str(r),re.I)]
availability={'date':'2026-10-26','retainedDiscoverySnapshotDate':'2026-10-24','retainedHraCommit':tree['sha'],'retainedHraPaths':len(tree['tree']),'retainedHraTruncated':tree['truncated'],'retainedVaginaPathMatches':retainedTreeMatches,'retainedCatalogEntries':len(retainedEntries),'retainedDedicatedVaginaCatalogMatches':retainedCatalogMatches,'retainedPelvisCrosswalkDate':'2026-10-25','retainedPelvisCrosswalkRows':len(retainedPelvis),'retainedPelvisVaginaMatches':retainedPelvisMatches,'bodyParts3dTables':tableChecks,'freshEvidence':'Official HRA united-female v1.10 whole-body assembly metadata, fullGLB and crosswalk fetched26October2026. Dedicatedorgan catalog/path absence does not exclude nested whole-assembly anatomy.','currentAssemblyNodes':len(d['nodes']),'currentAssemblyMeshes':len(d['meshes']),'currentCrosswalkRows':len(crosswalk),'currentCrosswalkVaginaMatches':matches,'actualAssemblySourceMatches':sourceMatches,'chosenNodes':[437],'auditedExcludedNodes':[438],'referenceCoverage':{'female':1,'male':0},'scopeLimit':'Bounded source availability result. No universal absence or standalone vagina model/version claim. Current whole-body assembly explicitly supplies an identified vagina object; no neighboring source organs or unresolved child are imported.'}
W('availability.json',availability)
terms=json.loads((S/'ontology-check.json').read_text())
for t in terms:
 raw=locate('ontology/'+t['curie'].replace(':','-')+'.json').read_bytes();assert H(raw)==t['sha256'];actual=json.loads(raw)['_embedded']['terms'];assert len(actual)==1 and actual[0]['label']==t['terms'][0]['label'] and actual[0]['is_obsolete'] is False
for pin in json.loads((S/'source-pins.json').read_text())['files']:
 b=locate(pin['file']).read_bytes();assert len(b)==pin['bytes'] and H(b)==pin['sha256'],pin['file']
for file,j in [('selected.json',[entries[0]]),('excluded.json',[entries[1]]),('source-primitives.json',entries),('source-hierarchy.json',hier),('audit.json',report)]:W(file,j)
catfile='archive/full-source-catalogue.json'
try:catpath=locate(catfile)
except FileNotFoundError:catpath=S/catfile
catpath.write_text(json.dumps(catalog,indent=2)+'\n')
print(json.dumps({'totals':report['selectedTotals'],'entries':[{k:r[k] for k in ['id','sourceConcept','selected','vertices','triangles','sourceIndexTopology','coordinateWeldedTopology','zeroAreaConvertedTriangles','duplicatePositionOnlyTriangles']} for r in entries],'pairs':pairs,'verifiedOriginalBytes':size,'verifiedCompressedBytes':csize},indent=2))
