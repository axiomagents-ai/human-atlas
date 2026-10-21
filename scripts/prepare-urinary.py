"""Preserve the ten pinned HRA urinary GLBs in two separate reference scenes.

Usage: python scripts/prepare-urinary.py /absolute/source-directory
No decimation, registration, mirroring, welding or source-normal changes.
"""
from pathlib import Path
from collections import Counter
import hashlib, json, re, shutil, struct, sys
import numpy as np

ROOT=Path(__file__).resolve().parents[1]; OUT=ROOT/'dist'; SRC=Path(sys.argv[1])
VERSION='0.13.0'; PIN='b036a91aaf7234f462b1249d4a5f4fb0e982f412'
H=lambda b:hashlib.sha256(b).hexdigest()
write=lambda p,v:p.write_text(json.dumps(v,indent=2)+'\n')
retained=OUT/'sources/hra-urinary';retained.mkdir(exist_ok=True)
pins={
'VH_F_Kidney_L.glb':'8ac1228e4db8c07cbf9f6c6dc7ca522c5b8d61f641927233a29ae6609b577403',
'VH_F_Kidney_R.glb':'a67508e6948723d34a29fea2bc8c96931a8fe2f8a08293fd1c3161cfcf13968e',
'VH_F_Ureter_L.glb':'90bdf4d8076691290dc89c3f212419bfdfc15018f210d54f359b162156206f46',
'VH_F_Ureter_R.glb':'35259f8afd8850ed90cb3051d1d4d94575634bd28f6fa1513c906bdd4710bbb1',
'VH_F_Urinary_Bladder.glb':'9c5732fc9628cd192bb8c8f2b4bbf22b9822a0dff5378a0d366d2f3cb2205b6a',
'VH_M_Kidney_L.glb':'733eef9ec169796196470e538dc248c4397bce0ff7ed679f7b7eb0bb9f185612',
'VH_M_Kidney_R.glb':'ff9821e0b8fb7fa6174a07b9cafb9f98bb25feca34ddc0e802beeefb24cd3779',
'VH_M_Ureter_L.glb':'b6e27766b5e5663fe31d96052caa49cd4fab782eed39367c26fec517b3ba0ebb',
'VH_M_Ureter_R.glb':'be2d0331aed637f2f291a342ee760dda41d3418a9e2e9a4070e1e845e3b3e581',
'VH_M_Urinary_Bladder.glb':'43b7f17e3f498d5e494a7757ce86c183ae458f83724ceaf922f6bdd6a35ff339'}
roles={
'UBERON:0002015':('capsule','cover','Kidney capsule','A connective-tissue covering around the kidney.'),
'UBERON:0008716':('hilum','region','Hilum region','A source-defined region at the medial gateway of the kidney; this surface is not an extra solid tissue organ.'),
'UBERON:0002189':('outer-cortex','cover','Outer renal cortex','The supplied outer cortical region. Renal corpuscles and convoluted tubules are microscopic structures, not individually resolved here.'),
'UBERON:0001284':('column','cortex','Renal column','Cortical tissue extends between neighbouring medullary pyramids.'),
'UBERON:0004200':('pyramid','medulla','Renal pyramid','A supplied medullary region; tubules and collecting ducts run through the medulla but are not individually reconstructed here.'),
'UBERON:0001228':('papilla','medulla','Renal papilla','A pyramid apex from which collecting ducts empty toward a minor calyx.'),
'UBERON:0001227':('minor-calyx','drainage','Minor calyx','A small collecting region that receives urine from a renal papilla.'),
'UBERON:0001226':('major-calyx','drainage','Major calyx','A larger collecting region formed downstream of minor calyces.'),
'UBERON:0001224':('pelvis','drainage','Renal pelvis','The collecting funnel leading into the ureter.'),
'UBERON:0001223':('ureter','drainage','Ureter','A muscular tube that carries urine from kidney to bladder.'),
'UBERON:0001222':('ureter','drainage','Ureter','A muscular tube that carries urine from kidney to bladder.'),
'UBERON:0004230':('bladder-neck','bladder','Bladder neck smooth muscle','The source-defined smooth-muscle region around the bladder outlet. No urethra is supplied.'),
'UBERON:0001257':('trigone','bladder','Bladder trigone region','A source-defined region associated with the two ureteral openings and the internal outlet; the urethra is absent from this packet.'),
'FMA:15939':('orifice','region','Right ureteral orifice region','A source-defined region where the right ureter opens into the bladder.'),
'FMA:15940':('orifice','region','Left ureteral orifice region','A source-defined region where the left ureter opens into the bladder.')}
foundations=['niddk-kidneys','niddk-urinary','openstax-renal-gross']
records=[];geometry={'female':[],'male':[]};inputs=[];catalogue=[]
for filename,pin in pins.items():
 raw=(SRC/filename).read_bytes();assert H(raw)==pin,filename
 magic,version,total=struct.unpack_from('<III',raw);assert magic==0x46546c67 and version==2 and total==len(raw)
 size=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+size]);binary=raw[28+size:]
 assert not doc.get('images') and not doc.get('textures')
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in doc['nodes'])
 sex='female' if filename.startswith('VH_F') else 'male';short=filename[5:-4];side='left' if short.endswith('_L') else 'right' if short.endswith('_R') else 'midline'
 region=side if side!='midline' else 'bladder';key=short.lower().replace('_l','-left').replace('_r','-right').replace('urinary_bladder','bladder')
 metadata=('kidney-'+sex+'-'+side if short.startswith('Kidney') else 'ureter-'+sex+'-'+side if short.startswith('Ureter') else 'urinary-bladder-'+sex)+'.md'
 md=(SRC/metadata).read_bytes();assert b'Creative Commons Attribution 4.0' in md
 doi=re.search(r'https://doi.org/10\.48539/[A-Za-z0-9.]+',md.decode()).group()
 sourceid='hra-'+sex+'-'+key
 (retained/filename).write_bytes(raw);(retained/metadata).write_bytes(md)
 inputs.append({'file':filename,'sha256':pin,'bytes':len(raw),'metadata':metadata,'metadataSHA256':H(md),'url':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/models/{filename}','metadataURL':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/markdown/ref-organs/{metadata}','doi':doi,'sourceId':sourceid,'reference':sex,'sourceVersion':'1.2' if short.startswith('Kidney') else '1.1'})
 def read(index):
  acc=doc['accessors'][index];view=doc['bufferViews'][acc['bufferView']];assert not acc.get('sparse') and view.get('buffer',0)==0
  dt=np.dtype({5123:'<u2',5125:'<u4',5126:'<f4'}[acc['componentType']]);width={'SCALAR':1,'VEC3':3}[acc['type']]
  start=view.get('byteOffset',0)+acc.get('byteOffset',0);stride=view.get('byteStride',dt.itemsize*width)
  result=np.ndarray((acc['count'],width),dtype=dt,buffer=binary,offset=start,strides=(stride,dt.itemsize)).copy()
  return result.reshape(-1) if width==1 else result
 for node_i,node in enumerate(doc['nodes']):
  if 'mesh' not in node:continue
  mesh=doc['meshes'][node['mesh']];assert len(mesh['primitives'])==1
  pr=mesh['primitives'][0];assert pr.get('mode',4)==4 and not pr.get('extensions')
  p=read(pr['attributes']['POSITION']);n=read(pr['attributes']['NORMAL']);f=read(pr['indices']).astype('<u4').reshape(-1,3)
  assert p.dtype==n.dtype==np.dtype('<f4') and p.shape==n.shape and np.isfinite(p).all() and np.isfinite(n).all() and f.max()<len(p)
  extra=node['extras'];cid=extra['ontologyid'];source_name=node['name'];source_label=extra['label']
  assert extra['source_spatial_entity']==('#VHFemaleOrgans' if sex=='female' else '#VHMaleOrgans')
  conflict=cid=='UBERON:0006082'
  if conflict:
   role='bladder-dome-source' if '_dome' in source_name else 'bladder-base-source';group='bladder';title='Bladder surface · source '+('dome' if '_dome' in source_name else 'base')
   summary='A supplied bladder surface region. Its node name and ontology label conflict; this selection retains source-qualified wording pending review.'
  else:role,group,title,summary=roles[cid]
  suffix=re.search(r'_([a-z])$',source_name);instance=suffix.group(1).upper() if suffix and role in ['pyramid','papilla','minor-calyx','major-calyx'] else None
  label=(('Left ' if side=='left' else 'Right ' if side=='right' else '')+title[0].lower()+title[1:]).strip();label=label[0].upper()+label[1:]+(' · '+instance if instance else '')
  if role=='orifice':label=title
  rid=f'ur-{sex}-{key}-{node_i}'
  r={'id':rid,'name':label,'sourceName':source_name,'sourceLabel':source_label,'sourceConcept':cid,'sourceNode':node_i,'sourceMesh':node['mesh'],'sourceFile':filename,'sourceSHA256':pin,'sourceExtras':extra,'sourceMaterial':pr.get('material'),'reference':sex,'side':side if role!='orifice' else 'right' if cid=='FMA:15939' else 'left','region':region,'role':role,'group':group,'instance':instance,'labelConflict':conflict,'summary':summary,'synonyms':[source_label,role.replace('-',' '),side,sex]+([instance] if instance else []),'sources':[sourceid]+foundations,'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':VERSION,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction','vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexSHA256':H(f.tobytes()),'bounds':[p.min(0).tolist(),p.max(0).tolist()]}
  if conflict:r['labelNote']='Both source dome and base carry the label “fundus of urinary bladder” and UBERON:0006082. We retain the two supplied surface names without teaching that dome and fundus are interchangeable. No corrected ontology assignment is invented.'
  elif role=='hilum':r['labelNote']='Source-defined hilum region, displayed separately from tissue bodies. No vessels are supplied; no new solid tissue is inferred from this annotation surface.'
  elif role=='orifice':r['labelNote']='This source region marks an opening; it does not supply a complete lumen, urethra or functional valve.'
  elif role=='papilla':r['labelNote']='Papillae are packaged in the female ureter files and male kidney files. This is a retained file-organisation discrepancy, not a demonstrated sex difference.'
  records.append(r);geometry[sex].append((r,p,n,f));catalogue.append({'id':rid,'file':filename,'node':node_i,'mesh':node['mesh'],'sourceName':source_name,'extras':extra,'positionAccessor':pr['attributes']['POSITION'],'normalAccessor':pr['attributes']['NORMAL'],'indexAccessor':pr['indices'],'positionSHA256':r['positionSHA256'],'normalSHA256':r['normalSHA256'],'orderedUInt32IndexSHA256':r['indexSHA256']})
assets=[]
for sex,objects in geometry.items():
 binary=bytearray();views=[];accessors=[];meshes=[];nodes=[]
 def accessor(a,component,kind,target,bounds=False):
  binary.extend(b'\0'*(-len(binary)%4));offset=len(binary);binary.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target})
  acc={'bufferView':len(views)-1,'componentType':component,'count':len(a),'type':kind}
  if bounds:acc.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  accessors.append(acc);return len(accessors)-1
 for r,p,n,f in objects:
  pos=accessor(p,5126,'VEC3',34962,True);normal=accessor(n,5126,'VEC3',34962);index=accessor(f.reshape(-1),5125,'SCALAR',34963)
  meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pos,'NORMAL':normal},'indices':index,'material':0}]})
  nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':sex,'region':r['region'],'anatomy_role':r['role'],'source_file':r['sourceFile'],'source_node':r['sourceNode'],'source_name':r['sourceName']}})
 doc={'asset':{'version':'2.0','generator':'Human Atlas exact HRA urinary importer '+VERSION},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.30,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(binary)}],'bufferViews':views,'accessors':accessors}
 header=json.dumps(doc,separators=(',',':')).encode();header+=b' '*(-len(header)%4)
 payload=struct.pack('<III',0x46546c67,2,28+len(header)+len(binary))+struct.pack('<II',len(header),0x4e4f534a)+header+struct.pack('<II',len(binary),0x004e4942)+binary
 assert len(payload)<25*1024*1024
 file='assets/'+sex+'-urinary.glb';(OUT/file).write_bytes(payload)
 assets.append({'file':file,'bytes':len(payload),'sha256':H(payload),'objects':len(objects),'triangles':sum(r['triangles'] for r,*_ in objects),'bounds':[np.min([r['bounds'][0] for r,*_ in objects],0).tolist(),np.max([r['bounds'][1] for r,*_ in objects],0).tolist()],'source':'hra-urinary-'+sex})
