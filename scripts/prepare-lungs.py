"""Exact selected HRA respiratory import; original aggregates retained in sources.
Usage: python scripts/prepare-lungs.py <source-directory>
"""
from pathlib import Path
from collections import Counter
import hashlib,json,re,struct,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1]);VERSION='0.15.0';PIN='b036a91aaf7234f462b1249d4a5f4fb0e982f412'
H=lambda b:hashlib.sha256(b).hexdigest();write=lambda p,v:p.write_text(json.dumps(v,indent=2)+'\n')
retained=OUT/'sources/hra-lungs';retained.mkdir(exist_ok=True)
pins={'female':('a6a81718f4d0974bcbab47c6dc38efc941ad5c7f5f256bf7ff112c710a7fd932','7e0d162ffcf8f9cc9e51d04ae04ed86c96aa0385833c6e71316d8fd5b9df1915'),'male':('e64351b72b0bc5289a4dc32ba2b402b9c974f9ec0b1972bf06b436864f917913','88949ea7a84da892d91ebfa38bf4b7159054469ff840e1bfe5287574792f6cdf')}
conflicts={16:'Source name/hierarchy describes a left posterior basal segment surface, but label and FMA:7508 identify a bronchus. No corrected ontology assignment is invented.',84:'Source name says right apical bronchus, but label/FMA:7416 identify right superior segmental bronchus; a separate node 83 has that identity. No reassignment or one-to-one counterpart is inferred.',85:'Source name says right anterior basal bronchus, but label/FMA:7399 identify right posterior segmental bronchus; a separate node 82 has that identity. No reassignment or one-to-one counterpart is inferred.'}
records=[];catalogue=[];inputs=[];assets=[];excluded=[];hierarchies={}
for sex,(pin,mdpin) in pins.items():
 filename='VH_'+('F' if sex=='female' else 'M')+'_Lung.glb';metadata='lung-'+sex+'.md';raw=(SRC/filename).read_bytes();md=(SRC/metadata).read_bytes();assert H(raw)==pin and H(md)==mdpin
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+size]);binary=raw[28+size:]
 assert not doc.get('images') and not doc.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in doc['nodes']);assert b'Creative Commons Attribution 4.0' in md
 for name,payload in [(filename,raw),(metadata,md)]: (retained/name).write_bytes(payload)
 doi=re.search(r'https://doi.org/10\.48539/[A-Za-z0-9.]+',md.decode()).group();inputs.append({'file':filename,'bytes':len(raw),'sha256':pin,'metadata':metadata,'metadataSHA256':mdpin,'reference':sex,'sourceId':'hra-lungs-'+sex,'sourceVersion':'1.2','date':'2022-05-06','doi':doi,'url':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/models/{filename}','metadataURL':f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/markdown/ref-organs/{metadata}'})
 parents={c:i for i,n in enumerate(doc['nodes']) for c in n.get('children',[])};hierarchies[sex]=doc['nodes']
 def read(index):
  a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']];assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
  dt=np.dtype({5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);width={'SCALAR':1,'VEC3':3}[a['type']];offset=v.get('byteOffset',0)+a.get('byteOffset',0);stride=v.get('byteStride',dt.itemsize*width)
  a=np.ndarray((a['count'],width),dtype=dt,buffer=binary,offset=offset,strides=(stride,dt.itemsize)).copy();return a.reshape(-1) if width==1 else a
 objects=[]
 for ni,node in enumerate(doc['nodes']):
  if 'mesh' not in node:continue
  mesh=doc['meshes'][node['mesh']];assert len(mesh['primitives'])==1;pr=mesh['primitives'][0];assert pr.get('mode',4)==4 and not pr.get('extensions')
  p=read(pr['attributes']['POSITION']);n=read(pr['attributes']['NORMAL']);f=read(pr['indices']).astype('<u4').reshape(-1,3);assert p.dtype==n.dtype==np.dtype('<f4') and p.shape==n.shape and np.isfinite(p).all() and np.isfinite(n).all() and f.max()<len(p)
  ex=node['extras'];assert ex['source_spatial_entity']==('#VHFemaleOrgans' if sex=='female' else '#VHMaleOrgans') or (sex=='male' and ni==37 and ex['source_spatial_entity']=='-');short=node['name'][5:];parent=parents.get(ni);anc=[];cur=parent
  while cur is not None:anc.append(cur);cur=parents.get(cur)
  lobe_node=next((i for i in anc if re.search(r'(?:L|R)(?:_lung|_lungs)?_(?:upper|middle|lower)_lobe$',doc['nodes'][i]['name'])),None)
  lobe=None
  if lobe_node is not None:
   lname=doc['nodes'][lobe_node]['name'];side='left' if re.search(r'_L_',lname) else 'right';part=re.search(r'(upper|middle|lower)_lobe$',lname).group(1);lobe=side+'-'+part
  else:
   names=' '.join([short]+[doc['nodes'][i]['name'][5:] for i in anc]);side='left' if (short.endswith('_L')or short.startswith('left_')or 'bronchi_L' in names or 'bronchus_L' in names) else 'right' if (short.endswith('_R')or short.startswith('right_')or 'bronchi_R' in names or 'bronchus_R' in names) else 'midline'
  group='hilum' if 'hilum' in short else 'segment' if lobe else 'cartilage' if ('cartilage' in short or short=='carina') else 'airway'
  conflict=sex=='male' and ni in conflicts;missing=ex.get('ontologyid')=='-';generic=sex=='male' and ni==86;uncertain=conflict or missing or generic
  title=ex['label'][0].upper()+ex['label'][1:] if ex['label']!='-' else short.replace('_',' ').capitalize()+' · source name only'
  if group=='hilum':title=(lobe.replace('-',' ').title()+' hilar patch') if lobe else side.title()+' whole hilar aggregate'
  if conflict:title={16:'Source segment surface · unresolved identity',84:'Source airway · apical-name conflict',85:'Source airway · anterior-basal-name conflict'}[ni]
  if generic:title='Bronchus · unspecified source object'
  rid=f'lu-{sex}-{ni}';note=conflicts[ni] if conflict else 'The source label, ontologyid and representation_of are placeholders. The male trachea also has a placeholder source_spatial_entity; original file coordinates/hierarchy are retained without external registration. The display retains the node name; no ontology identity or reference counterpart is invented.' if missing else 'This object has only a generic bronchus label. Its exact branch identity is not supplied, and it has no automatically mapped reference counterpart.' if generic else ''
  summary={'segment':'A source-named bronchopulmonary segment surface within a supplied lobe group. It does not resolve individual alveoli or measured ventilation.','hilum':'A lobe-associated source hilar patch. This region annotation is not a separate solid tissue organ or a complete vessel/lumen network.','cartilage':'A source-labelled laryngeal or tracheobronchial cartilage object, retained in the original reference frame.','airway':'A supplied airway surface. Its source extent does not establish a complete connected lumen or distal bronchiole tree.'}[group]
  r={'id':rid,'name':title,'reference':sex,'side':side,'lobe':lobe,'group':group,'role':group+'-'+(ex['ontologyid'] if not uncertain else 'source-node-'+str(ni)),'summary':summary,'sourceName':node['name'],'sourceLabel':ex['label'],'sourceConcept':ex['ontologyid'],'sourceNode':ni,'sourceMesh':node['mesh'],'sourceParent':parent,'sourceAncestors':anc,'sourceLobeNode':lobe_node,'sourceFile':filename,'sourceSHA256':pin,'sourceExtras':ex,'sourceMaterial':pr.get('material'),'sourceAttributes':pr['attributes'],'labelConflict':conflict,'identityMissing':missing,'identityUncertain':uncertain,'labelNote':note,'sources':['hra-lungs-'+sex,'nhlbi-respiratory']+(['fma-lung-conflicts'] if conflict else []),'synonyms':[ex['label'],short.replace('_',' '),lobe or '',side,sex],'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':VERSION,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction','vertices':len(p),'triangles':len(f),'positionSHA256':H(p.tobytes()),'normalSHA256':H(n.tobytes()),'indexSHA256':H(f.tobytes()),'bounds':[p.min(0).tolist(),p.max(0).tolist()]}
  keep=ni not in [3,19];catalogue.append({**{k:r[k] for k in ['id','sourceFile','sourceNode','sourceMesh','sourceParent','sourceAncestors','sourceLobeNode','sourceName','sourceExtras','sourceAttributes','vertices','triangles','positionSHA256','normalSHA256','indexSHA256']},'retained':keep})
  if not keep:excluded.append({**r,'reason':'Whole hilar aggregate withheld to avoid overlapping display with five retained lobe-associated patches. Male aggregate triangles are exact unions of regional patches; female aggregates are near-coincident but not byte-exact. No tolerance-based equality or female exact deduplication is claimed.'});continue
  records.append(r);objects.append((r,p,n,f))
 assert len(objects)==(63 if sex=='female' else 65);assert len([r for r,*_ in objects if r['group']=='segment'])==20
 b=bytearray();views=[];accessors=[];meshes=[];nodes=[]
 def acc(a,component,kind,target,bounds=False):
  b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target});v={'bufferView':len(views)-1,'componentType':component,'count':len(a),'type':kind}
  if bounds:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
  accessors.append(v);return len(accessors)-1
 for r,p,n,f in objects:
  pos=acc(p,5126,'VEC3',34962,True);normal=acc(n,5126,'VEC3',34962);index=acc(f.reshape(-1),5125,'SCALAR',34963)
  meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pos,'NORMAL':normal},'indices':index,'material':0}]});nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':sex,'anatomy_role':r['role'],'source_file':filename,'source_node':r['sourceNode'],'source_name':r['sourceName'],'side':r['side'],'lobe':r['lobe'] or ''}})
 docout={'asset':{'version':'2.0','generator':'Human Atlas exact selected HRA respiratory importer '+VERSION},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.3,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(b)}],'bufferViews':views,'accessors':accessors}
 header=json.dumps(docout,separators=(',',':')).encode();header+=b' '*(-len(header)%4);payload=struct.pack('<III',0x46546c67,2,28+len(header)+len(b))+struct.pack('<II',len(header),0x4e4f534a)+header+struct.pack('<II',len(b),0x004e4942)+b
 file='assets/'+sex+'-lungs.glb';(OUT/file).write_bytes(payload);assets.append({'file':file,'bytes':len(payload),'sha256':H(payload),'objects':len(objects),'triangles':sum(r['triangles'] for r,*_ in objects),'source':'hra-lungs-'+sex,'bounds':[np.min([r['bounds'][0] for r,*_ in objects],0).tolist(),np.max([r['bounds'][1] for r,*_ in objects],0).tolist()]})
