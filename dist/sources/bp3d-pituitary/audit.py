from pathlib import Path
import json,csv,hashlib,zipfile,collections
import numpy as np
S=Path(__file__).parent;S.mkdir(exist_ok=True);H=lambda b:hashlib.sha256(b).hexdigest()
archive_pin='40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e'
meta=S/'isa_element_parts.txt';assert H(meta.read_bytes())=='ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761';rows=list(csv.DictReader(meta.open(),delimiter='\t'));out=[];inputs=[];geos={}
for fid,cid in [('FJ1796','FMA13889')]:
  name=next(i['archiveMember'] for i in json.loads((S/'inputs.json').read_text()) if i['file']==fid+'.obj');raw=(S/(fid+'.obj')).read_bytes();v=[];n=[];f=[];head={}
  assert H(raw)==next(i['sha256'] for i in json.loads((S/'inputs.json').read_text()) if i['file']==fid+'.obj')
  for l in raw.decode().splitlines():
   x=l.split()
   if l.startswith('# ') and ' : ' in l:k,value=l[2:].split(' : ',1);head[k]=value
   if not x:continue
   if x[0]=='v':v.append(list(map(float,x[1:])))
   if x[0]=='vn':n.append(list(map(float,x[1:])))
   if x[0]=='f':
    assert len(x)==4 and all(a.split('/')[0]==a.split('/')[-1] for a in x[1:]);f.append([int(a.split('/')[0])-1 for a in x[1:]])
  v=np.array(v,dtype='<f8');n=np.array(n,dtype='<f8');f=np.array(f,dtype='<u4');assert v.shape==n.shape and np.isfinite(v).all() and np.isfinite(n).all() and f.max()<len(v)
  edges=collections.Counter(tuple(sorted(e)) for a,b,c in f for e in [(int(a),int(b)),(int(b),int(c)),(int(c),int(a))]);p=(v[:,[0,2,1]]*[.001,.001,-.001]).astype('<f4');nr=(n[:,[0,2,1]]*[1,1,-1]).astype('<f4');tris=p[f];zero=np.linalg.norm(np.cross(tris[:,1]-tris[:,0],tris[:,2]-tris[:,0]),axis=1)==0
  oriented=collections.Counter()
  for face in f:
   corners=[p[i].tobytes()+nr[i].tobytes() for i in face];oriented[min(b''.join(corners[k:]+corners[:k]) for k in range(3))]+=1
  geos[fid]=(p,f,oriented)
  mapping=[r for r in rows if r['element file id']==fid]
  entry={'file':fid+'.obj','element':fid,'concept':cid,'sourceHeader':head,'bytes':len(raw),'sha256':H(raw),'positions':len(v),'normals':len(n),'triangles':len(f),'sourcePositionFloat64SHA256':H(v.tobytes()),'sourceNormalFloat64SHA256':H(n.tobytes()),'convertedPositionSHA256':H(p.tobytes()),'convertedNormalSHA256':H(nr.tobytes()),'u32IndexSHA256':H(f.tobytes()),'sourceBoundsMM':[v.min(0).tolist(),v.max(0).tolist()],'convertedBoundsM':[p.min(0).tolist(),p.max(0).tolist()],'sourceIndexBoundaryEdges':sum(c==1 for c in edges.values()),'sourceIndexNonManifoldEdges':sum(c>2 for c in edges.values()),'maximumEdgeIncidence':max(edges.values()),'repeatedIndexTriangles':int(sum(len(set(face))<3 for face in f.tolist())),'zeroAreaConvertedTriangles':int(zero.sum()),'duplicateOrientedPositionNormalTriangles':int(sum(c-1 for c in oriented.values())),'allConceptMappings':mapping}
  out.append(entry);inputs.append({'file':fid+'.obj','archiveMember':name,'sha256':H(raw),'bytes':len(raw),'concept':cid,'name':next(r['name'] for r in mapping if r['concept id']==cid)})
overlaps=[];names=list(geos)
for i,x in enumerate(names):
 for y in names[i+1:]:
  count=sum((geos[x][2]&geos[y][2]).values())
  if count:overlaps.append({'a':x,'b':y,'exactOrientedPositionNormalTriangles':count})
report={'dataset':'BodyParts3D 4.0 male IS-A99','archiveSHA256':archive_pin,'metadataSHA256':H(meta.read_bytes()),'entries':out,'exactTriangleOverlaps':overlaps,'totals':{'objects':len(out),'positions':sum(x['positions'] for x in out),'normals':sum(x['normals'] for x in out),'triangles':sum(x['triangles'] for x in out)},'coverage':{'male':1,'female':0},'caveats':['Only one gross pituitary gland surface is retained; no source-resolved anterior/posterior tissue segmentation.','FMA13889 maps to one unique element FJ1796 in both IS-A and PART-OF definitions; retained once.','Exact triangle overlap test does not establish lumen patency, functional volume or absence of spatial intersection.','Source header volumes retained raw, not app measurements.','No segmented anterior/posterior tissue, stalk, hypothalamic nuclei/axons, portal vessels, cell or hormone geometry; male constructed reference only, no female substitution.']}
(S/'audit.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'totals':report['totals'],'entries':[{k:x[k] for k in ['element','concept','positions','triangles','sourceIndexBoundaryEdges','sourceIndexNonManifoldEdges','zeroAreaConvertedTriangles','duplicateOrientedPositionNormalTriangles']} for x in out],'overlaps':overlaps},indent=2))
