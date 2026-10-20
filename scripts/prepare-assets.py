"""Build the audited prototype assets from downloaded source data.

Usage: python scripts/prepare-assets.py /absolute/research-directory
Source coordinates are retained within each reference body; two datasets are
never registered onto each other. Generated files are research derivatives.
"""
from pathlib import Path
import sys, json, csv, struct, zipfile, hashlib, io, re
import numpy as np
import trimesh

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1])
OUT = ROOT / 'dist'
for d in ['assets', 'data', 'sources']:
    (OUT / d).mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(open(SRC / 'partof_parts_list_e.txt'), delimiter='\t'))
names = {r['en']: r for r in rows}
elements = {}
for r in csv.DictReader(open(SRC / 'partof_element_parts.txt'), delimiter='\t'):
    elements.setdefault(r['concept id'], set()).add(r['element file id'])
isa = {}
side_elements = {'left':set(),'right':set()}
for r in csv.DictReader(open(SRC/'isa_element_parts.txt'), delimiter='\t'):
    isa.setdefault(r['concept id'],set()).add(r['element file id'])
    for side in side_elements:
        if side in r['name'].split():side_elements[side].add(r['element file id'])

refs = {
 'skull': ('The skull', '7-2-the-skull', 'Bones of the brain case; bones of the face'),
 'spine': ('The vertebral column', '7-3-the-vertebral-column', 'Cervical, thoracic and lumbar vertebrae; sacrum'),
 'thorax': ('The thoracic cage', '7-4-the-thoracic-cage', 'Sternum; ribs'),
 'shoulder': ('The pectoral girdle', '8-1-the-pectoral-girdle', 'Clavicle; scapula'),
 'arm': ('Bones of the upper limb', '8-2-bones-of-the-upper-limb', 'Humerus; radius and ulna; bones of the hand'),
 'pelvis': ('The pelvic girdle and pelvis', '8-3-the-pelvic-girdle-and-pelvis', 'Hip bone'),
 'leg': ('Bones of the lower limb', '8-4-bones-of-the-lower-limb', 'Femur; patella; tibia; fibula; bones of the foot'),
}
records = []
def add(id, label, source_name, region, ref, summary, synonyms=(), hra=None):
    source = names[source_name]
    records.append(dict(id=id, name=label, sourceName=source_name,
        sourceConcept=source['concept id'], region=region,
        layer='skin' if id=='skin' else 'skeleton',
        side='left' if id.startswith('left-') else 'right' if id.startswith('right-') else 'midline / grouped',
        synonyms=list(synonyms), summary=summary, reference=ref, hraNames=hra or [],
        reviewStatus='draft', expertReviewer=None, expertReviewedAt=None,
        contentVersion='0.1.0', representation='reconstructed', scale='gross anatomy',
        scientificStatus='Source-linked draft; Human Atlas review pending',
        learningObjective='Locate and identify '+label.lower()+'.',
        relationships=[{'type':'part_of', 'target':'body'}],
        available={'male':False,'female':False}))

add('skin','Skin surface','skin','Whole body','hra','The external body surface is shown. Microscopic skin layers are not included.', ['body surface','integument'],['VH_F_skin'])
single = [
 ('frontal','Frontal bone','frontal bone','Forms the forehead and part of the roof of each eye socket.'),
 ('occipital','Occipital bone','occipital bone','Forms the back and part of the base of the skull.'),
 ('sphenoid','Sphenoid bone','sphenoid bone','A central bone of the skull base that also contributes to the eye sockets.'),
 ('ethmoid','Ethmoid bone','ethmoid','Contributes to the nasal cavity and the medial walls of the eye sockets.'),
 ('mandible','Mandible','mandible','The lower jaw; its joints with the temporal bones allow jaw movement.'),
 ('hyoid','Hyoid bone','hyoid bone','A bone in the neck that supports the tongue through muscle attachments.')]
for id,label,s,desc in single:
    add(id,label,s,'Head & neck','skull',desc, ['lower jaw'] if id=='mandible' else [])