baseline=retained/'baseline-0.14-assets.json'
if not baseline.exists():write(baseline,{'release':'0.14.0','assets':json.loads((OUT/'data/assets.json').read_text())})
sources=[{'id':i['sourceId'],'title':'HRA · '+i['reference'].title()+' lung v1.2','url':i['doi'],'section':'6 May 2022 · pinned v1.3 release container','use':'Original source geometry/labels. CC BY 4.0. Selected derivatives keep source identity; upstream review is separate from Human Atlas approval.','license':'CC BY 4.0','accessed':'2026-10-21'} for i in inputs]+[
 {'id':'nhlbi-respiratory','title':'NHLBI · The Respiratory System','url':'https://www.nhlbi.nih.gov/health/lungs/respiratory-system','section':'Lobes, branching airways, alveoli and surfactant · 24 March 2022','use':'Original concise organ/airway facts. No media or passages copied. No universal segment or alveolar count is inferred.','accessed':'2026-10-21'},
 {'id':'nhlbi-gas-exchange','title':'NHLBI · What Breathing Does for the Body','url':'https://www.nhlbi.nih.gov/health/lungs/breathing-benefits','section':'Breathing in/out and gas exchange · updated 27 June 2025','use':'Air movement, gas-transfer directions and pulmonary blood return as separate concepts. No copyrighted NHLBI/Nucleus artwork or video copied.','accessed':'2026-10-21'},
 {'id':'mesh-air-blood','title':'NLM MeSH · Blood–Air Barrier','url':'https://www.ncbi.nlm.nih.gov/mesh/68015824','section':'D015824 · epithelial, basement-membrane and endothelial interface','use':'Supports original simplified barrier organisation; no measured thickness or universal fused-membrane detail is claimed.','accessed':'2026-10-21'},
 {'id':'mesh-lamellar','title':'NLM MeSH · Lamellar Bodies','url':'https://www.ncbi.nlm.nih.gov/mesh/2101086','section':'Type II pneumocyte surfactant-secretion context','use':'Original type II cell/surfactant explanation, without molecular or vesicle reconstruction.','accessed':'2026-10-21'},
 {'id':'mesh-alveolar-macrophage','title':'NLM MeSH · Alveolar Macrophages','url':'https://www.ncbi.nlm.nih.gov/mesh/68016676','section':'D016676 · pulmonary airspace phagocytes','use':'Macrophage as immune context, not an extra layer of the air–blood barrier.','accessed':'2026-10-21'},
 {'id':'travaglini-lung-atlas','title':'Travaglini et al. · A molecular cell atlas of the human lung','url':'https://doi.org/10.1038/s41586-020-2922-4','section':'Nature 587:619–625 (2020) · human AT1/AT2 and resident macrophages','use':'Primary human cell context, link-only. One schematic AT2 symbol is not a complete cell atlas or a registered HRA cell. No manuscript figure/prose copied.','accessed':'2026-10-21'},
 {'id':'fma-lung-conflicts','title':'FMA via EMBL-EBI OLS · Source respiratory identity checks','url':'https://www.ebi.ac.uk/ols4/ontologies/fma','section':'FMA7508/7380, 7416/7398 and 7399/7418','use':'Confirms bronchus/segment and branch-label differences. Does not independently approve mesh placement or supply corrected IDs.','accessed':'2026-10-21'}]
