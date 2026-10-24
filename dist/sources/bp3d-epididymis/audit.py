#!/usr/bin/env python3
"""Offline BodyParts3D epididymis audit. Python3 + NumPy. No network or source repair.
Raw fallback: repo docs/source-archive/bp3d-epididymis; evidence in dist/sources/bp3d-epididymis.
"""
from pathlib import Path
import json,csv,hashlib,collections
import numpy as np
S=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
def locate(file):
 for p in [S/file,S.parents[2]/'docs/source-archive/bp3d-epididymis'/file]:
  if p.exists():return p
 raise FileNotFoundError(file)
def R(file):return json.loads(locate(file).read_text())
def W(file,x):(S/file).write_text(json.dumps(x,indent=2)+'\n')
def topo(f,count):
 edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)));directions=collections.Counter((int(a),int(b)) for face in f for a,b in zip(face,np.roll(face,-1)));adj=collections.defaultdict(set)
 for a,b in edges:adj[a].add(b);adj[b].add(a)
 unseen=set(adj);cc=0
 while unseen:
  cc+=1;todo=[unseen.pop()]
  while todo:
   for nxt in adj[todo.pop()]:
    if nxt in unseen:unseen.remove(nxt);todo.append(nxt)
 return {'vertices':count,'usedVertices':len(adj),'edges':len(edges),'faces':len(f),'boundaryEdges':sum(x==1 for x in edges.values()),'nonManifoldEdges':sum(x>2 for x in edges.values()),'maximumEdgeIncidence':max(edges.values(),default=0),'inconsistentWindingEdges':sum(1 for (a,b),count in edges.items() if count==2 and directions[(a,b)]!=directions[(b,a)]),'connectedComponents':cc,'eulerCharacteristic':len(adj)-len(edges)+len(f)}
def counters(p,n,f):
 pc=collections.Counter();pn=collections.Counter();upn=collections.Counter()
 for face in f:
  points=[tuple(float(x) for x in p[k]) for k in face];pc[tuple(sorted(points))]+=1
  pair=[points[j]+tuple(float(x) for x in n[k]) for j,k in enumerate(face)];pn[min(tuple(pair[j:]+pair[:j]) for j in range(3))]+=1;upn[tuple(sorted(pair))]+=1
 return pc,pn,upn