for bone,desc,syn in [
 ('parietal','Forms part of the upper side and roof of the skull.',[]),
 ('temporal','Contributes to the side and base of the skull.',[]),
 ('maxilla','Forms the upper jaw and contributes to the hard palate.',['upper jaw']),
 ('zygomatic','Forms the prominence of the cheek and part of the eye socket.',['cheekbone']),
 ('nasal','A small bone contributing to the bridge of the nose.',[])]:
    for side in ['left','right']:
        source=side+' '+bone+(' bone' if bone!='maxilla' else '')
        add(side+'-'+bone,side.title()+' '+bone+(' bone' if bone!='maxilla' else ''),source,'Head & neck','skull',desc,syn)
add('atlas','Atlas · C1','atlas','Spine','spine','The first cervical vertebra supports the skull.', ['C1','first cervical vertebra'],['VH_F_cervical_vertebra_1'])
add('axis','Axis · C2','axis','Spine','spine','The second cervical vertebra has the dens, a pivot for head rotation.', ['C2','second cervical vertebra'],['VH_F_cervical_vertebra_2'])
add('cervical','Cervical vertebrae · C3–C7','set of cervical vertebrae','Spine','spine','These five vertebrae form the rest of the cervical spine below C1 and C2.', ['neck','cervical spine'],['VH_F_cervical_vertebra_'+str(i) for i in range(3,8)])
add('thoracic','Thoracic vertebrae · T1–T12','set of thoracic vertebrae','Spine','spine','The twelve thoracic vertebrae articulate with the ribs.', ['thoracic spine','T1','T12'],['VH_F_thoracic_vertebra_'+str(i) for i in range(1,13)])
add('lumbar','Lumbar vertebrae','set of lumbar vertebrae','Spine','spine','Usually five vertebrae form the lumbar region of the lower back.', ['lower back','L1','L5'],['VH_F_lumbar_vertebra_'+str(i) for i in range(1,7)])
add('sacrum','Sacrum','sacrum','Pelvis','spine','The sacrum forms the posterior part of the bony pelvis.',[],['VH_F_sacrum'])
add('sternum','Sternum','sternum','Thorax','thorax','The breastbone forms the front midline of the thoracic cage.',['breastbone'])
for side in ['left','right']:
    add(side+'-ribs',side.title()+' ribs',side+' side of rib cage','Thorax','thorax','Twelve ribs on each side contribute to the thoracic cage.',['rib cage'])
    add(side+'-clavicle',side.title()+' clavicle',side+' clavicle','Shoulder','shoulder','The collarbone joins the sternum to the scapula.',['collarbone'])
    add(side+'-scapula',side.title()+' scapula',side+' scapula','Shoulder','shoulder','The shoulder blade articulates with the humerus and clavicle.',['shoulder blade'])
    for bone,desc,syn in [
      ('humerus','The bone of the upper arm, between the shoulder and elbow.',['upper arm']),
      ('radius','The forearm bone on the thumb side in anatomical position.',['forearm']),
      ('ulna','The forearm bone on the little-finger side in anatomical position.',['forearm'])]:
        add(side+'-'+bone,side.title()+' '+bone,side+' '+bone,'Upper limb','arm',desc,syn)
    add(side+'-hand',side.title()+' hand bones','skeleton of '+side+' hand proper','Upper limb','arm','The hand contains carpals, metacarpals and phalanges. This entry groups them.',['wrist','fingers','carpals','metacarpals','phalanges'])
    add(side+'-hip',side.title()+' hip bone',side+' hip bone','Pelvis','pelvis','The ilium, ischium and pubis unite to form each adult hip bone.',['pelvis','os coxae'],['VH_F_'+b+'_compact_bone_'+side[0].upper() for b in ['ilium','ischium','pubis']])
    for bone,desc,syn in [
      ('femur','The thigh bone connects the hip to the knee.',['thigh bone']),
      ('patella','The kneecap is embedded in the quadriceps tendon.',['kneecap']),
      ('tibia','The larger, medial bone of the leg between the knee and ankle.',['shin bone']),
      ('fibula','The slender, lateral bone of the leg.',['leg'])]:
        # HRA knee snippets are deliberately NOT mapped as complete long bones.
        hra=['VH_F_patella_'+side[0].upper()] if bone=='patella' else []
        add(side+'-'+bone,side.title()+' '+bone,side+' '+bone,'Lower limb','leg',desc,syn,hra)
    add(side+'-foot',side.title()+' foot bones',side+' foot proper','Lower limb','leg','The foot contains tarsals, metatarsals and phalanges. This entry groups them.',['ankle','toes','tarsals','metatarsals'])