e={'version':VERSION,'accessed':'2026-10-21','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'upstreamCommit':PIN,'license':'CC BY 4.0','credit':'Kristen Browne and Heidi Schlehlein, HuBMAP CCF 3D Reference Object Library (2022); Visible Human data from US NLM. Exact creator/reviewer/citation fields remain in original metadata.','inputs':inputs,'assets':assets,'counts':{sex:{'objects':len([r for r in records if r['reference']==sex]),'vertices':sum(r['vertices'] for r in records if r['reference']==sex),'normals':sum(r['vertices'] for r in records if r['reference']==sex),'triangles':sum(r['triangles'] for r in records if r['reference']==sex),'groups':dict(Counter(r['group'] for r in records if r['reference']==sex))} for sex in pins},'excluded':excluded,'preservation':{'baseline':'sources/hra-lungs/'+baseline.name,'sha256':H(baseline.read_bytes()),'priorAssets':len(json.loads(baseline.read_text())['assets'])},'transformations':['All selected Float32 positions/normals retained byte for byte, respecting source byteStride. All selected ordered triangle values retained with UInt32 runtime indices, including the large female bronchial-cartilage mesh.','Original glTF metre coordinates and axes retained, without source/parent transforms. Only an active whole-scene display recentering. No registration, smoothing, repair, rescaling, welding, mirroring or new geometry.','Five lobe groups are source hierarchy scopes, not additional overlapping lobe meshes. Two whole hilar aggregates per reference are withheld in favour of five regional source patches. Female patches are not declared exact duplicates of the aggregates.','Source materials, vertex colours and UVs are replaced/omitted for plain teaching colours. Full original attributes and withheld source geometry remain in the original GLBs.'],'limitations':['Separate female and male Visible Human-derived references, not population norms, sex-comparison evidence or registration to the whole-body/heart references.','Each retains 20 source-named segment surfaces under five source lobe groups. This source-specific segmentation and its count are not a universal anatomy standard; some left segments are commonly grouped differently. No independent segment-to-airway registration is inferred from names.','Five lobe-associated hilar patches are region annotations, not additional tissue organs, vessels or functional air/blood connections. The original whole hilar aggregate meshes remain downloadable but are not displayed.','Male nodes 16, 84 and 85 have name/hierarchy versus label/concept conflicts. Nodes 37 and 63 have placeholder identity fields; node 37 also has a placeholder source_spatial_entity. The generic bronchus node 86 is not assigned an exact branch. All six retain qualified wording and cannot transfer selection automatically between references.','No alveoli, distal bronchiole tree, pulmonary vascular tree, pleural mechanics, diaphragm, cell geometry, calibrated tissue thickness, measured gas transfer, airflow or dynamic breathing is supplied.','Female embedded anatomical reference says VHFLungV1.1 while organ metadata says v1.2; the male embedded reference is unversioned. Original creator/reviewer/citation fields are retained. Source contributors are not appointed Human Atlas reviewers.','The original alveolar-interface concept diagram is separate from HRA. Cell shapes, counts, layer widths, arrows and colours are explanatory, without measured scale or a registered section. Ventilation, diffusion and perfusion remain separate processes.','No human microscopy figure is copied: the inspected human cell-atlas manuscript did not provide an explicit CC BY figure reuse basis, and NHLBI media have separate copyrights. Primary research is link-only.','Independent respiratory anatomy/histology/illustration and actual WebGL/Mac/iPad acceptance remain open. Browser text/SVG/fallback inspection, where recorded separately, does not approve 3D rendering or medical content.']}
e['browserInspectionRecord']='data/lungs-browser-check.json'
write(OUT/'data/lungs.json',records);write(OUT/'data/lungs-sources.json',sources);write(OUT/'data/lungs-evidence.json',e);write(retained/'source-primitives.json',catalogue);write(retained/'source-hierarchy.json',hierarchies)
(retained/'CREDIT.md').write_text('''# HRA respiratory references

HuBMAP CCF 3D Reference Object Library, 6 May 2022. Original metadata and GLBs
are retained with exact creator/citation/reviewer fields. Kristen Browne and
Heidi Schlehlein; overall library Browne, Schlehlein, Herr, Quardokus, Bueckle
and Börner. Created using US NLM Visible Human data. CC BY 4.0:
https://creativecommons.org/licenses/by/4.0/ . Repository commit
b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container; organ metadata v1.2.
Female embedded anatomical reference v1.1; male unversioned.

Human Atlas changes: select all objects except two whole hilar aggregates per
reference; retain five lobe-associated patches. Male aggregates are exact unions;
female aggregates are near-coincident, not byte-exact. No tolerance repair.
Every selected position, normal and ordered triangle is preserved. Runtime
indices use UInt32. Original materials, vertex colours/UVs are omitted for
teaching colours. Stable IDs and source-qualified labels added. No decimation,
registration, source movement, rescaling, mirroring, welding or inferred anatomy.

Male metadata conflicts/placeholders remain explicit. Lobe groups are scopes,
not additional meshes. All original/withheld geometry remains in the two source
GLBs. Upstream review does not approve this app. Original alveolar schematic and
short text: Human Atlas (2026), CC BY 4.0. No linked primary artwork is copied.
''')
for name,items,key in [('assets',assets,'file'),('sources',sources,'id')]:
 path=OUT/'data'/(name+'.json');old=json.loads(path.read_text());new={x[key] for x in items};write(path,[x for x in old if x[key] not in new]+items)
print(json.dumps({'assets':assets,'counts':e['counts'],'excludedObjects':len(excluded)},indent=2))
