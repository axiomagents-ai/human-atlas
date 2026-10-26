"""Independent retained-source identity/hierarchy check; imports no geometry."""
from pathlib import Path
from collections import Counter
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist';A=R/'docs/source-archive/female-skeleton-inventory';L=R/'docs/source-archive/female-lumbar-identity';J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest()
m=J(A/'delivery-manifest.json');assert H((A/'delivery-manifest.json').read_bytes())=='1f6bda6ba58dbc2091d10eb44e4133ee3c02815029466b77ae48432781b38b7a'
for x in m['files']:
 b=(A/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'],x['file']
lm=J(L/'sealed-manifest.json');assert H((L/'sealed-manifest.json').read_bytes())=='d51f0bef4c3eaf29217118a6d22c509f1120b22df1361a529298c5f0539abb40'
for x in lm['members']:
 b=(L/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'],x['file']
raw=(R/'docs/source-archive/hra-vagina/archive/source-glb-json.bin').read_bytes();assert H(raw)=='452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08';doc=json.loads(raw);nodes=doc['nodes'];assert len(nodes)==1160 and len(doc['meshes'])==956
inv=J(D/'sources/female-skeleton-inventory/inventory.json');assert (D/'sources/female-skeleton-inventory/inventory.json').read_bytes()==(A/'inventory.json').read_bytes()
rows=inv['rows'];old=J(D/'data/structures.json');assert len(rows)==len(old)==50 and [x['id'] for x in rows]==[x['id'] for x in old]
parents={c:i for i,n in enumerate(nodes) for c in n.get('children',[])}
def descendants(root):
 found=set();todo=[root]
 while todo:
  n=todo.pop();assert n not in found;found.add(n);todo.extend(nodes[n].get('children',[]))
 return found
for root,total,meshes in [(1003,96,81),(1099,61,52)]:
 sub=descendants(root);assert len(sub)==total and sum('mesh' in nodes[x] for x in sub)==meshes
 assert inv['subtrees'][str(root)]['nodes']==total and inv['subtrees'][str(root)]['meshNodes']==meshes
expected={'skin':[6],'atlas':[1030],'axis':[1031],'cervical':list(range(1032,1037)),'thoracic':list(range(1018,1030)),'lumbar':list(range(1042,1036,-1)),'sacrum':[1007],'sternum':[1004,1005],'left-femur':[1141],'left-patella':[1157],'left-tibia':[1158],'left-fibula':[1159],'right-femur':[1111],'right-patella':[1129],'right-tibia':[1127],'right-fibula':[1128]}
links=0
for row,entry in zip(rows,old):
 assert row['name']==entry['name'] and row['region']==entry['region'] and row['oldAvailable']==entry['available']['female']
 assert [x['node'] for x in row['currentCandidates']]==expected.get(row['id'],[]),(row['id'],row['currentCandidates'])
 wanted='existing_scene' if row['oldAvailable'] else 'qualified_candidate' if row['id'] in expected else 'no_named_candidate';assert row['status']==wanted
 for x in row['currentCandidates']+row['relatedExcluded']:
  n=nodes[x['node']];e=n.get('extras',{});assert n['name']==x['name'] and n['mesh']==x['mesh'] and e.get('label')==x['label'] and e.get('ontologyid')==x['concept'];links+=1
 if row['id'].endswith('-hip'):
  assert not row['currentCandidates'];assert {x['node'] for x in row['relatedExcluded']}==({'left-hip':{1012,1014},'right-hip':{1011,1015}}[row['id']]);assert len(row['oldSourceNames'])==3
 if row['id'] not in ['skin','left-hip','right-hip']:assert row['oldSourceNames']==entry.get('femaleSourceMeshes',[])
assert links==41;counts=Counter(x['status'] for x in rows);assert dict(counts)=={'existing_scene':11,'no_named_candidate':32,'qualified_candidate':7};assert inv['summary']['newWholeBoneImportsAccepted']==0
for ni in [1037,1091,1098]:assert parents[ni] in [1017,1085,1092]
assert all(nodes[1037]['extras'][k]=='-' for k in ['label','ontologyid','representation_of'])
assert nodes[1091]['extras']['ontologyid']==nodes[1091]['extras']['representation_of']=='-';assert nodes[1091]['extras']['label']!='-'
assert nodes[1098]['extras']['ontologyid']=='UBERON:0007255'
term=J(L/'archive/raw/UBERON-0007255.json')['_embedded']['terms'][0];assert term['is_obsolete'] is False and term['label']=='intervertebral disk of lumbar vertebra'
assert sum(n.get('name','').startswith('VH_F_lumbar_vertebra_') for n in nodes)==6
assert any(k in nodes[6] for k in ['translation','rotation','scale'])
# Full-original verification is also run by the retained sternum source checker in the release suite.
verified=J(D/'data/sternum-source-check.json');assert verified['status']=='passed' and verified['sourceOriginalSHA256']==inv['source']['originalGLBSHA256']
baseline=J(A/'archive/runtime-glb-baseline.json');assert len(baseline)==51
for x in baseline:
 b=(D/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256']
assert (A/'archive/retained-inputs/dist/data/structures.json').read_bytes()==(D/'data/structures.json').read_bytes()
result={'release':'0.39.0','status':'passed','curriculumRows':50,'mappedAtlasEntries':11,'atlasGaps':39,'qualifiedCandidateRows':7,'noNamedCandidateRows':32,'currentCandidateObjects':37,'relatedExcludedObjects':4,'sourceFieldLinksVerified':links,'sourceNodesVerified':1160,'sourceMeshesVerified':956,'skeletalSubtreeMeshNodes':81,'lowerLimbSubtreeMeshNodes':52,'lumbarNumberingResolved':False,'priorGLBsPreserved':51,'geometryImported':0,'medicalApproval':False,'browserTested':False}
(D/'data/female-coverage-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
