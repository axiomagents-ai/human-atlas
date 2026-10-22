"""Reproduce bounded thyroid absence audit. Optional argument: original pinned BP3D IS-A99 zip."""
from pathlib import Path
import hashlib,json,re,sys,zipfile
P=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();e=json.loads((P/'availability.json').read_text())
for i in e['inputs']:
 b=(P/i['file']).read_bytes();assert H(b)==i['sha256'] and len(b)==i['bytes'],i['file']
tree=json.loads((P/'hra-tree.json').read_text());assert tree['sha']==e['upstreamCommit']==e['currentHead'];assert not tree.get('truncated');paths=[i['path'] for i in tree['tree']];assert len(paths)==e['hraTree']['paths'];assert not any(re.search('thyroid|parathyroid',s,re.I) for s in paths)
related={}
for name in e['bodyParts3D']['metadataTables']:
 lines=(P/name).read_text().splitlines();related[name]=[s for s in lines if re.search('thyroid|parathyroid',s,re.I)]
 assert not any(re.search(r'thyroid gland|parathyroid gland|thyroid isthmus|lobe of thyroid|FMA:?9603(?:\D|$)|UBERON:?0002046',s,re.I) for s in lines)
terms=json.loads((P/'ontology-check.json').read_text());assert len(terms)==2 and all(len(t['terms'])==1 and t['terms'][0]['label'].lower()=='thyroid gland' and not t['terms'][0]['isObsolete'] for t in terms)
for t in terms:
 raw=(P/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256']
matches=json.loads((P/'bp3d-header-matches.json').read_text());assert len(matches)==e['bodyParts3D']['relatedHeaderMatches'];assert not any(re.search(r'thyroid gland|parathyroid gland|thyroid isthmus|lobe of thyroid',x['header'],re.I) for x in matches)
archive_checked=False
if len(sys.argv)>1:
 raw=Path(sys.argv[1]).read_bytes();assert H(raw)==e['bodyParts3D']['archiveSHA256'];z=zipfile.ZipFile(Path(sys.argv[1]));objects=[n for n in z.namelist() if n.endswith('.obj')];assert len(objects)==e['bodyParts3D']['objHeadersInspected'];found=[]
 for n in objects:
  b=z.read(n);header=b.split(b'\nv ',1)[0]
  if re.search(rb'thyroid|parathyroid',header,re.I):found.append({'file':n,'sha256':H(b),'bytes':len(b),'header':header.decode(errors='replace')})
 assert found==matches;archive_checked=True
print(json.dumps({'status':'passed','scope':'Pinned HRA GitHub tree and BP3D4.0 IS-A99/tables only','hraPaths':len(paths),'objHeadersInspected':e['bodyParts3D']['objHeadersInspected'],'relatedOBJHeaders':len(matches),'thyroidGlandMeshes':0,'female':0,'male':0,'archiveRescanned':archive_checked,'medicalApproval':False},indent=2))