assert len(records)==50, len(records)

archive=zipfile.ZipFile(SRC/'partof_BP3D_4.0_obj_99.zip')
obj_files={Path(n).stem:n for n in archive.namelist() if n.endswith('.obj')}
print('BP3D zip objects',len(obj_files),'sample',list(obj_files)[:5],flush=True)
# PART-OF traversal also includes contained soft tissue and is not a bone list.
# Use the explicit IS-A bone-organ class, then exact per-bone mappings.
skeletal=isa['FMA5018'] | elements[names['sternum']['concept id']]
cache={}
def get_obj(fid):
    if fid not in cache:
        # BodyParts3D uses millimetres and a superior Z axis. Map to metres/Y-up.
        m=trimesh.load(io.BytesIO(archive.read(obj_files[fid])),file_type='obj',force='mesh',process=False)
        m.vertices=np.array(m.vertices)[:,[0,2,1]] * [0.001,0.001,-0.001]
        cache[fid]=m
    return cache[fid].copy()

stats=[]
optimization=[]
def export_scene(label, mesh_dict, source):
    scene=trimesh.Scene()
    count=0
    for key,m in mesh_dict.items():
        original=len(m.faces)
        target = 60000 if label=='male-skin' else max(1000,round(original*.33)) if label in ['male-skeleton','female-skeleton'] else max(1500,round(original*.4)) if label=='eye-sample' else original
        before=m.bounds.copy()
        if original>target: m=m.simplify_quadric_decimation(face_count=target)
        optimization.append({'asset':label,'structure':key,'originalTriangles':original,'exportedTriangles':len(m.faces),'boundsChangeMetres':float(np.max(np.abs(before-m.bounds)))})
        m.metadata={'structure_id':key,'representation':'reconstructed','review_status':'draft'}
        scene.add_geometry(m,geom_name=key,node_name=key)
        count+=len(m.faces)
    b=scene.export(file_type='glb', include_normals=True)
    path=OUT/'assets'/(label+'.glb');path.write_bytes(b)
    stats.append({'file':'assets/'+path.name,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b),'triangles':count,'objects':len(mesh_dict),'bounds':scene.bounds.tolist(),'source':source})
    print(label,len(b),'bytes',count,'triangles',scene.bounds.tolist(),flush=True)
    return scene

male_bones={};used=set()
for r in records:
    parts=(elements if r['id']=='skin' else isa).get(r['sourceConcept'],set()).copy()
    if r['id']=='cervical':
        parts=set().union(*(isa[names[n+' cervical vertebra']['concept id']] for n in ['third','fourth','fifth','sixth','seventh']))
    if r['id'] in ['thoracic','lumbar']:
        ordinals=['first','second','third','fourth','fifth','sixth','seventh','eighth','ninth','tenth','eleventh','twelfth']
        parts=set().union(*(isa[names[n+' '+r['id']+' vertebra']['concept id']] for n in ordinals[:12 if r['id']=='thoracic' else 5]))
    if r['id'].endswith('-ribs'):parts=isa['FMA7574'] & side_elements[r['side']]
    if r['id'].endswith('-hand'):parts=(isa['FMA23889']|isa['FMA9612']|isa['FMA23914']) & side_elements[r['side']]
    if r['id'].endswith('-foot'):parts=(isa['FMA24491']|isa['FMA24492']|isa['FMA24493']) & side_elements[r['side']]
    if r['id']=='sternum':parts=elements[r['sourceConcept']].copy()
    if r['layer']=='skeleton':
        parts &= skeletal
    missing=parts-set(obj_files)
    if missing: raise ValueError((r['id'],'Missing source mesh',missing))
    if not parts: raise ValueError((r['id'],'Empty mesh set'))
    if r['layer']=='skeleton' and used&parts:raise ValueError((r['id'],'Duplicate geometry',used&parts))
    m=trimesh.util.concatenate([get_obj(f) for f in sorted(parts)])
    r['maleSourceMeshes']=sorted(parts)
    r['available']['male']=True
    if r['id']=='skin':
        export_scene('male-skin',{'skin':m},'bodyparts3d-4.0')
    else:
        used|=parts;male_bones[r['id']]=m
