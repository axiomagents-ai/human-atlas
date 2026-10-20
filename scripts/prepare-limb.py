"""Prepare a separate right-sided Open3DModel study from the pinned publisher web geometry.
Usage: python scripts/prepare-limb.py /absolute/directory-containing-lower-limb-glb.zip
The source is not registered onto any other Human Atlas reference.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,struct,sys,zipfile
import numpy as np
import DracoPy
from importlib.metadata import version
assert version("DracoPy")=="2.2.0", "Use the pinned offline decoder version"
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1]);VERSION='0.7.0'
H=lambda b:hashlib.sha256(b).hexdigest()
W=lambda p,x:p.write_text(json.dumps(x,indent=2)+'\n')
zip_path=SRC/'lower-limb-glb.zip';raw_zip=zip_path.read_bytes()
assert H(raw_zip)=='d989a6f076054ada639f597a0d21764e7e7b165a008f73493b5c803af826d7f0'
z=zipfile.ZipFile(zip_path);assert z.testzip() is None
# Stable IDs are editorial. Exact source names, including typographical errors,
# remain separately exposed; no FMA identifier is invented from a string match.
definitions=[
 ('femoral-nerve','Femoral_nerve.r','Femoral nerve','nerve','A major nerve associated with the lumbar plexus.'),
 ('obturator-nerve','Obturator_nerve.r','Obturator nerve','nerve','Selected source nerve in the pelvic and medial-thigh region.'),
 ('obturator-anterior','Obturator_nerve,_anterior_branch.r','Obturator nerve · anterior branch','nerve','Source-defined anterior branch; not the complete obturator nerve.'),
 ('obturator-posterior','Obturator_nerve,_posterior_branch.r','Obturator nerve · posterior branch','nerve','Source-defined posterior branch; not the complete obturator nerve.'),
 ('sciatic-nerve','Sciatic_nerve.r','Sciatic nerve','nerve','A major nerve passing through the gluteal and posterior-thigh regions.'),
 ('tibial-nerve','Tibial_nerve.r','Tibial nerve','nerve','One of the main divisions associated with the sciatic nerve.'),
 ('common-fibular-nerve','Common_fibular_nerve.r','Common fibular nerve','nerve','The other main sciatic division; also called the common peroneal nerve.'),
 ('lateral-femoral-cutaneous','Lateral_femoral_cuteneous_nerve.r','Lateral femoral cutaneous nerve','nerve','Source-defined cutaneous nerve object; no skin territory is mapped.'),
 ('posterior-femoral-cutaneous','Posterior_cutaneous_nerve_of_the_thigh.r','Posterior cutaneous nerve of the thigh','nerve','Source-defined cutaneous nerve object; no skin territory is mapped.'),
 ('saphenous-proximal','Saphenous_branch_of_Femoralis_nerve.r','Saphenous nerve · proximal source segment','nerve','Source segment associated with the saphenous branch of the femoral nerve.'),
 ('saphenous-cutaneous','Saphenous_nerve_(Medial_crural_cutaneous_branches).r','Saphenous nerve · medial crural cutaneous branches','nerve','A separately named source branch group, not another whole nerve.'),
 ('saphenous-infrapatellar','Infrapatellar_branch_of_Saphenous_nerve.r','Infrapatellar branch of saphenous nerve','nerve','The source supplies a named branch around the front of the knee.'),
 ('hip-bone','Hip_bone.r','Hip bone','bone','Pelvic context in this source reference.'),
 ('femur','Femur.r','Femur','bone','The complete supplied thigh-bone object.'),
 ('tibia','Tibia.r','Tibia','bone','Complete supplied tibial object, extending below knee framing.'),
 ('fibula','Fibula.r','Fibula','bone','Complete supplied fibular object, extending below knee framing.'),
 ('patella','Patella.r','Patella','bone','The kneecap in this reference.'),
 ('sartorius','Sartorius_muscle.r','Sartorius','muscle','Selected muscle context; no contraction or force model.'),
 ('rectus-femoris','Rectus_femoris.r','Rectus femoris','muscle','Selected muscle context; no contraction or force model.'),
 ('vastus-intermedius','Vastus_intermedius_muscle.r','Vastus intermedius','muscle','Selected deep anterior muscle context.'),
 ('adductor-magnus','Adductor_magnus.r','Adductor magnus','muscle','Selected medial-thigh context; no attachment footprints are measured.'),
 ('piriformis','Piriformis_muscle.r','Piriformis','muscle','Selected deep gluteal context. Nerve relationships can vary between people.'),
 ('gluteus-maximus','Gluteus_maximus_muscle.r','Gluteus maximus','muscle','Selected superficial gluteal context; hide it to inspect deeper objects.'),
 ('semitendinosus','Semitendinosus_muscle.r','Semitendinosus','muscle','Selected posterior-thigh muscle context.'),
 ('biceps-long-head','Long_head_of_biceps_femoris.r','Biceps femoris · long head','muscle','One source muscle-head object, not the complete biceps femoris muscle.'),
 ('femoral-artery','Femoral_artery.r','Femoral artery','vessel','Selected arterial context from this same Open3DModel reference.'),
 ('femoral-vein','Femoral_vein.r','Femoral vein','vessel','Selected venous context from this same Open3DModel reference.'),
 ('popliteal-artery','Popliteal_artery.r','Popliteal artery','vessel','Selected arterial context behind the knee.'),
 ('great-saphenous','Great_saphenous_vein.r','Great saphenous vein','vessel','Selected superficial venous context; its complete source extent is retained.'),
 ('acl','Anterior_cruciate_ligament.r','Anterior cruciate ligament','ligament','One of the two cruciate ligaments within the knee capsule.'),
 ('pcl','Posterior_cruciate_ligament.r','Posterior cruciate ligament','ligament','The second cruciate ligament, named for its tibial attachment region.'),
 ('fcl','Fibular_collateral_ligament.r','Fibular collateral ligament','ligament','The lateral collateral ligament linking femur and fibula.'),
 ('knee-capsule','Articular_capsule_of_knee_joint.r','Knee joint capsule','capsule','The source capsule is retained as one continuous object.'),
 ('medial-meniscus','Medial_meniscus.r','Medial meniscus · main source object','meniscus','A named meniscal object between femur and tibia. Separately labelled horn overlays are withheld.'),
 ('lateral-meniscus','Lateral_meniscus.r','Lateral meniscus · main source object','meniscus','The second named meniscal object. Separately labelled horn overlays are withheld.'),
 ('femoral-cartilage','Art_cart_of_femur_distal_end.r','Femoral articular cartilage · distal end','cartilage','Source-defined articular cartilage at the lower end of the femur.'),
 ('tibial-cartilage','Art_cart_of_tibia_proximal_end.r','Tibial articular cartilage · proximal end','cartilage','Source-defined articular cartilage at the upper end of the tibia.'),
 ('patellar-cartilage','Art_cart_of_patella.r','Patellar articular cartilage','cartilage','Source-defined articular cartilage associated with the patella.'),
]
assert len(definitions)==38
source_glb=z.read('lower-limb.glb');source_hash=H(source_glb)
json_length=struct.unpack_from('<I',source_glb,12)[0];source_doc=json.loads(source_glb[20:20+json_length]);binary_start=28+json_length
assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in source_doc['nodes'])
source_nodes={n['name']:(i,n) for i,n in enumerate(source_doc['nodes']) if 'mesh' in n}
catalogue=list(source_nodes);objects={};source_packets=[]
for key,obj_name,_,_,_ in definitions:
 name=obj_name.replace('_',' ');node_index,node=source_nodes[name]
 primitives=source_doc['meshes'][node['mesh']]['primitives'];assert len(primitives)==1
 primitive=primitives[0];assert primitive.get('mode',4)==4
 extension=primitive['extensions']['KHR_draco_mesh_compression'];view=source_doc['bufferViews'][extension['bufferView']]
 offset=binary_start+view.get('byteOffset',0);compressed=source_glb[offset:offset+view['byteLength']]
 mesh=DracoPy.decode(compressed);points=np.asarray(mesh.points,dtype='<f4');faces=np.asarray(mesh.faces,dtype='<u4');normals=np.asarray(mesh.normals,dtype='<f4')
 assert len(points)==source_doc['accessors'][primitive['attributes']['POSITION']]['count']
 assert len(faces)*3==source_doc['accessors'][primitive['indices']]['count']
 assert points.shape==normals.shape and np.isfinite(points).all() and np.isfinite(normals).all()
 objects[obj_name]={'name':name,'positions':points.tolist(),'faces':faces.tolist(),'normals':normals.tolist(),'node':node_index,'mesh':node['mesh'],'compressed':compressed}
 source_packets.append({'id':'open3d-'+key,'sourceName':name,'sourceNode':node_index,'sourceMesh':node['mesh'],'primitive':primitive,'compressedFile':key+'.drc','sha256':H(compressed)})
triangulated=objects
retained=OUT/'sources/open3d-limb';retained.mkdir(parents=True,exist_ok=True)
# Editable selected source geometry, retaining original polygons and coordinates.
# Normals/materials are omitted; both this packet and the derivative GLB use CC BY-SA 4.0.
original=['# Selected decoded Open3DModel web geometry. CC BY-SA 4.0; see CREDIT.md.'];offset=0
for _,name,_,_,_ in definitions:
 o=objects[name];original.append('o '+o['name'])
 original.extend('v '+' '.join(format(v,'.9g') for v in p) for p in o['positions'])
 original.extend('f '+' '.join(str(i+1+offset) for i in f) for f in o['faces']);offset+=len(o['positions'])
original=('\n'.join(original)+'\n').encode();(retained/'selected-source.obj').write_bytes(original)
records=[];binary=bytearray();views=[];accessors=[];nodes=[];meshes=[]
def acc(a,component,kind,target,bounds=False):
 binary.extend(b'\0'*(-len(binary)%4));start=len(binary);binary.extend(a.tobytes());views.append({'buffer':0,'byteOffset':start,'byteLength':a.nbytes,'target':target})
 x={'bufferView':len(views)-1,'componentType':component,'count':len(a),'type':kind}
 if bounds:x.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
 accessors.append(x);return len(accessors)-1
for key,name,label,group,summary in definitions:
 o=triangulated[name];p=np.asarray(o['positions'],dtype='<f4');f=np.asarray(o['faces'],dtype='<u4');faces=objects[name]['faces']
 assert len(p)>0 and len(f)>0 and np.isfinite(p).all() and f.max()<len(p)
 normal=np.asarray(o['normals'],dtype='<f4')
 polygons=b''.join(struct.pack('<I',len(face))+struct.pack('<'+'I'*len(face),*face) for face in faces)
 r={'id':'open3d-'+key,'name':label,'sourceName':o['name'],'sourceObject':o['name'],'sourceOBJName':name,'sourceNode':o['node'],'sourceMesh':o['mesh'],'group':group,'side':'right','reference':'open3d-lower-limb',
  'kind':'muscle head' if key=='biceps-long-head' else 'artery' if key in ['femoral-artery','popliteal-artery'] else 'vein' if group=='vessel' else group,
  'summary':summary,'synonyms':{'acl':['ACL'],'pcl':['PCL'],'fcl':['LCL','lateral collateral ligament'],'common-fibular-nerve':['common peroneal nerve'],'lateral-femoral-cutaneous':['LFCN']}.get(key,[]),
  'sources':['open3d-item','open3d-about','open3d-download']+(['pns','nerve-variation-2025'] if group=='nerve' else ['joint-anatomy'] if group in ['ligament','cartilage','meniscus','capsule'] else []),
  'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':VERSION,
  'representation':'remodelled anatomical teaching reconstruction','license':'CC BY-SA 4.0',
  'vertices':len(p),'sourcePolygons':len(faces),'triangles':len(f),'sourceFaceSizes':dict(Counter(len(face) for face in faces)),
  'bounds':[p.min(axis=0).tolist(),p.max(axis=0).tolist()],'positionSHA256':H(p.tobytes()),'indexSHA256':H(f.tobytes()),'normalSHA256':H(normal.tobytes()),'sourcePolygonsSHA256':H(polygons),
  'extentNote':'Complete supplied source object retained in place. Camera framing does not clip the object. This is a separate reference from BodyParts3D, HRA and BMFToolkit.'}
 if key=='lateral-femoral-cutaneous':r['labelNote']='The source spells cutaneous as cuteneous. The display spelling is corrected; the exact source name remains in Sources.'
 if key.startswith('saphenous'):r['labelNote']='Source-defined nerve segment or branch group. These selections are not counted as separate whole nerves.'
 if group=='meniscus':r['labelNote']='Separate source horn annotations are withheld pending interpretation; this is the main named source mesh.'
 if key=='knee-capsule':r['labelNote']='Named capsular ligament overlays, including the source medial-collateral label, are withheld; this object is not a claim of complete ligament coverage.'
 if key in ['acl','pcl']:r['compareId']='open3d-'+('pcl' if key=='acl' else 'acl')
 records.append(r)
 pa=acc(p,5126,'VEC3',34962,True);na=acc(normal.astype('<f4'),5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963)
 meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pa,'NORMAL':na},'indices':ia,'material':0}]})
 nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':group,'source_object':o['name'],'anatomy_kind':r['kind']}})
j={'asset':{'version':'2.0','generator':'Human Atlas source polygon importer '+VERSION},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,
 'materials':[{'pbrMetallicRoughness':{'baseColorFactor':[.72,.65,.48,1],'metallicFactor':0,'roughnessFactor':.72},'doubleSided':True}],
 'buffers':[{'byteLength':len(binary)}],'bufferViews':views,'accessors':accessors}
jb=json.dumps(j,separators=(',',':')).encode();jb+=b' '*(-len(jb)%4)
payload=struct.pack('<III',0x46546c67,2,28+len(jb)+len(binary))+struct.pack('<II',len(jb),0x4e4f534a)+jb+struct.pack('<II',len(binary),0x004e4942)+binary
assert len(payload)<25*1024*1024
(OUT/'assets/open3d-limb.glb').write_bytes(payload)
asset={'file':'assets/open3d-limb.glb','sha256':H(payload),'bytes':len(payload),'objects':len(records),'triangles':sum(r['triangles'] for r in records),'bounds':[np.min([r['bounds'][0] for r in records],axis=0).tolist(),np.max([r['bounds'][1] for r in records],axis=0).tolist()],'source':'open3d-lower-limb'}
W(OUT/'data/limb.json',records)
W(retained/'source-catalogue.json',{'archiveSHA256':H(raw_zip),'glbSHA256':source_hash,'sourceObjects':catalogue,'selectedSourceObjects':[objects[d[1]]['name'] for d in definitions]})
for packet in source_packets:(retained/packet['compressedFile']).write_bytes(objects[next(d[1] for d in definitions if 'open3d-'+d[0]==packet['id'])]['compressed'])
W(retained/'source-primitives.json',source_packets)
evidence={'version':VERSION,'accessed':'2026-10-20','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,
 'asset':asset,'source':'Open3DModel lower limb; provider page labels July 2025; byte-pinned download 20 October 2026','reference':'Separate right-sided adult teaching reconstruction; no bilateral mirroring or donor registration.',
 'license':'CC BY-SA 4.0','licenseURL':'https://creativecommons.org/licenses/by-sa/4.0/','credit':'Open3D project; Jan Kooloos (RadboudUMC), Eungyeol Lee (LUMC), Evie Vereecke (KU Leuven), Koos-Jaap van Zwieten (Hasselt University), et al.',
 'inputs':[{'file':'lower-limb-glb.zip','url':'https://caskanatomy.info/open3dmodelfiles/lower-limb/lower-limb-glb.zip','sha256':H(raw_zip),'bytes':len(raw_zip)},{'file':'lower-limb.glb','sha256':source_hash,'bytes':len(source_glb)}],
 'editableSubset':{'file':'sources/open3d-limb/selected-source.obj','sha256':H(original),'bytes':len(original),'license':'CC BY-SA 4.0'},
 'sourceObjectCount':len(catalogue),'decoder':'DracoPy 2.2.0 (offline only; no browser dependency)','counts':dict(Counter(r['group'] for r in records)),
 'transformations':['All decoded publisher glTF positions, normals and ordered triangles retained exactly, in glTF metres and source axes. No translation, scale, reflection, remeshing or object displacement.',
  'Offline DracoPy 2.2.0 decodes the publisher web geometry. The source web export already uses Draco quantization and differs in precision/topology from the higher-resolution OBJ export. No further simplification or compression is applied.',
  'Decoded source normals retained. Textures, UVs and source materials are omitted in the runtime derivative; plain teaching colours are applied. Source compressed geometry packets are retained without images. No textured GLB or GPL viewer is redistributed.',
  'Editorial stable IDs and corrected display spelling of one cuteneous label; exact source names remain available.'],
 'representationNotes':['Provider describes retopology and anatomical remodelling, including newly modelled limb nerves and vessels. This is an educational reconstruction rather than a raw donor segmentation.',
  'The provider normally mirrors unilateral source objects for bilateral display. Human Atlas displays only the original right side.',
  'Upstream anatomical contributors are credited for the source; none has reviewed or approved this app. The item page also retains a to-be-reviewed status.'],
 'withheld':['Medial_collatertal_ligament.r and other named capsular/region overlays are withheld; no complete MCL body is asserted.',
  'Separate anterior/posterior meniscal horn annotations are withheld pending interpretation.',
  'Other nerves, roots, plexuses, branches, muscles and joint structures in the full source are outside this bounded packet.'],
 'claimSources':[{'source':'pns','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/13-4-the-peripheral-nervous-system','location':'Nerve plexus discussion; Figure 13.24','scope':'Brief femoral/saphenous and sciatic/tibial/fibular context. No illustration or passage reproduced.'},
  {'source':'joint-anatomy','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/9-6-anatomy-of-selected-synovial-joints','location':'Knee joint; Figure 9.19','scope':'Brief names/relationships of selected cartilage, menisci, capsule and three ligament bodies; no mechanics simulated.'},
  {'source':'nerve-variation-2025','url':'https://link.springer.com/article/10.1186/s12891-025-08641-9','location':'Kegoye et al., 29 April 2025, Methods/Results','scope':'Primary cadaveric research documents variable nerve exit/branching/termination. No study frequencies or universal branching pattern adopted.'}],
 'limitations':['Twelve nerve/segment/branch selections are not twelve whole nerves or a complete nervous system. No innervation territory, nerve fibre, stimulation or conduction simulation.',
  'Knee ligament bodies include ACL, PCL and fibular collateral ligament. MCL/capsular overlays remain withheld; the joint requirement is not complete.',
  'Existing BodyParts3D thigh, HRA female knee, BMFToolkit and whole-body references remain separate and unchanged.',
  'Independent scientific review and supported browser/Mac/iPad acceptance remain open.']}
W(OUT/'data/limb-evidence.json',evidence)
print(json.dumps({'entries':len(records),'counts':evidence['counts'],'bytes':len(payload),'vertices':sum(r['vertices'] for r in records),'polygons':sum(r['sourcePolygons'] for r in records),'triangles':asset['triangles']}))