INPUT_PINS={'FJ3136.obj':'b593e1536bdf93f9c9115207e979d94df238d088e08509b2e2751d8d4ebcd52a','FJ3141.obj':'23469ccd7ac340ef3f4184fb850c7658420e9f7f294d91331f10cb3187824bf5'}
TABLE_PINS={'isa_parts_list_e.txt':'ab7796deedd49205e77f3609a1cb8c53e2bbee14ecb5c9a6ca05227469780513','isa_element_parts.txt':'a3de74423f943b0d724ae8f59b3a817f87c423a544f8db98113b1980817cbeaf','partof_parts_list_e.txt':'9224080557053e6f1322f1e13ab27f0ecde0db19bb3b505f0631afad230eeebd','partof_element_parts.txt':'3f5f6df1028eb122b30de77c711597b6bb8e5541658e5985859fd228adbf88ea'}
for file,pin in TABLE_PINS.items():assert H(locate(file).read_bytes())==pin
inputs=R('inputs.json');tables={file:list(csv.DictReader(locate(file).open(),delimiter='\t')) for file in ['isa_parts_list_e.txt','isa_element_parts.txt','partof_parts_list_e.txt','partof_element_parts.txt']};entries=[];geos={};hierarchy=[]
for i in inputs:
 raw=locate(i['file']).read_bytes();assert len(raw)==i['bytes'] and H(raw)==i['sha256']==INPUT_PINS[i['file']];vertices=[];normals=[];faces=[];header={};obj=[];groups=[];other=collections.Counter()
 for line in raw.decode().splitlines():
  words=line.split()
  if line.startswith('# ') and ':' in line and not line.startswith('# http') and not line.startswith('# The license'):
   k,value=line[2:].split(':',1);header[k.strip()]=value.strip()
  if not words:continue
  if words[0]=='v':assert len(words)==4;vertices.append([float(x) for x in words[1:]])
  elif words[0]=='vn':assert len(words)==4;normals.append([float(x) for x in words[1:]])
  elif words[0]=='f':assert len(words)==4 and all(x.split('/')[0]==x.split('/')[-1] for x in words[1:]);faces.append([int(x.split('/')[0])-1 for x in words[1:]])
  elif words[0]=='o':obj.append(' '.join(words[1:]))
  elif words[0]=='g':groups.append(' '.join(words[1:]))
  elif not words[0].startswith('#'):other[words[0]]+=1
 v=np.array(vertices,dtype='<f8');n=np.array(normals,dtype='<f8');f=np.array(faces,dtype='<u4');assert v.shape==n.shape and np.isfinite(v).all() and np.isfinite(n).all() and int(f.max())<len(v)
 p=(v[:,[0,2,1]]*[.001,.001,-.001]).astype('<f4');nr=(n[:,[0,2,1]]*[1,1,-1]).astype('<f4');assert np.isfinite(p).all() and np.isfinite(nr).all()
 si=topo(f,len(v));unique,idx=np.unique(v,axis=0,return_inverse=True);sw=topo(idx[f],len(unique));unique,idx=np.unique(p,axis=0,return_inverse=True);cw=topo(idx[f],len(unique));pos,pn,upn=counters(p,nr,f);sp,sn,supn=counters(v,n,f);tri=p[f];sourceTri=v[f]
 mapping=[r for r in tables['isa_element_parts.txt'] if r['element file id']==i['element']];assert any(r['concept id']==i['concept'] and r['name'].lower()==i['name'].lower() for r in mapping);assert header['File ID']==i['element'] and header['Concept ID']==i['concept'] and header['English name'].lower()==i['name'].lower()
 entry={'id':i['id'],'reference':'male','group':i['side'],'side':i['side'],'sourceSide':i['side'],'role':i['concept'],'sourceId':'bp3d-epididymis','sourceFile':i['file'],'sourceMesh':i['element'],'sourceNode':None,'sourceParent':None,'sourceName':header['English name'],'sourceLabel':header['English name'],'sourceConcept':i['concept'],'sourceHeader':header,'sourceHeaderComments':[line for line in raw.decode().splitlines() if line.startswith('#')],'sourceExtras':header,'sourceAttributes':{'positions':'v','normals':'vn','faces':'f'},'sourceSHA256':i['sha256'],'identityUncertain':False,'provenanceConflict':False,'bytes':len(raw),'vertices':len(v),'positions':len(v),'normals':len(n),'triangles':len(f),'sourcePositionFloat64SHA256':H(v.tobytes()),'sourceNormalFloat64SHA256':H(n.tobytes()),'positionSHA256':H(p.tobytes()),'normalSHA256':H(nr.tobytes()),'indexSHA256':H(f.tobytes()),'convertedPositionSHA256':H(p.tobytes()),'convertedNormalSHA256':H(nr.tobytes()),'u32IndexSHA256':H(f.tobytes()),'sourceBoundsMM':[v.min(0).tolist(),v.max(0).tolist()],'bounds':[p.min(0).tolist(),p.max(0).tolist()],'convertedBoundsM':[p.min(0).tolist(),p.max(0).tolist()],'sourceIndexTopology':si,'sourceCoordinateWeldedTopology':sw,'coordinateWeldedTopology':cw,'sourceIndexBoundaryEdges':si['boundaryEdges'],'sourceIndexNonManifoldEdges':si['nonManifoldEdges'],'coordinateWeldedBoundaryEdges':cw['boundaryEdges'],'coordinateWeldedNonManifoldEdges':cw['nonManifoldEdges'],'repeatedIndexTriangles':sum(len(set(face))<3 for face in f.tolist()),'zeroAreaSourceTriangles':int((np.linalg.norm(np.cross(sourceTri[:,1]-sourceTri[:,0],sourceTri[:,2]-sourceTri[:,0]),axis=1)==0).sum()),'zeroAreaConvertedTriangles':int((np.linalg.norm(np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]),axis=1)==0).sum()),'duplicatePositionOnlyTriangles':sum(x-1 for x in pos.values()),'duplicateOrientedPositionNormalTriangles':sum(x-1 for x in pn.values()),'duplicateUnorientedPositionNormalTriangles':sum(x-1 for x in upn.values()),'sourceDuplicatePositionOnlyTriangles':sum(x-1 for x in sp.values()),'normalLengthRange':[float(np.linalg.norm(nr,axis=1).min()),float(np.linalg.norm(nr,axis=1).max())],'allConceptMappings':mapping,'sourceFrame':'BodyParts3D adult male whole-body coordinates; (x,z,-y)/1000 to metres, Float32; no app registration'}
 if locate('ontology-check.json').exists():entry['ontologyLabel']=next(t['terms'][0]['label'] for t in R('ontology-check.json') if t['curie']==i['concept'].replace('FMA','FMA:'))
 entries.append(entry);geos[i['id']]=(pos,pn,upn,sp);hierarchy.append({'file':i['file'],'objectNames':obj,'groupNames':groups,'otherStatements':dict(other),'sourceHeader':header,'sourceTransform':'No node transform; documented unit/axis conversion only.'})
