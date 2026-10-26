#!/usr/bin/env python3
"""Offline exact female sternum audit. Reuses the already-retained complete HRA original.
Run from installed layout, or pass the Human Atlas repository root as argv[1].
No registration, repair, welding, source ID substitution or anatomical acceptance.
"""
from pathlib import Path
from collections import Counter,defaultdict
import json,struct,hashlib,gzip,io,sys,csv
import numpy as np
S=Path(__file__).resolve().parent;R=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else S.parents[2]
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_text());W=lambda f,x:(S/f).write_text(json.dumps(x,indent=2)+'\n')
def locate(f):
 for p in [S/f,R/'docs/source-archive/hra-sternum'/f]:
  if p.exists():return p
 raise FileNotFoundError(f)
prior=J(S/'prior-source.json');pmraw=(R/prior['archiveManifest']).read_bytes();assert H(pmraw)==prior['archiveManifestSHA256'];manifest=json.loads(pmraw);A=R/prior['archiveRoot'];compressed=hashlib.sha256();compressedBytes=0
for part in manifest['parts']:
 b=(A/part['file']).read_bytes();assert len(b)==part['bytes'] and H(b)==part['sha256'];compressed.update(b);compressedBytes+=len(b)
assert compressedBytes==manifest['compressedBytes'] and compressed.hexdigest()==manifest['compressedSHA256']
rawjson=locate('archive/source-glb-json.bin').read_bytes();d=json.loads(rawjson);ranges=J(S/'source-accessor-ranges.json');extract=locate(ranges['extractFile']).read_bytes();assert H(rawjson)==ranges['sourceJSONSHA256'] and H(extract)==ranges['extractSHA256'] and len(extract)==ranges['extractBytes']
assert rawjson==(R/prior['sourceJSON']).read_bytes()
checks=[dict(offset=20,bytes=len(rawjson),expected=rawjson,what='JSON')]+[dict(offset=r['sourceFileByteOffset'],bytes=r['bytes'],expected=extract[r['extractByteOffset']:r['extractByteOffset']+r['bytes']],what=str((r['node'],r['semantic']))) for r in ranges['ranges']]
class ChunkStream(io.RawIOBase):
 def __init__(self):self.parts=iter(manifest['parts']);self.f=None
 def readable(self):return True
 def readinto(self,b):
  while True:
   if self.f is None:
    try:self.f=(A/next(self.parts)['file']).open('rb')
    except StopIteration:return 0
   n=self.f.readinto(b)
   if n:return n
   self.f.close();self.f=None
received={c['what']:bytearray() for c in checks};original=hashlib.sha256();size=0;head=b''
with gzip.GzipFile(fileobj=io.BufferedReader(ChunkStream()),mode='rb') as g:
 while chunk:=g.read(1024*1024):
  original.update(chunk)
  if size==0:head=chunk
  for c in checks:
   left=max(size,c['offset']);right=min(size+len(chunk),c['offset']+c['bytes'])
   if right>left:received[c['what']].extend(chunk[left-size:right-size])
  size+=len(chunk)
assert size==manifest['originalBytes']==prior['originalBytes']==374505632 and original.hexdigest()==manifest['originalSHA256']==prior['originalSHA256']=='95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422'
assert struct.unpack_from('<4sII',head)==(b'glTF',2,size) and struct.unpack_from('<II',head,12)==(len(rawjson),0x4e4f534a)
for c in checks:assert bytes(received[c['what']])==c['expected'],c['what']
for r in ranges['ranges']:
 n=d['nodes'][r['node']];pr=d['meshes'][n['mesh']]['primitives'][0];ix=pr['indices'] if r['semantic']=='INDICES' else pr['attributes'][r['semantic']];a=d['accessors'][ix];v=d['bufferViews'][a['bufferView']];element={5123:2,5125:4,5126:4}[a['componentType']]*{'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']]
 assert not a.get('normalized') and not a.get('sparse') and v.get('byteStride',element)==element
 assert ix==r['sourceAccessor'] and a['componentType']==r['componentType'] and a['count']==r['count'] and a['type']==r['type'] and r['bytes']==element*a['count'] and r['sourceFileByteOffset']==28+len(rawjson)+v.get('byteOffset',0)+a.get('byteOffset',0)