baseline=retained/'baseline-0.12-assets.json'
if not baseline.exists():write(baseline,{'release':'0.12.0','assets':json.loads((OUT/'data/assets.json').read_text())})
sources=[{'id':i['sourceId'],'title':('HRA · '+i['reference'].title()+' '+i['file'][5:-4].replace('_',' ')),'url':i['doi'],'section':'Pinned HRA v1.3 container; organ v'+i['sourceVersion']+' · 6 May 2022','use':'Original object names, source coordinates and CC BY 4.0. Upstream review does not approve this application.','accessed':'2026-10-21','license':'CC BY 4.0'} for i in inputs]
sources += [
 {'id':'niddk-kidneys','title':'NIDDK · Your Kidneys & How They Work','url':'https://www.niddk.nih.gov/health-information/kidney-disease/kidneys-how-they-work','section':'How do my kidneys work? · nephron and filtration','use':'Short original kidney-function context; no artwork or passages reproduced.','accessed':'2026-10-21'},
 {'id':'niddk-urinary','title':'NIDDK · The Urinary Tract & How It Works','url':'https://www.niddk.nih.gov/health-information/urologic-diseases/urinary-tract-how-it-works','section':'Urinary tract; how urination occurs','use':'Kidney→ureter→bladder→urethra context. Urethra geometry remains explicitly absent.','accessed':'2026-10-21'},
 {'id':'openstax-renal-gross','title':'OpenStax · Gross Anatomy of the Kidney','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/25-3-gross-anatomy-of-the-kidney','section':'§25.3 · internal anatomy','use':'Original concise cortex/medulla/calyx/pelvis context. No textbook artwork, table or prose reproduced.','accessed':'2026-10-21'},
 {'id':'openstax-renal-micro','title':'OpenStax · Microscopic Anatomy of the Kidney','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/25-4-microscopic-anatomy-of-the-kidney','section':'§25.4 · renal corpuscle and nephron segments','use':'Conceptual nephron and filtration-barrier topology. Original diagrams remain schematic, with no copied artwork.','accessed':'2026-10-21'},
 {'id':'openstax-filtration','title':'OpenStax · Physiology of Urine Formation: Glomerular Filtration','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/25-5-physiology-of-urine-formation','section':'§25.5 · filtration membrane','use':'Short original filtration-barrier explanations; no numerical filtration model.','accessed':'2026-10-21'},
 {'id':'openstax-tubules','title':'OpenStax · Physiology of Urine Formation: Tubular Reabsorption and Secretion','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/25-6-tubular-reabsorption','section':'§25.6 · tubular transport','use':'Reabsorption versus secretion directions; no molecule counts, clinical guidance or simulated physiology.','accessed':'2026-10-21'}]