pairs=[]
for j,(a,ca) in enumerate(geos.items()):
 for b,cb in list(geos.items())[j+1:]:pairs.append({'a':a,'b':b,'exactPositionOnlyTriangles':sum((ca[0]&cb[0]).values()),'exactOrientedPositionNormalTriangles':sum((ca[1]&cb[1]).values()),'exactUnorientedPositionNormalTriangles':sum((ca[2]&cb[2]).values()),'exactSourceFloat64PositionOnlyTriangles':sum((ca[3]&cb[3]).values())})
aggregate={r['element file id'] for r in tables['isa_element_parts.txt'] if r['concept id']=='FMA18255'};assert aggregate=={i['element'] for i in inputs}
report={'date':'2026-10-24','dataset':'BodyParts3D4.0 constructed adult male reference; supplied IS-A99 reduced meshes','archiveSHA256':'40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e','entries':entries,'totals':{'objects':len(entries),'positions':sum(x['vertices'] for x in entries),'normals':sum(x['normals'] for x in entries),'triangles':sum(x['triangles'] for x in entries)},'coverage':{'male':len(entries),'otherReference':0},'exactTrianglePairChecks':pairs,'exactTriangleOverlaps':[x for x in pairs if any(x[k] for k in ['exactPositionOnlyTriangles','exactOrientedPositionNormalTriangles','exactUnorientedPositionNormalTriangles'])],'aggregateExcluded':{'concept':'FMA18255','representation':'BP8142','elements':sorted(aggregate),'reason':'Generic epididymis concept aggregates the exact left/right elements; not an additional independent organ.'},'transformations':['All source Float64 OBJ positions/normals retained before documented conversion. Runtime positions=(x,z,-y)*0.001 then Float32; normals=(nx,nz,-ny) then Float32, no renormalization; unchanged ordered UInt32 indices.','No source repair, welding, smoothing, further decimation, mirroring, spatial registration or inferred internal tissue. Source reduction is inherited.'],'caveats':['Two supplied reduced whole-organ surfaces only. No head/body/tail, coiled internal duct, vascular tree, duct connections or cell geometry segmented.','Adult male constructed reference, not raw scan or independent population/donor-sex comparison. No source age/puberty stage, sperm maturation, measured transport, fertility or endocrine measurement assigned.','Computational topology and exact overlap checks do not establish anatomical accuracy, functional closure or organ transport.','Raw header volumes/bounds are retained as source metadata, not app measurements.','Source-index meshes retain normal-seam coordinate duplicates: left114/right112 boundary edges and11/21 components. Exact-coordinate welding for analysis gives zero boundaries/nonmanifold edges, one component each; leftEuler2 and rightEuler0. Originals are not welded or repaired. The right coarse one-handle topology is not an identified internal duct or proof of luminal patency.']}
for file,x in [('selected.json',entries),('source-primitives.json',entries),('source-hierarchy.json',hierarchy),('audit.json',report)]:W(file,x)
# Validate raw identity receipt hashes and exact nonobsolete terms without network.
for pin in R('source-pins.json')['files']:
 raw=locate(pin['file']).read_bytes();assert len(raw)==pin['bytes'] and H(raw)==pin['sha256']
for t in R('ontology-check.json'):
 raw=locate('ontology/'+t['curie'].replace(':','-')+'.json').read_bytes();assert H(raw)==t['sha256'];terms=json.loads(raw)['_embedded']['terms'];assert len(terms)==1 and terms[0]['label']==t['terms'][0]['label'] and terms[0]['is_obsolete'] is False
print(json.dumps({'totals':report['totals'],'entries':[{k:x[k] for k in ['id','sourceConcept','vertices','triangles','sourceIndexTopology','coordinateWeldedTopology','zeroAreaConvertedTriangles','duplicatePositionOnlyTriangles']} for x in entries],'pairs':pairs},indent=2))