def arr(ni,semantic):
 r=next(r for r in ranges['ranges'] if r['node']==ni and r['semantic']==semantic);raw=extract[r['extractByteOffset']:r['extractByteOffset']+r['bytes']];assert H(raw)==r['sha256'];a=np.frombuffer(raw,dtype={5123:'<u2',5125:'<u4',5126:'<f4'}[r['componentType']]);return a.astype('<u4').reshape(-1,3) if semantic=='INDICES' else a.reshape(-1,{'VEC3':3,'VEC4':4}[r['type']])
D={i:dict(p=arr(i,'POSITION'),n=arr(i,'NORMAL'),f=arr(i,'INDICES'),c=arr(i,'COLOR_0')) for i in [1004,1005]}
def topo(f,n):
 edges=Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));directions=Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)));adj=defaultdict(set)
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 remaining=set(adj);components=[]
 while remaining:
  todo=[remaining.pop()];comp=set(todo)
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in remaining:remaining.remove(nxt);todo.append(nxt);comp.add(nxt)
  ce={e:v for e,v in edges.items() if e[0] in comp};nf=sum(int(face[0]) in comp for face in f);components.append(dict(vertices=len(comp),edges=len(ce),faces=nf,boundaryEdges=sum(v==1 for v in ce.values()),eulerCharacteristic=len(comp)-len(ce)+nf))
 components.sort(key=lambda x:x['vertices'],reverse=True)
 return dict(components=components,uniquePositionsOrIndices=n,usedVertices=len(adj),edges=len(edges),faces=len(f),boundaryEdges=sum(v==1 for v in edges.values()),nonManifoldEdges=sum(v>2 for v in edges.values()),maximumEdgeIncidence=max(edges.values()),inconsistentWindingEdges=sum(v==2 and directions[a,b]!=directions[b,a] for (a,b),v in edges.items()),connectedComponents=len(components),eulerCharacteristic=len(adj)-len(edges)+len(f))
result={}
for i,x in D.items():
 p=x['p'];f=x['f'];u,inv=np.unique(p,axis=0,return_inverse=True);tr=p[f];result[i]=dict(vertices=len(p),triangles=len(f),bounds=[p.min(0).tolist(),p.max(0).tolist()],indexed=topo(f,len(p)),coordinate=topo(inv[f],len(u)),repeatedIndexTriangles=sum(len(set(face))<3 for face in f.tolist()),zeroAreaTriangles=int((np.linalg.norm(np.cross(tr[:,1]-tr[:,0],tr[:,2]-tr[:,0]),axis=1)==0).sum()),duplicatePositionTriangles=sum(v-1 for v in Counter(tuple(sorted(p[k].tobytes() for k in face)) for face in f).values()))
a,b=D[1004],D[1005];pa,pb=a['p'],b['p'];fa,fb=a['f'],b['f'];sharedp=len({p.tobytes() for p in pa}&{p.tobytes() for p in pb});sharedf=len({tuple(sorted(pa[k].tobytes() for k in f)) for f in fa}&{tuple(sorted(pb[k].tobytes() for k in f)) for f in fb});ta=pa[fa].astype('f8');tb=pb[fb].astype('f8');amin,amax=ta.min(1),ta.max(1);bmin,bmax=tb.min(1),tb.max(1);pairs=[]
for i in range(len(ta)):
 js=np.flatnonzero(np.all(amax[i]>=bmin,axis=1)&np.all(bmax>=amin[i],axis=1))
 pairs.extend((i,int(j)) for j in js)
def segment_triangle(p,q,t):
 direction=q-p;e1=t[1]-t[0];e2=t[2]-t[0];h=np.cross(direction,e2);det=np.dot(e1,h)
 if abs(det)<1e-14:return None
 inv=1/det;s=p-t[0];u=np.dot(s,h)*inv;v=np.dot(direction,np.cross(s,e1))*inv;distance=np.dot(e2,np.cross(s,e1))*inv
 if 1e-9<u and 1e-9<v and u+v<1-1e-9 and 1e-9<distance<1-1e-9:return (p+distance*direction).tolist()
 return None
hits=[];hitpairs=set();coplanar=[]
for i,j in pairs:
 na=np.cross(ta[i,1]-ta[i,0],ta[i,2]-ta[i,0]);nb=np.cross(tb[j,1]-tb[j,0],tb[j,2]-tb[j,0]);norms=np.linalg.norm(na)*np.linalg.norm(nb)
 if norms and np.linalg.norm(np.cross(na,nb))<=1e-10*norms and max(abs(np.dot(na,tb[j,k]-ta[i,0]))/np.linalg.norm(na) for k in range(3))<1e-10:coplanar.append([i,j])
 for tr,t in [(ta[i],tb[j]),(tb[j],ta[i])]:
  for k in range(3):
   pt=segment_triangle(tr[k],tr[(k+1)%3],t)
   if pt is not None:hits.append(pt);hitpairs.add((i,j))