remaining=(skeletal-used)&set(obj_files)
if remaining:
    male_bones['context-skeleton']=trimesh.util.concatenate([get_obj(f) for f in sorted(remaining)])
    print('Unmapped skeletal context',len(remaining),flush=True)
export_scene('male-skeleton',male_bones,'bodyparts3d-4.0')

def read_glb(path):
    b=path.read_bytes();n=struct.unpack_from('<I',b,12)[0];j=json.loads(b[20:20+n]);binary=b[28+n:]
    def accessor(index):
        a=j['accessors'][index];v=j['bufferViews'][a['bufferView']]
        typ={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']]
        k={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']]
        stride=v.get('byteStride',np.dtype(typ).itemsize*k)
        return np.ndarray((a['count'],k),dtype=typ,buffer=binary,
            offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(stride,np.dtype(typ).itemsize)).copy()
    meshes={}
    for node in j['nodes']:
        if 'mesh' not in node:continue
        assert not any(k in node for k in ['translation','rotation','scale','matrix']),node['name']
        group=[]
        for p in j['meshes'][node['mesh']]['primitives']:
            group.append(trimesh.Trimesh(vertices=accessor(p['attributes']['POSITION']),faces=accessor(p['indices']).reshape(-1,3),process=False))
        meshes[node['name']]=trimesh.util.concatenate(group)
    return meshes,j

female,fj=read_glb(SRC/'3d-vh-f-united.glb')
# Recompute normals, strip source vertex colour and simplify only the overview
# surface. Bone samples retain their source triangles and common coordinates.
fm=female['VH_F_skin'];original_faces=len(fm.faces)
if original_faces>65000: fm=fm.simplify_quadric_decimation(face_count=65000)
export_scene('female-skin',{'skin':fm},'hra-female-united-release-1.3')
female_bones={}
for r in records:
    if r['id']=='skin':r['available']['female']=True;continue
    if not r['hraNames']:continue
    assert all(n in female for n in r['hraNames']),r
    female_bones[r['id']]=trimesh.util.concatenate([female[n] for n in r['hraNames']])
    r['available']['female']=True
    r['femaleSourceMeshes']=r['hraNames']
    if r['id']=='lumbar':
        r['femaleNote']='This source contains six objects named lumbar vertebrae. Treat this as source-specific anatomy and numbering pending expert review; it is not the usual five-vertebra teaching reference.'
export_scene('female-skeleton',female_bones,'hra-female-united-release-1.3')

# An isolated eye sample tests object selection and clipping; no fabricated cells.
eye_names=[n for n in female if any(s in n.lower() for s in ['cornea_l','sclera_l','lens_l','retina_l','iris_l','choroid_l','ciliary_body_l'])]
print('Eye candidates',eye_names,flush=True)
eye_data=[];eye_meshes={}
for n in eye_names:
    label=n.replace('VH_F_','').removesuffix('_L').replace('_',' ')
    id='eye-'+label.replace(' ','-')
    eye_meshes[id]=female[n]
    eye_data.append({'id':id,'name':label.capitalize(),'sourceMesh':n,'reviewStatus':'draft','expertReviewer':None})
if eye_meshes:export_scene('eye-sample',eye_meshes,'hra-female-united-release-1.3')

for r in records:r.pop('hraNames',None)
(OUT/'data/structures.json').write_text(json.dumps(records,indent=2)+'\n')
(OUT/'data/eye.json').write_text(json.dumps(eye_data,indent=2)+'\n')
(OUT/'data/assets.json').write_text(json.dumps(stats,indent=2)+'\n')
(OUT/'data/optimization.json').write_text(json.dumps(optimization,indent=2)+'\n')
sources=[{'id':k,'title':'OpenStax · '+v[0],'url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/'+v[1],'section':v[2], 'use':'Factual cross-reference; no source images or passages reproduced','accessed':'2026-10-20'} for k,v in refs.items()]
sources += [
 {'id':'bodyparts3d','title':'BodyParts3D 4.0 · DBCLS','url':'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html','section':'Official licence, updated 27 February 2025','license':'CC BY 4.0','use':'Reconstructed adult male reference meshes and structure mappings','accessed':'2026-10-20'},
 {'id':'hra','title':'Human Reference Atlas · 3D reference library','url':'https://humanatlas.io/3d-reference-library','section':'Female united model, release v1.3; 15 December 2022','license':'CC BY 4.0','use':'Reconstructed female surface, selected skeletal regions and isolated left-eye sample','accessed':'2026-10-20'},
 {'id':'nei','title':'National Eye Institute · How the eyes work','url':'https://www.nei.nih.gov/eye-health-information/healthy-vision/how-eyes-work','section':'Retina, photoreceptors and visual signals','use':'Eye pilot pathway evidence','accessed':'2026-10-20'}
]
(OUT/'data/sources.json').write_text(json.dumps(sources,indent=2)+'\n')
for path in SRC.glob('*.md'):
    (OUT/'sources'/path.name).write_bytes(path.read_bytes())
downloads=json.loads((SRC/'downloads.json').read_text())
isa_path=SRC/'isa_element_parts.txt'
downloads.append({'url':'https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/isa_element_parts.txt','bytes':isa_path.stat().st_size,'sha256':hashlib.sha256(isa_path.read_bytes()).hexdigest()})
(OUT/'data/provenance.json').write_text(json.dumps({
 'accessed':'2026-10-20','release':'0.1.0','upstreamCommit':json.loads((SRC/'ccf-tree.json').read_text())['sha'],
 'downloads':[{k:v for k,v in x.items() if k!='path'} for x in downloads if not x.get('error')],
 'transformations':{'male':'Millimetres to metres; (x,y,z) → (x,z,-y), uniform rigid coordinate conversion. Explicit source bone mappings and side labels. Overview meshes simplified; per-object triangle and bounds changes are recorded in optimization.json. Recomputed vertex normals; neutral display materials.',
 'female':f'Original GLB metre coordinates retained. Surface simplified from {original_faces} to {len(fm.faces)} triangles. Bone samples simplified for overview with recorded per-object changes; materials and normals changed. No male-to-female rescaling.',
 'eye':'Selected left-eye meshes retain common source coordinates and are simplified for a geometry pilot. Isolated display and illustrative clipping are presentation operations, not tissue imaging.'},
 'projectReview':{'state':'draft','reviewer':None,'reviewedAt':None},
    'limitations':['No medical expert has approved these browser derivatives or content packets.','Fifty entries include groups of bones; this is not a count of individual bones.','Female skeleton coverage is partial. Knee long-bone fragments are excluded from whole-bone selections.','Female source has six labelled lumbar vertebra objects; numbering and variation need review.','BodyParts3D overview uses the upstream 99-percent-reduction mesh release; fine landmarks are not an acceptance target.','Four foot sesamoid meshes in the IS-A inventory are absent from the downloaded PART-OF mesh archive and are not shown.','Skeletal meshes were selected by the IS-A bone-organ class, not broad PART-OF containment, which also includes soft tissue.','Upstream OBJ headers retain an older CC BY-SA 2.1 Japan notice; the current official database licence page supersedes the notice with CC BY 4.0. Both observations are recorded.','Two different reference datasets are never overlaid onto each other.','Male HRA set was inspected but is not shipped because BodyParts3D provides a consistent male skin/skeleton pair.','No molecular or tissue scene is released in 0.1.0.']
},indent=2)+'\n')
print('Prepared',len(records),'candidate structures; female available',sum(r['available']['female'] for r in records),flush=True)
