"""Exact HRA heart import. Usage: python scripts/prepare-heart.py <source-dir>.

Retains every Float32 position/normal and ordered triangle in separate references.
No geometry repair, registration, motion, mirroring or inferred vessel geometry.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,re,struct,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1])
VERSION='0.14.0';PIN='b036a91aaf7234f462b1249d4a5f4fb0e982f412'
H=lambda b:hashlib.sha256(b).hexdigest()
write=lambda p,v:p.write_text(json.dumps(v,indent=2)+'\n')
retained=OUT/'sources/hra-heart';retained.mkdir(exist_ok=True)
pins={'female':('9afdfb2ccf926869813582cfe150dce8cb28377417a968a4f29a5b8dc060428b','e417eb42e992dfc0610daadc8c8bb71504d58376ea41608c80aa449005fc76d1'),'male':('b1237e7e765178e9357fd2ea7ccf19d55d0bf9ca55e187886635febe28244c70','4557d6d904bf7bdd1ec3d3350d9948f2be602440c99e2bf3cd633e61e1da2f52')}
# Stable IDs follow the explicit source ontologyid, never its conflicting URI field.
roles={
 'UBERON:0002078':('right-atrium','chamber','Right atrium','Receives systemic venous return.','right'),
 'UBERON:0002079':('left-atrium','chamber','Left atrium','Receives blood returning from the lungs.','left'),
 'UBERON:0002080':('right-ventricle','chamber','Right ventricle','Pumps blood toward the lungs.','right'),
 'UBERON:0002084':('left-ventricle','chamber','Left ventricle','Pumps blood toward the systemic circulation.','left'),
 'UBERON:0002094':('septum','septum','Interventricular septum','A supplied tissue surface between the ventricles.','midline'),
 'UBERON:0002134':('tricuspid','valve','Tricuspid valve','Guards the right atrium–right ventricle route.','right'),
 'UBERON:0002135':('mitral','valve','Mitral valve','Guards the left atrium–left ventricle route.','left'),
 'UBERON:0002137':('aortic','valve','Aortic valve','Guards the left ventricle–aorta route. No separate aortic mesh is supplied.','left'),
 'UBERON:0002146':('pulmonary','valve','Pulmonary valve','Guards the right ventricle–pulmonary trunk route. No separate trunk mesh is supplied.','right'),
 'FMA:7264':('papillary-anterior','papillary','Papillary surface · source anterior','Source label: anterior papillary muscle of left ventricle. Its geometry-to-chamber interpretation remains open.','unassigned'),
 'FMA:7265':('papillary-anterolateral','papillary','Papillary surface · source anterolateral','Source label: anterolateral head of lateral papillary muscle of left ventricle.','unassigned'),
 'FMA:7262':('papillary-septal','papillary','Papillary surface · source septal','Source label: septal papillary muscle of right ventricle.','unassigned'),
 'FMA:7261':('papillary-posterior','papillary','Papillary surface · source posterior','Source label: posterior papillary muscle of right ventricle.','unassigned'),
 'FMA:7267':('papillary-posteromedial','papillary','Papillary surface · source posteromedial','Source label: posteromedial head of posterior papillary muscle of left ventricle.','unassigned')}
records=[];assets=[];inputs=[];catalogue=[]
for sex,(pin,mdpin) in pins.items():
 filename='VH_'+('F' if sex=='female' else 'M')+'_Heart.glb';metadata='heart-'+sex+'.md'
 raw=(SRC/filename).read_bytes();md=(SRC/metadata).read_bytes();assert H(raw)==pin and H(md)==mdpin
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+size]);binary=raw[28+size:]
 assert not doc.get('images') and not doc.get('textures')
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in doc['nodes'])
 assert b'Creative Commons Attribution 4.0' in md
 for name,payload in [(filename,raw),(metadata,md)]: (retained/name).write_bytes(payload)
 doi=re.search(r'https://doi.org/10\.48539/[A-Za-z0-9.]+',md.decode()).group()
 inputs.append({'file':filename,'bytes':len(raw),'sha256':pin,'metadata':metadata,'metadataSHA256':mdpin,'reference':sex,'sourceId':'hra-heart-'+sex,'sourceVersion':'1.2','date':'2022-05-06','doi':doi,'url':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/models/{filename}','metadataURL':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/markdown/ref-organs/{metadata}'})
 def read(index):
  a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']];assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
  dt=np.dtype({5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);width={'SCALAR':1,'VEC3':3}[a['type']];offset=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',dt.itemsize*width)
  result=np.ndarray((a['count'],width),dtype=dt,buffer=binary,offset=offset,strides=(stride,dt.itemsize)).copy()
  return result.reshape(-1) if width==1 else result
 objects=[]
 for ni,node in enumerate(doc['nodes']):
  if 'mesh' not in node:continue
  mesh=doc['meshes'][node['mesh']];assert len(mesh['primitives'])==1;pr=mesh['primitives'][0];assert pr.get('mode',4)==4 and not pr.get('extensions')
  p=read(pr['attributes']['POSITION']);n=read(pr['attributes']['NORMAL']);f=read(pr['indices']).astype('<u4').reshape(-1,3)
  assert p.dtype==n.dtype==np.dtype('<f4') and p.shape==n.shape and np.isfinite(p).all() and np.isfinite(n).all() and f.max()<len(p)
  ex=node['extras'];role,group,title,summary,side=roles[ex['ontologyid']];assert ex['source_spatial_entity']==('#VHFemaleOrgans' if sex=='female' else '#VHMaleOrgans')
  conflict=sex=='male' and role in ['papillary-anterolateral','papillary-posterior'];uncertain=group=='papillary'
  note=''
  if uncertain:note='This is one supplied source-labelled papillary surface, not a complete functional valve apparatus. Its exact tissue extent and chamber relationship require independent interpretation; no chamber reassignment or complete chordal attachment is inferred.'
  if role=='papillary-anterior':note+=' The source label and FMA:7264 both refer to the left ventricle (IFAA/FIPAT crosswalk); that does not independently verify this mesh placement.'
  if conflict:note+=' The source ontologyid and representation_of URI disagree: '+ex['ontologyid']+' versus '+ex['representation_of']+'. Both original fields are retained; the URI is not used as a verified identity.'
  r={'id':'ht-'+sex+'-'+role,'name':title,'reference':sex,'side':side,'role':role,'group':group,'summary':summary,'detail':('A source-labelled chamber surface is not an independently segmented blood-pool volume or a layer-resolved wall. No measured wall thickness or pressure is supplied.' if group=='chamber' else 'The static reconstruction does not establish leaflet motion, chordal mechanics, tissue thickness or the cardiac cycle.' if group in ['valve','papillary'] else 'The supplied septum surface does not resolve conduction bundles or histological layers.'),'sourceName':node['name'],'sourceLabel':ex['label'],'sourceConcept':ex['ontologyid'],'sourceNode':ni,'sourceMesh':node['mesh'],'sourceMaterial':pr.get('material'),'sourceFile':filename,'sourceSHA256':pin,'sourceExtras':ex,'sourceHasVertexColours':'COLOR_0' in pr['attributes'],'labelConflict':conflict,'identityUncertain':uncertain,'labelNote':note,'sources':['hra-heart-'+sex,'nhlbi-heart-anatomy','nhlbi-heart-flow']+(['ifaa-papillary-left','fma-papillary-left'] if role=='papillary-anterior' else []),'synonyms':[ex['label'],role.replace('-',' '),sex,side],'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':VERSION,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction','vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexSHA256':H(f.tobytes()),'bounds':[p.min(0).tolist(),p.max(0).tolist()]}
  records.append(r);objects.append((r,p,n,f));catalogue.append({'id':r['id'],'file':filename,'node':ni,'mesh':node['mesh'],'sourceName':node['name'],'extras':ex,'positionAccessor':pr['attributes']['POSITION'],'normalAccessor':pr['attributes']['NORMAL'],'indexAccessor':pr['indices'],'positionSHA256':r['positionSHA256'],'normalSHA256':r['normalSHA256'],'orderedUInt32IndexSHA256':r['indexSHA256']})
 assert len(objects)==len(roles)==14 and len({r['role'] for r,*_ in objects})==14
 b=bytearray();views=[];accessors=[];meshes=[];nodes=[]
 def acc(a,component,kind,target,bounds=False):
  b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target});v={'bufferView':len(views)-1,'componentType':component,'count':len(a),'type':kind}
  if bounds:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  accessors.append(v);return len(accessors)-1
 for r,p,n,f in objects:
  pos=acc(p,5126,'VEC3',34962,True);normal=acc(n,5126,'VEC3',34962);index=acc(f.reshape(-1),5125,'SCALAR',34963)
  meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pos,'NORMAL':normal},'indices':index,'material':0}]});nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':sex,'anatomy_role':r['role'],'source_file':filename,'source_node':r['sourceNode'],'source_name':r['sourceName']}})
 result={'asset':{'version':'2.0','generator':'Human Atlas exact HRA heart importer '+VERSION},'scene':0,'scenes':[{'nodes':list(range(14))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.3,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(b)}],'bufferViews':views,'accessors':accessors}
 header=json.dumps(result,separators=(',',':')).encode();header+=b' '*(-len(header)%4);payload=struct.pack('<III',0x46546c67,2,28+len(header)+len(b))+struct.pack('<II',len(header),0x4e4f534a)+header+struct.pack('<II',len(b),0x004e4942)+b
 file='assets/'+sex+'-heart.glb';(OUT/file).write_bytes(payload);assets.append({'file':file,'bytes':len(payload),'sha256':H(payload),'objects':14,'triangles':sum(r['triangles'] for r,*_ in objects),'source':'hra-heart-'+sex,'bounds':[np.min([r['bounds'][0] for r,*_ in objects],0).tolist(),np.max([r['bounds'][1] for r,*_ in objects],0).tolist()]})
baseline=retained/'baseline-0.13-assets.json'
if not baseline.exists():write(baseline,{'release':'0.13.0','assets':json.loads((OUT/'data/assets.json').read_text())})
sources=[{'id':i['sourceId'],'title':'HRA · '+i['reference'].title()+' heart v1.2','url':i['doi'],'section':'6 May 2022 · pinned v1.3 release container','use':'Original 14-object reference, exact source labels and coordinates. CC BY 4.0. Upstream review is separate from Human Atlas approval.','accessed':'2026-10-21','license':'CC BY 4.0'} for i in inputs]+[
 {'id':'nhlbi-heart-anatomy','title':'NHLBI · What the Heart Looks Like','url':'https://www.nhlbi.nih.gov/health/heart/anatomy','section':'Heart chambers and tissue · updated 24 March 2022','use':'Factual chamber/septum and muscle context. Original short explanations; no artwork, video or passages copied.','accessed':'2026-10-21'},
 {'id':'nhlbi-heart-flow','title':'NHLBI · How Blood Flows through the Heart','url':'https://www.nhlbi.nih.gov/health/heart/blood-flow','section':'Heart valves; adding oxygen; coronary supply · updated 25 June 2025','use':'Valve endpoints and separate pulmonary/systemic routes. Concept arrows carry no velocity, pressure or timing. No artwork/video copied.','accessed':'2026-10-21'},
 {'id':'aha-heart-valves','title':'American Heart Association · Heart Valves and Circulation','url':'https://www.heart.org/en/health-topics/heart-valve-problems-and-disease/about-heart-valves','section':'Four valves in circulation order · reviewed 2 June 2026','use':'Independent cross-check of route and valve relationships. No illustration, video or prose reproduced.','accessed':'2026-10-21'},
 {'id':'nhlbi-heart-beats','title':'NHLBI · How the Heart Beats','url':'https://www.nhlbi.nih.gov/health/heart/heart-beats','section':'Electrical activity · updated 25 June 2025','use':'SA node, atrial activation, AV delay and ventricular activation as link-only context; no conduction mesh or measured timing is supplied.','accessed':'2026-10-21'},
 {'id':'fma-papillary-left','title':'FMA via EMBL-EBI OLS · Anterior papillary muscle of left ventricle','url':'https://www.ebi.ac.uk/ols4/ontologies/fma/classes?iri=http%3A%2F%2Fpurl.org%2Fsig%2Font%2Ffma%2Ffma7264','section':'FMA:7264 parent-level term and head-level parts','use':'Source terminology scope: a muscle and one of its heads are not two independent whole muscles. Does not validate geometry placement.','accessed':'2026-10-21'},
 {'id':'ifaa-papillary-left','title':'IFAA / FIPAT · Left superior papillary muscle','url':'https://ifaa.unifr.ch/Public/TNAEntryPage/auto/unit/LAEN/TAH3692%20Unit%20EN.htm','section':'TAH:U3692 / FMA:7264 crosswalk · dated 21 June 2025; work in progress','use':'FMA:7264 is a left-ventricular papillary term. This verifies terminology correspondence, not geometry placement. Link-only; no terminology artwork copied.','accessed':'2026-10-21'}]
e={'version':VERSION,'accessed':'2026-10-21','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'upstreamCommit':PIN,'license':'CC BY 4.0','credit':'Kristen Browne (male creator field); Kristen Browne and Heidi Schlehlein (female creator field), HuBMAP 2022. Overall library: Browne, Schlehlein, Herr, Quardokus, Bueckle and Börner. Visible Human data from the US National Library of Medicine.','inputs':inputs,'assets':assets,'counts':{sex:{'objects':14,'vertices':sum(r['vertices'] for r in records if r['reference']==sex),'normals':sum(r['vertices'] for r in records if r['reference']==sex),'triangles':sum(r['triangles'] for r in records if r['reference']==sex),'groups':dict(Counter(r['group'] for r in records if r['reference']==sex))} for sex in pins},'preservation':{'baseline':'sources/hra-heart/'+baseline.name,'sha256':H(baseline.read_bytes()),'priorAssets':len(json.loads(baseline.read_text())['assets'])},'transformations':['Original Float32 positions and normals retained byte for byte, respecting accessor byteStride. All ordered triangle values retained, with UInt32 runtime index encoding.','Source glTF metre coordinates and axes retained; original and parent nodes have no transforms. Display-only recentering is applied to one active scene. No reference registration, scaling, repair, smoothing, welding or mirroring.','Source colours/materials and vertex colours replaced by teaching colours; original source files retain all original attributes and materials. No geometry is moved or invented.'],'limitations':['Two separate Visible Human-derived references, not population norms, a sex-comparison study or registration to the whole-body atlas. Same labels do not establish pointwise correspondence.','Each reference supplies four source-labelled chamber surfaces, one septum, four static valve objects and five source-labelled papillary surfaces. Chamber meshes are not validated blood-pool volumes or layer-resolved wall models.','No separate aorta, caval/pulmonary/coronary vessel meshes, pericardial sac, conduction system, independently identified chordae/individual valve leaflets or cellular/histological geometry are supplied. Embedded unlabelled surface features are not separately assigned.','The five papillary muscle/head selections retain source-qualified names; they are not five independent whole muscles. FMA:7264 is a parent-level term with head-level parts, including FMA:7265. Source label/FMA:7264 refers to the left ventricle, but the mesh-to-chamber interpretation remains open. No source error or reassignment is inferred solely from its appearance.','Two male papillary objects contain mismatched ontologyid and representation_of URI fields (7265 versus 72655; 7261 versus 72611). Exact originals remain available; no corrected semantic assignment is invented.','Metadata names organ v1.2 while the female embedded anatomical_structure_of says V1.1 and the male embedded reference is unversioned. The male creator field lists Browne alone, while its citation lists Browne and Schlehlein. Preserve both original records rather than silently reconciling authorship/version.','Hide/reveal retains complete object positions. No clipping, exploded pose, valve motion, blood-flow simulation, pressure, rate, measured wall thickness, patient diagnosis or cardiac-cycle timing.','The circulation map is an original adult concept diagram, not source mesh geometry. It omits fetal shunts, coronary and other tributaries and microcirculation details. Arrows show order, without representing simultaneous valve states or motion.','Independent anatomical/papillary/illustration and supported browser/Mac/iPad acceptance remain open. Upstream reviewer Shin Lin is credited only in original metadata and is not an appointed Human Atlas reviewer.']}
e['circulation']={'content':'heart-content.js','diagram':'heart-map.js','targets':14,'sourceCounterpartsPerReference':8,'conceptOnlyTargets':6,'representation':'original adult concept map; not to scale, not registered and not simulated motion or flow'}
write(OUT/'data/heart.json',records);write(OUT/'data/heart-sources.json',sources);write(OUT/'data/heart-evidence.json',e);write(retained/'source-primitives.json',catalogue)
(retained/'CREDIT.md').write_text('''# HRA heart references

Original metadata and GLBs: HuBMAP CCF 3D Reference Object Library, 6 May 2022.
Female creator field: Kristen Browne and Heidi Schlehlein. Male creator field:
Kristen Browne; its citation also names Heidi Schlehlein. Overall library:
Browne, Schlehlein, Bruce W. Herr II, Ellen Quardokus, Andreas Bueckle and Katy
Börner. Created using US NLM Visible Human male/female data. Original metadata
records upstream reviewer Shin Lin; he has not been appointed by Human Atlas.

Originals and geometry derivatives: CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/ . Repository commit
b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container. Metadata organ v1.2,
female embedded anatomical_structure_of V1.1; male embedded reference unversioned. Exact DOI/URLs/hashes are in the evidence.

Changes by Human Atlas: unpack all positions/normals, retain their Float32 bytes
and ordered triangle values, use UInt32 indices, remove source vertex colours
and materials for teaching colours, add stable IDs and source-qualified labels.
Keep references separate. No repair, decimation, smoothing, normal recomputation,
registration, rescaling, welding, mirroring or invented anatomy/motion.

Papillary identities/placement and two male ontology/URI mismatches remain open.
Source review does not approve the application. Original circulation concept map
and short text by Human Atlas (2026), CC BY 4.0; linked texts/art are not copied.
''')
all_assets=json.loads((OUT/'data/assets.json').read_text());new_files={a['file'] for a in assets};write(OUT/'data/assets.json',[a for a in all_assets if a['file'] not in new_files]+assets)
global_sources=json.loads((OUT/'data/sources.json').read_text());new_ids={s['id'] for s in sources};write(OUT/'data/sources.json',[s for s in global_sources if s['id'] not in new_ids]+sources)
print(json.dumps({'assets':assets,'counts':e['counts']},indent=2))
