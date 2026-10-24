"""Independent byte decoder/source identity and topology checks; no importer reuse."""
from pathlib import Path
from collections import Counter
import json,hashlib,struct
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=D/'sources/hra-ovary';R=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
e=R(D/'data/ovary-evidence.json');records=R(D/'data/ovary.json');pins={'VH_F_Ovary_L.glb':'ed91414a667dec5e4e14aeaa2f8641731f06725dbc914bc0da3dd8b5d77f5062','VH_F_Ovary_R.glb':'99cc2b91602feacaee08ec1771b993fc0f8b0e32a08bdd7fd6b990a6736aa53b'}
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a;bn,bkind=struct.unpack_from('<II',raw,20+n);assert bkind==0x004e4942 and bn==len(raw)-28-n
 return json.loads(raw[20:20+n]),raw[28+n:]
def unpack(d,b,index):
 a=d['accessors'][index];v=d['bufferViews'][a['bufferView']];fmt={5121:'B',5123:'H',5125:'I',5126:'f'}[a['componentType']];width={'SCALAR':1,'VEC3':3,'VEC4':4}[a['type']];assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
 size=struct.calcsize('<'+fmt*width);stride=v.get('byteStride',size);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*width,*struct.unpack_from('<'+fmt*width,b,offset+j*stride)) for j in range(a['count']))
def packet(d,b,ni):
 n=d['nodes'][ni];pr=d['meshes'][n['mesh']]['primitives'];assert len(pr)==1;pr=pr[0]
 return pr,unpack(d,b,pr['attributes']['POSITION']),unpack(d,b,pr['attributes']['NORMAL']),unpack(d,b,pr['indices'])
originals={};runtimes={};assets={};hierarchy=R(S/'source-hierarchy.json');cat=R(S/'source-primitives.json');assert len(records)==len(cat)==2
for i in e['inputs']:
 raw=(ROOT/i['retainedRepositoryPath']).read_bytes();assert H(raw)==pins[i['file']]==i['sha256'] and len(raw)==i['bytes'];md=(S/i['metadata']).read_bytes();assert H(md)==i['metadataSHA256'] and b'v1.1' in md and b'CC BY 4.0' in md and b'v1.2/models/' in md
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);assert [{'reference':i['reference'],'sourceFile':i['file'],'node':j,'name':x.get('name'),'parent':next((k for k,n in enumerate(d['nodes']) if j in n.get('children',[])),None),'children':x.get('children',[]),'mesh':x.get('mesh'),'extras':x.get('extras',{}),'transforms':{}} for j,x in enumerate(d['nodes'])]==[x for x in hierarchy if x['sourceFile']==i['file']];originals[i['file']]=(d,b)
for a in e['assets']:
 raw=(D/a['file']).read_bytes();assert len(raw)==a['bytes'] and H(raw)==a['sha256'];assets[a['file']]=a['sha256'];d,b=glb(raw);runtimes['female']=(d,b)
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
vertices=triangles=0;boundaries={};nonmanifold={};keys=set();positionCounters={}
for r in records:
 d,b=originals[r['sourceFile']];node=d['nodes'][r['sourceNode']];assert node['name']==r['sourceName'] and node['mesh']==r['sourceMesh'] and node['extras']==r['sourceExtras'];assert node['extras']['ontologyid']==r['sourceConcept'] and node['extras']['label']==r['sourceLabel'];assert node['extras']['representation_of']==('-' if r['identityUncertain'] else 'http://purl.obolibrary.org/obo/'+r['sourceConcept'].replace(':','_'))
 assert node['extras']['source_spatial_entity']=='#VHFemaleOrgans'
 parents={c:j for j,n in enumerate(d['nodes']) for c in n.get('children',[])};assert parents.get(r['sourceNode'])==r['sourceParent'];sp,p,n,idx=packet(d,b,r['sourceNode']);rd,rb=runtimes[r['reference']];ni=next(j for j,x in enumerate(rd['nodes']) if x['name']==r['id']);rn=rd['nodes'][ni];rp,pa,na,ia=packet(rd,rb,ni);assert set(rp['attributes'])=={'POSITION','NORMAL'} and sp['attributes']==r['sourceAttributes']
 for x,y,key in [(p,pa,'positionSHA256'),(n,na,'normalSHA256'),(idx,ia,'indexSHA256')]:assert x==y and H(y)==r[key],r['id']
 assert rn['extras']['source_name']==r['sourceName'] and rn['extras']['source_file']==r['sourceFile'] and rn['extras']['source_node']==r['sourceNode'] and rn['extras']['tissue_group']==r['group']
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key);assert len(p)==len(n)==r['vertices']*12 and len(idx)==r['triangles']*12;vertices+=r['vertices'];triangles+=r['triangles']
 edges=Counter();f=[x[0] for x in struct.iter_unpack('<I',idx)];positions=Counter()
 for j in range(0,len(f),3):
  x,y,z=f[j:j+3];positions[b''.join(sorted(p[k*12:k*12+12] for k in [x,y,z]))]+=1;assert len({x,y,z})==3 and max(x,y,z)<r['vertices']
  for u,v in [(x,y),(y,z),(z,x)]:edges[tuple(sorted([u,v]))]+=1
 positionCounters[r['id']]=positions
 boundaries[r['id']]=sum(x==1 for x in edges.values());nonmanifold[r['id']]=sum(x>2 for x in edges.values());assert boundaries[r['id']]==r['sourceIndexBoundaryEdges'] and nonmanifold[r['id']]==r['sourceIndexNonManifoldEdges']==0
