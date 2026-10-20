"""Import a bounded right-thigh scene from the pinned BodyParts3D IS-A archive.

Usage: python scripts/prepare-thigh.py /absolute/source-directory
The source directory contains isa_BP3D_4.0_obj_99.zip. Metadata is already
retained in dist/sources/bp3d-detail. No existing importer is rerun.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv, hashlib, json, struct, sys, zipfile
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
SRC = Path(sys.argv[1])
VERSION = '0.6.0'
sha = lambda b: hashlib.sha256(b).hexdigest()
write = lambda p, x: p.write_text(json.dumps(x, indent=2) + '\n')
archive_path = SRC / 'isa_BP3D_4.0_obj_99.zip'
archive_hash = sha(archive_path.read_bytes())
assert archive_hash == '40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e', 'Unrecognised source archive'
archive = zipfile.ZipFile(archive_path)
assert archive.testzip() is None
paths = {Path(n).stem: n for n in archive.namelist() if n.endswith('.obj')}
isa, names = defaultdict(set), {}
metadata = OUT / 'sources/bp3d-detail/isa_element_parts.txt'
assert sha(metadata.read_bytes()) == 'ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761'
for r in csv.DictReader(metadata.open(), delimiter='\t'):
    isa[r['concept id']].add(r['element file id'])
    names[r['concept id']] = r['name']

# These are teaching groups, not reconstructed fascial compartments.
definitions = [
    ('FMA38928','right rectus femoris','anterior','Helps straighten the knee and flex the hip.','quadriceps RF'),
    ('FMA38930','right vastus lateralis','anterior','Lateral quadriceps muscle that helps straighten the knee.','quadriceps VL'),
    ('FMA38932','right vastus medialis','anterior','Medial quadriceps muscle that helps straighten the knee.','quadriceps VM'),
    ('FMA38934','right vastus intermedius','anterior','Quadriceps muscle deep to rectus femoris; helps straighten the knee.','quadriceps VI'),
    ('FMA22354','right sartorius','anterior','Crosses the front of the thigh; contributes to hip and knee flexion.','tailor muscle'),
    ('FMA22450','right pectineus','medial','Proximal thigh muscle that helps adduct and flex the hip.',''),
    ('FMA22452','right adductor brevis','medial','A short muscle of the medial thigh that helps adduct the hip.',''),
    ('FMA22456','right adductor longus','medial','Medial thigh muscle that helps adduct and flex the hip.',''),
    ('FMA22459','right adductor magnus','medial','Large medial thigh muscle; this source supplies one named object.',''),
    ('FMA43883','right gracilis','medial','Helps adduct the hip and bend the knee.',''),
    ('FMA22358','right semitendinosus','posterior','Posterior thigh muscle that helps extend the hip and bend the knee.','hamstring ST'),
    ('FMA22448','right semimembranosus','posterior','Posterior thigh muscle that helps extend the hip and bend the knee.','hamstring SM'),
    ('FMA45888','long head of right biceps femoris','posterior','The long head crosses both hip and knee.','hamstring BFlh'),
    ('FMA45891','short head of right biceps femoris','posterior','The short head crosses the knee but not the hip.','biceps BFsh'),
]
bone_records = json.loads((OUT / 'data/male-bones.json').read_text())
for cid in ['FMA16586','FMA24474','FMA24486','FMA24477','FMA24480']:
    r = next(r for r in bone_records if r['sourceConcept'] == cid)
    definitions.append((cid, r['sourceName'], 'bone', 'Skeletal context from the same BodyParts3D reference. The complete supplied bone geometry is retained.', r['overviewId']))
# Selected regional vessels and adjacent proximal/distal context. Exact source
# objects are retained whole, even where their extents exceed the thigh.
vessel_definitions = [
    ('FMA18806','right external iliac artery','artery','Proximal continuation into the femoral artery.','external iliac artery'),
    ('FMA70249','right femoral artery','artery','Main arterial route through the thigh; continues as the popliteal artery.','femoral artery'),
    ('FMA20801','right lateral circumflex femoral artery','artery','A selected branch supplying the lateral thigh.','lateral circumflex femoral artery LCFA'),
    ('FMA21422','descending branch of right lateral circumflex femoral artery','artery','A source-defined branch of the lateral circumflex femoral artery.','descending lateral circumflex branch'),
    ('FMA77380','right popliteal artery','artery','Arterial continuation behind the knee.','popliteal artery'),
    ('FMA18885','right external iliac vein','vein','Receives blood returning through the femoral vein.','external iliac vein'),
    ('FMA21188','right femoral vein','vein','Deep venous route through the thigh.','femoral vein'),
    ('FMA51042','right deep femoral vein','vein','Drains deeper thigh tissues into the femoral vein.','deep femoral vein profunda femoris vein'),
    ('FMA44920','right lateral circumflex femoral vein','vein','Source-named venous object around the proximal femur.','lateral circumflex femoral vein'),
    ('FMA44918','right medial circumflex femoral vein','vein','Source-named venous object around the proximal femur.','medial circumflex femoral vein'),
    ('FMA21379','right great saphenous vein','vein','Superficial venous route along the medial lower limb into the femoral vein.','great saphenous vein long saphenous GSV'),
    ('FMA44328','right popliteal vein','vein','Deep vein behind the knee, continuing into the femoral vein.','popliteal vein'),
]
definitions.extend(vessel_definitions)
assert len(definitions) == 31
# These are textbook relationships for navigation, not a measured watertight
# vascular graph or evidence that source surfaces meet at a precise ostium.
route_links = {
    'FMA18806':[('FMA70249','Continues as','continues_as')],
    'FMA70249':[('FMA77380','Continues as','continues_as')],
    'FMA20801':[('FMA21422','Selected branch','has_branch')],
    'FMA21422':[('FMA20801','Branch of','branch_of')],
    'FMA44328':[('FMA21188','Returns through','drains_to')],
    'FMA21188':[('FMA18885','Continues as','continues_as')],
    'FMA51042':[('FMA21188','Drains into','drains_to')],
    'FMA21379':[('FMA21188','Drains into','drains_to')],
}

retained = OUT / 'sources/bp3d-thigh'
retained.mkdir(exist_ok=True)
records, geometry, used = [], [], set()
for cid, expected_name, group, summary, synonyms in definitions:
    assert names[cid] == expected_name, (cid, names[cid], expected_name)
    ids = isa[cid]
    assert len(ids) == 1 and ids <= paths.keys(), ('Exact singleton geometry required', cid, ids)
    fid = next(iter(ids))
    assert fid not in used
    used.add(fid)
    # This ontology treats the classic quadriceps components as zones of the
    # quadriceps organ and the biceps heads as parts, not as muscle organs.
    source_class = 'FMA50720' if group == 'artery' else 'FMA50723' if group == 'vein' else 'FMA5018' if group == 'bone' else 'FMA85453' if cid in ['FMA45888','FMA45891'] else 'FMA22429' if cid in ['FMA38928','FMA38930','FMA38932','FMA38934'] else 'FMA5022'
    assert fid in isa[source_class], ('Exact anatomical class membership', cid, source_class)
    raw = archive.read(paths[fid])
    assert '# File ID : ' + fid in raw.decode()
    (retained / (fid + '.obj')).write_bytes(raw)
    vertices, faces = [], []
    for line in raw.decode().splitlines():
        if line.startswith('v '):
            vertices.append([float(x) for x in line.split()[1:]])
        elif line.startswith('f '):
            values = line.split()[1:]
            assert len(values) == 3
            faces.append([int(x.split('/')[0]) - 1 for x in values])
    v = np.asarray(vertices, dtype=np.float64)
    f = np.asarray(faces, dtype='<u4')
    assert v.shape[1] == 3 and np.isfinite(v).all() and f.max() < len(v)
    p = (v[:, [0,2,1]] * [0.001,0.001,-0.001]).astype('<f4')
    record = {'id':'thigh-'+cid.lower(), 'name':expected_name[0].upper()+expected_name[1:],
        'sourceName':expected_name,'sourceConcept':cid,'sourceMeshes':[fid],
        'sourceSHA256':sha(raw),'group':group,'side':'right','sourceClass':source_class,'sourceClassName':names[source_class],
        'kind':group if group in ['artery','vein'] else 'bone' if group=='bone' else 'muscle head' if cid in ['FMA45888','FMA45891'] else 'muscle',
        'summary':summary,'synonyms':synonyms.split(),
        'sources':['bodyparts3d','bp3d-construction'] + (['vessel-pathways','vascular-variation','vascular-variation-2025'] if group in ['artery','vein'] else [] if group=='bone' else ['thigh-text'] if group!='posterior' else ['hamstring-anatomy']),
        'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':VERSION,
        'representation':'source-derived anatomical reconstruction','vertices':len(p),'triangles':len(f),
        'bounds':[p.min(axis=0).tolist(),p.max(axis=0).tolist()],
        'positionSHA256':sha(p.tobytes()),'indexSHA256':sha(f.tobytes())}
    if group == 'bone':
        original = next(r for r in bone_records if r['sourceConcept']==cid)
        # Prevent quietly combining different revisions of the reference.
        assert record['positionSHA256'] == original['positionSHA256']
        assert record['indexSHA256'] == original['indexSHA256']
        record['overviewId'] = original['overviewId']
        record['boneId'] = original['id']
    if group in ['artery','vein']:
        record['extentNote'] = ('Complete supplied source object; Fit all includes its entire extent. The thigh framing is a camera view and does not cut geometry.')
        if cid == 'FMA21379':
            record['extentNote'] = 'The complete supplied great saphenous object extends below the thigh. Use Fit all to inspect its full source extent; no clipping or artificial join is applied.'
        elif cid in ['FMA18806','FMA18885']:
            record['extentNote'] = 'Proximal pelvic context; the complete source object is retained above the thigh.'
        elif cid in ['FMA77380','FMA44328']:
            record['extentNote'] = 'Distal context behind the knee; the complete source object is retained.'
        record['routeLinks'] = [{'target':'thigh-'+target.lower(),'label':label,'relationship':rel,'sources':['bodyparts3d'] if cid in ['FMA20801','FMA21422'] else ['vessel-pathways']} for target,label,rel in route_links.get(cid,[])]
        record['representationNote'] = 'Surface reconstruction with teaching colours. No lumen, valves, vessel-wall layers or blood flow are resolved.'
    records.append(record)
    geometry.append((record,p,f))

binary, views, accessors, nodes, meshes = bytearray(), [], [], [], []
def accessor(a, component, kind, target, bounds=False):
    binary.extend(b'\0' * (-len(binary)%4))
    offset=len(binary); binary.extend(a.tobytes())
    views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target})
    acc={'bufferView':len(views)-1,'componentType':component,'count':len(a),'type':kind}
    if bounds:acc.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
    accessors.append(acc);return len(accessors)-1
for r,p,f in geometry:
    normal=np.zeros(p.shape,dtype=np.float64);tri=p[f]
    face=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    for k in range(3):np.add.at(normal,f[:,k],face)
    normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30)
    pos=accessor(p,5126,'VEC3',34962,True)
    nor=accessor(normal.astype('<f4'),5126,'VEC3',34962)
    idx=accessor(f.reshape(-1),5125,'SCALAR',34963)
    meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pos,'NORMAL':nor},'indices':idx,'material':0}]})
    nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'source_concept':r['sourceConcept']}})
doc={'asset':{'version':'2.0','generator':'Human Atlas exact source thigh importer '+VERSION},'scene':0,
    'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,
    'materials':[{'pbrMetallicRoughness':{'baseColorFactor':[.64,.30,.24,1],'metallicFactor':0,'roughnessFactor':.72},'doubleSided':True}],
    'buffers':[{'byteLength':len(binary)}],'bufferViews':views,'accessors':accessors}
header=json.dumps(doc,separators=(',',':')).encode();header+=b' '*(-len(header)%4)
payload=struct.pack('<III',0x46546c67,2,28+len(header)+len(binary))+struct.pack('<II',len(header),0x4e4f534a)+header+struct.pack('<II',len(binary),0x004e4942)+binary
assert len(payload)<25*1024*1024
(OUT/'assets/male-thigh.glb').write_bytes(payload)
asset={'file':'assets/male-thigh.glb','sha256':sha(payload),'bytes':len(payload),'triangles':sum(r['triangles'] for r in records),
    'objects':len(records),'bounds':[np.min([r['bounds'][0] for r in records],axis=0).tolist(),np.max([r['bounds'][1] for r in records],axis=0).tolist()],'source':'bodyparts3d-4.0-isa'}
write(OUT/'data/thigh.json',records)
evidence={'version':VERSION,'accessed':'2026-10-20','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,
    'asset':asset,'reference':'BodyParts3D 4.0 adult male; upstream 99% polygon-reduction IS-A release',
    'license':'CC BY 4.0','licenseURL':'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html',
    'credit':'BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International',
    'legacyNotice':'Original OBJ comments retain the older CC BY-SA 2.1 Japan notice; current official licence updated 27 February 2025 states CC BY 4.0.',
    'inputs':[{'file':archive_path.name,'url':'https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/'+archive_path.name,'sha256':archive_hash,'bytes':archive_path.stat().st_size},
        {'file':'sources/bp3d-detail/isa_element_parts.txt','sha256':sha(metadata.read_bytes())}],
    'counts':dict(Counter(r['group'] for r in records)),
    'identity':'Exact IS-A singleton concept/name/file mappings. The source classifies four quadriceps components as zones of quadriceps (FMA22429), two biceps heads as heads of muscle organ (FMA85453), other selected muscles as muscle organs (FMA5022), and context bones as bone organs (FMA5018). These classes are independently checked. Biceps heads remain parts of one named muscle. Added vessel objects require exact artery (FMA50720) or vein (FMA50723) membership; classification does not imply branching.',
    'transformations':['(x,y,z) millimetres becomes (x,z,-y)/1000 metres, identical to the existing male skeleton.',
        'All source vertices and ordered triangles retained. Float32 coordinates and recalculated shading normals.',
        'New IDs, GLB packaging and editorial group colours. Display recentres the whole scene only.',
        'No added tendon boundaries, fascicles, attachment points, vessel joins, displacement, remeshing, rescaling between objects or motion.'],
    'crossReference':'All nineteen earlier muscle/head and bone payloads retain their original source positions and triangle order. All five bone payloads are byte-identical to their existing individual-skeleton counterparts after coordinate conversion.',
    'sourceContext':'The primary construction paper describes an MRI-based model supplemented and edited with anatomical references. This is not a raw scan or a universal normal body.',
    'vesselCoverage':{
        'includedConcepts':[r[0] for r in vessel_definitions],
        'arteries':5,'veins':7,
        'scope':'Selected right-thigh routes with external iliac and popliteal context; whole source objects are retained. This is not a complete vascular tree.',
        'missingSelections':['Deep femoral (profunda femoris) artery has no separately named object in the retained IS-A element table.',
            'Medial circumflex femoral artery has no separately named object in the retained IS-A element table.',
            'Other branches, perforating arteries, small veins, capillary beds and vessel-wall layers are outside this selection.'],
        'naming':'Femoral vein is a deep vein. No superficial femoral vein label is introduced. The femoral artery source object is not subdivided into common/superficial/deep segments.',
        'sourceTreeCaution':'IS-A membership is a classification, not a branching map. No arterial parent is inferred merely from ontology containment.',
        'connectivity':'Route links express sourced educational relationships, not measured watertight joins. No missing trunk or branch is fabricated.',
        'variation':'Branch origins and courses vary. This source reconstruction is one reference, not universal anatomy or evidence of any particular variation.',
        'colours':'Red arteries and blue veins are teaching colours, not literal vessel or blood colours.',
        'preservedPriorEntries':19
    },
    'claimSources':[
        {'source':'vascular-variation-2025','url':'https://link.springer.com/article/10.1007/s00276-025-03702-z','location':'Published 15 September 2025; Methods/Results: 60 lower limbs from 30 adult donors','scope':'Primary evidence of variable deep-femoral/circumflex arterial origins. No population-wide percentages or validation of this geometry is claimed.'},
        {'source':'vessel-pathways','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/20-5-circulatory-pathways','location':'Arteries Serving the Lower Limbs, Table 20.10; Veins of the Lower Limbs, Table 20.16; Figures 20.33–20.34 and 20.41–20.42','scope':'Concise arterial/venous route summaries and selected continuation/drainage links. No illustration or verbatim passage reproduced.'},
        {'source':'vascular-variation','url':'https://pubmed.ncbi.nlm.nih.gov/39005044/','location':'2024 original cadaveric study; abstract, 32 femoral triangles from 16 cadavers','scope':'Branch origins and branching patterns vary. Does not validate BodyParts3D geometry or establish population-wide frequencies.'},
{'source':'thigh-text','url':'https://openstax.org/books/anatomy-and-physiology-2e/pages/11-6-appendicular-muscles-of-the-pelvic-girdle-and-lower-limbs','location':'Thigh muscles that move the femur, tibia and fibula; Figures 11.30–11.31','scope':'Concise anterior and medial muscle actions; quadriceps depth. No textbook images or passages reproduced.'},
        {'source':'hamstring-anatomy','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC7126262/','location':'Introduction: gross anatomy and joint crossings','scope':'Posterior muscles and the long-head/short-head joint-crossing distinction.'},
        {'source':'bp3d-construction','url':'https://pmc.ncbi.nlm.nih.gov/articles/PMC2686534/','location':'Construction process of BodyParts3D','scope':'MRI foundation and additional modelling.'}],
    'limitations':['Fourteen selectable muscle/head entries are a bounded lesson, not all muscles of the thigh or a muscle count.',
        'Anterior, medial and posterior filters are editorial teaching groups, not measured fascial boundaries. Pectineus classification varies by convention.',
        'Twelve selected vessel objects do not form a complete vascular tree. Nerves, fascia, separate tendon components, skin, joint soft tissues and muscle mechanics remain outside this packet.',
        'Upstream source reduction limits shape detail. Source-defined surfaces do not establish attachment footprints or muscle-tendon boundaries.',
        'Whole-body female coverage and complete knee ligament geometry remain open. No cross-reference registration is implied.',
        'Independent scientific review and browser/Safari/iPad acceptance remain open.'],
    'browserTested':False,'medicalApproval':False}
write(OUT/'data/thigh-evidence.json',evidence)
print(json.dumps({'entries':len(records),'bytes':len(payload),'triangles':asset['triangles'],'sourceSHA256':archive_hash}))