result['pair']=dict(exactSharedPositions=sharedp,exactSharedPositionTriangles=sharedf,aabbIntersectionMinimum=np.maximum(pa.min(0),pb.min(0)).tolist(),aabbIntersectionMaximum=np.minimum(pa.max(0),pb.max(0)).tolist(),triangleAabbCandidatePairs=len(pairs),strictNoncoplanarSegmentTriangleIntersections=len(hits),intersectingTrianglePairs=len(hitpairs),coplanarTriangleAabbCandidates=len(coplanar),intersectionExamples=hits[:8],intersectingTrianglePairExamples=[list(x) for x in sorted(hitpairs)[:8]],allIntersectingTrianglePairs=[list(x) for x in sorted(hitpairs)],computationalOnly=True)

records=J(S/'records.json');evidence=J(S/'evidence.json');parents={c:i for i,n in enumerate(d['nodes']) for c in n.get('children',[])};hierarchy=[]
assert len(records)==2 and [r['sourceNode'] for r in records]==[1004,1005]
for r in records:
 ni=r['sourceNode'];n=d['nodes'][ni];x=D[ni];assert n['name']==r['sourceName'] and n['extras']==r['sourceExtras'] and n['mesh']==r['sourceMesh'];chain=[];p=ni
 while True:
  chain.append(p)
  if p not in parents:break
  p=parents[p]
 assert chain==r['sourceAncestorChain']==[ni,1003,0] and all(not any(k in d['nodes'][i] for k in ['matrix','translation','rotation','scale']) for i in chain)
 for semantic,key in [('p','positionSHA256'),('n','normalSHA256'),('f','indexSHA256'),('c','sourceColorSHA256')]:assert H(x[semantic].tobytes())==r[key]
 assert result[ni]['indexed']==r['sourceIndexTopology'] and result[ni]['coordinate']==r['coordinateWeldedTopology'] and all(np.isfinite(x[k]).all() for k in ['p','n','c'])
 assert all(result[ni][k]==0 for k in ['repeatedIndexTriangles','zeroAreaTriangles','duplicatePositionTriangles'])
 assert r['reviewStatus']=='draft' and r['expertReviewer'] is None and r['expertReviewedAt'] is None and not r['wholeBoneCompletenessEstablished']
assert records[0]['sourceConcept']=='UBERON:0000975' and not records[0]['ontologyConflict'] and records[0]['group']=='sternum'
assert records[1]['sourceConcept']=='UBERON:2001553' and records[1]['ontologyConflict'] and records[1]['identityUncertain'] and records[1]['group']=='qualified' and records[1]['separateHumanPartReference']=='UBERON:0002205'
for ni in [0,1003,1004,1005]:
 n=d['nodes'][ni];hierarchy.append(dict(node=ni,name=n.get('name'),mesh=n.get('mesh'),parent=parents.get(ni),children=n.get('children',[]),extras=n.get('extras',{}),transforms={k:n[k] for k in ['matrix','translation','rotation','scale'] if k in n}))
assert result['pair']['exactSharedPositions']==result['pair']['exactSharedPositionTriangles']==0 and result['pair']['triangleAabbCandidatePairs']==705 and result['pair']['strictNoncoplanarSegmentTriangleIntersections']==264 and result['pair']['intersectingTrianglePairs']==132 and result['pair']['coplanarTriangleAabbCandidates']==0
matches=[dict(node=i,name=n.get('name'),mesh=n.get('mesh'),extras=n.get('extras',{})) for i,n in enumerate(d['nodes']) if any(s in json.dumps(n).lower() for s in ['stern','manubri','xiphoid'])];assert [x['node'] for x in matches]==[1004,1005]
# Complete raw ontology replies and relationship evidence are independently retained.
terms={}
for name in ['UBERON-0000975','UBERON-2001553','UBERON-0002205']:
 t=J(locate('archive/ontology/'+name+'.json'))['_embedded']['terms'];assert len(t)==1 and t[0]['is_obsolete'] is False;terms[name]=t[0]