write(OUT/'data/urinary.json',records);write(OUT/'data/urinary-sources.json',sources);write(retained/'source-primitives.json',catalogue)
evidence={'version':VERSION,'accessed':'2026-10-21','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'upstreamCommit':PIN,'creators':['Kristen Browne','Heidi Schlehlein'],'credit':'HuBMAP CCF 3D Reference Object Library, 2022; Browne, Schlehlein, Herr, Quardokus, Bueckle, Börner. Created using Visible Human data from the US National Library of Medicine.','license':'CC BY 4.0','inputs':inputs,'assets':assets,'counts':{sex:{'objects':len(items),'vertices':sum(len(p) for r,p,n,f in items),'normals':sum(len(n) for r,p,n,f in items),'triangles':sum(len(f) for r,p,n,f in items),'groups':dict(Counter(r['group'] for r,p,n,f in items))} for sex,items in geometry.items()},'preservation':{'baseline':'sources/hra-urinary/baseline-0.12-assets.json','sha256':H(baseline.read_bytes()),'priorAssets':len(json.loads(baseline.read_text())['assets'])},'transformations':['Interleaved source accessors unpacked without changing any Float32 position or normal. Ordered triangle values retained; runtime index encoding is UInt32.','Original glTF metre coordinates and axes retained. All source and parent nodes have no transforms. One display-only whole-scene recentering; no registration across reference bodies.','All ten source files retained. No decimation, smoothing, normal recomputation, welding, mirroring, rescaling, source geometry repair or invented connection. Source materials are replaced with teaching colours.'],'limitations':['Two separate reconstructed references, not a population norm or registered scan of the current whole-body references. Supplied left/right geometry is retained; independent bilateral segmentation is not asserted.','166 source selections: 87 female and 79 male. Repeated pyramids/calyces are source instances, not a complete count for every person. No one-to-one pyramid mapping across references.','No urethra, renal blood vessels, nephrons, microscopic tissue layers, measured capsule/cortex thickness, urine flow or dynamic wall motion is supplied.','Both bladder dome and base source surfaces are labelled fundus with UBERON:0006082. Runtime labels stay source-qualified and the conflict remains open; no corrected ontology identity is invented.','Male papillae remain in kidney GLBs despite metadata saying they were moved to ureter files. Female papillae are in ureter files. This is file organisation, not demonstrated sexual dimorphism.','Hilum and ureteral-orifice regions are distinguished from solid tissue bodies. Source surfaces do not establish a watertight lumen, urine junction or full vessel network.','Nephron and filtration-barrier diagrams are original concept schematics, not measured geometry or histology registered to either HRA reference.','Original source contributors/reviewers are not Human Atlas reviewers. Independent anatomy/histology/illustration and actual browser/Mac/iPad acceptance remain open.']}
write(OUT/'data/urinary-evidence.json',evidence)
(retained/'CREDIT.md').write_text('''# HRA urinary reference geometry

Original 3D reference objects by Kristen Browne and Heidi Schlehlein, 6 May 2022,
HuBMAP; project lead Katy Börner. Overall library: Browne, Schlehlein, Bruce W.
Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner. Created using US NLM
Visible Human male/female data. Each original metadata file and DOI is retained.

Original GLBs, metadata and geometry derivatives: CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/ . Source repository:
https://github.com/hubmapconsortium/ccf-releases at
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, v1.3 container. Kidneys v1.2;
ureters/bladders v1.1. Exact downloaded bytes and identities are in the evidence.

Changes by Human Atlas: combine the five supplied same-reference organ files
into one untextured GLB per reference; unpack interleaved accessors; keep every
position, normal and ordered triangle; encode indices as UInt32; add stable IDs,
source-qualified labels and teaching colours. No mesh movement, mirroring,
registration, decimation, normal alteration, welding or invented anatomy.

Source dome/base label conflict and male papilla file-organisation discrepancy
remain explicit. Hilum/orifice regions are not extra tissue bodies. Source review
does not approve Human Atlas. Medical and actual browser/device gates remain open.
''')
print(json.dumps({'assets':assets,'counts':evidence['counts']},indent=2))