positionDuplicates={key:sum(n-1 for n in c.values()) for key,c in positionCounters.items() if any(n>1 for n in c.values())}
positionOverlaps=[]
for j,(key,c) in enumerate(positionCounters.items()):
 for other,d in list(positionCounters.items())[j+1:]:
  overlap=sum((c&d).values())
  if overlap:positionOverlaps.append({'a':key,'b':other,'sharedPositionTrianglesEitherWinding':overlap})
assert positionDuplicates=={} and positionOverlaps==[]
assert (vertices,triangles)==(421,834) and sum(boundaries.values())==0 and sum(nonmanifold.values())==0
assert len(originals)==2 and sum(len([n for n in d['nodes'] if 'mesh' in n]) for d,b in originals.values())==2
assert all(r['coordinateWeldedBoundaryEdges']==r['coordinateWeldedNonManifoldEdges']==0 and not r['identityUncertain'] for r in records)
assert {r['sourceSide']:r['sourceConcept'] for r in records}=={'left':'FMA:7214','right':'FMA:7213'}
for i in e['inputs']:
 md=(S/i['metadata']).read_text();assert 'Visible Human Female' in md and not i['provenanceConflict']
terms=R(S/'ontology-check.json')+R(S/'current-ontology-check.json');assert len(terms)==4
for t in terms:
 assert len(t['terms'])==1 and t['terms'][0]['isObsolete'] is False;raw=(S/'ontology'/(t['curie'].replace(':','-')+'.json')).read_bytes();assert H(raw)==t['sha256']
 doc=json.loads(raw);actual=doc['_embedded']['terms'];assert len(actual)==1 and actual[0]['label']==t['terms'][0]['label'] and actual[0]['iri']==t['terms'][0]['iri'] and actual[0]['is_obsolete'] is False
for r in records:assert r['ontologyLabel']==next(t['terms'][0]['label'] for t in terms if t['curie']==r['sourceConcept'])
manifest=R(S/'delivery-manifest.json')
for x in manifest['deployEvidence']:
 raw=(S/x['file']).read_bytes();assert len(raw)==x['bytes'] and H(raw)==x['sha256']
for x in manifest['archiveOnly']:
 raw=(ROOT/'docs/source-archive/hra-ovary'/x['file']).read_bytes();assert len(raw)==x['bytes'] and H(raw)==x['sha256']
for side in ['left','right']:
 raw=(ROOT/'docs/source-archive/hra-ovary/current'/('official-'+side+'.glb')).read_bytes();cd,cb=glb(raw);r=next(r for r in records if r['sourceSide']==side);od,ob=originals[r['sourceFile']]
 assert packet(cd,cb,0)[1:]==packet(od,ob,0)[1:]
 assert cd['nodes'][0]['extras']['representation_of']=='http://purl.org/sig/ont/fma/fma'+r['sourceConcept'].split(':')[1]
 cross=(S/'current'/('official-'+side+'-crosswalk.csv')).read_text();assert ('UBERON:0002119' if side=='left' else 'UBERON:0002118') in cross
 graph=(S/'current'/('official-'+side+'-graph.json')).read_text();assert ('UBERON:0002119' if side=='left' else 'UBERON:0002118') in graph
baseline=(D/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];old=R(D/e['preservation']['baseline']);assert len(old['assets'])==42
for a in old['assets']:assert H((D/a['file']).read_bytes())==a['sha256']
result={'status':'passed','release':'0.31.0','sourceSelections':2,'identifiedSourceConcepts':2,'verticesCompared':vertices,'normalsCompared':vertices,'orderedTrianglesCompared':triangles,'positionOnlyDuplicatesEitherWinding':positionDuplicates,'positionOnlyOverlapsEitherWinding':positionOverlaps,'sourceIndexBoundaryEdges':boundaries,'sourceIndexNonManifoldEdges':nonmanifold,'currentGeometryComparisons':2,'ontologyTermsVerified':4,'assets':assets,'prior3DAssetsPreserved':42,'medicalApproval':False,'browserTested':False,'limitations':['Independent source-byte/identity/topology checks only. No scientific or actual browser 3D/device acceptance. Whole-organ surfaces do not supply histology or follicles.']};(D/'data/ovary-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