assert terms['UBERON-0000975']['label']=='sternum' and terms['UBERON-2001553']['label']=='manubrium' and 'ZFA:0001601' in terms['UBERON-2001553']['annotation']['database_cross_reference'] and 'FMA:7486' in terms['UBERON-0002205']['annotation']['database_cross_reference']
pt=J(locate('archive/ontology/UBERON-2001553-parents.json'))['_embedded']['terms'];assert any(t['obo_id']=='UBERON:2000461' and t['label']=='Weberian ossicle' for t in pt)
po=J(locate('archive/ontology/UBERON-2001553-part_of.json'))['_embedded']['terms'];assert any(t['obo_id']=='UBERON:2000525' and t['label']=='intercalarium' for t in po)
md=J(S/'source-metadata.json');assert md['sourceAssemblyVersion']=='v1.10' and md['sourceAssemblyCreationDate']=='2026-06-15' and md['graphCreationDate']=='2026-06-09' and md['licenseURL']=='https://creativecommons.org/licenses/by/4.0/' and all(md[k] is None for k in ['dedicatedModelVersion','dedicatedModelCreationDate','dedicatedModelDOI','dedicatedModelReviewer'])
for key in ['metadata','crosswalk']:assert H((R/prior[key]).read_bytes())==prior[key+'SHA256']
asset=evidence['assets'][0];ap=S/'female-sternum.glb';ap=ap if ap.exists() else R/'dist'/asset['file'];raw=ap.read_bytes();assert len(raw)==asset['bytes'] and H(raw)==asset['sha256'];jn=struct.unpack_from('<I',raw,12)[0];gd=json.loads(raw[20:20+jn]);gb=raw[28+jn:]
def unpack(i):
 a=gd['accessors'][i];v=gd['bufferViews'][a['bufferView']];start=v.get('byteOffset',0)+a.get('byteOffset',0);w={'SCALAR':1,'VEC3':3}[a['type']];return gb[start:start+a['count']*w*4]
assert len(gd['nodes'])==len(gd['meshes'])==2
for rn in gd['nodes']:
 ni=rn['extras']['source_node'];r=next(r for r in records if r['sourceNode']==ni);pr=gd['meshes'][rn['mesh']]['primitives'][0];assert set(pr['attributes'])=={'POSITION','NORMAL'} and not any(k in rn for k in ['matrix','translation','rotation','scale'])
 assert unpack(pr['attributes']['POSITION'])==D[ni]['p'].tobytes() and unpack(pr['attributes']['NORMAL'])==D[ni]['n'].tobytes() and unpack(pr['indices'])==D[ni]['f'].tobytes()
 assert rn['name']==rn['extras']['structure_id']==r['id'] and rn['extras']['reference']=='female' and rn['extras']['tissue_group']==r['group'] and rn['extras']['source_file']==r['sourceFile']
baseline=J(S/'baseline-0.37-assets.json');assert len(baseline['assets'])==50
for a in baseline['assets']:assert H((R/'dist'/a['file']).read_bytes())==a['sha256']
assert evidence['wholeBodyFemaleCoverage']['before']==evidence['wholeBodyFemaleCoverage']['after']==11 and evidence['wholeBodyFemaleCoverage']['sternumGapRetained'] and evidence['medicalApproval'] is False
report=dict(date='2026-10-26',sourceFile=prior['originalFile'],sourceSHA256=prior['originalSHA256'],originalBytesVerified=size,compressedBytesVerified=compressedBytes,sourceNodes=len(d['nodes']),sourceMeshes=len(d['meshes']),totals=dict(objects=2,positions=6785,normals=6785,orderedTriangles=13562),sourceMatches=matches,hierarchy=hierarchy,topology={str(i):result[i] for i in [1004,1005]},overlap=result['pair'],sourceColorDisplayOmissions=[1004,1005],sourceIndexEncoding='Original UInt16 values widened to UInt32 in unchanged order',wholeBoneCompletenessEstablished=False,oldOverviewRegistrationEstablished=False,wholeBodyFemaleCoverageUnchanged='11/50',ontologyConflict=dict(sourceNode=1005,originalCurie='UBERON:2001553',originalLabel='manubrium',fishLinkedCrossReference='ZFA:0001601',parent='UBERON:2000461 Weberian ossicle',partOf='UBERON:2000525 intercalarium',separateHumanSternalReference='UBERON:0002205 / FMA:7486',sourceRemapped=False),priorAssetsPreserved=50,medicalApproval=False,browserTested=False)
W('geometry-findings.json',result);W('audit.json',report)
print(json.dumps(dict(status='passed',originalBytesVerified=size,totals=report['totals'],pairIntersectionCount=132,sourceOntologyConflict=True,priorAssetsPreserved=50,coverageUnchanged='11/50')))
