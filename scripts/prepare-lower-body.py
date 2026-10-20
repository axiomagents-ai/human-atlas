"""Import a separately identified, symmetrized female reference from BMFToolkit.

Usage: python scripts/prepare-lower-body.py /absolute/female-research-directory
Uses the authors' global coordinates and every source triangle. Does not execute
MATLAB code, rescale to another body, or register this reference onto HRA.
"""
from pathlib import Path
import hashlib, json, re, shutil, sys
import numpy as np
from scipy.io import loadmat
import trimesh

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1])
OUT = ROOT / 'dist'
COMMIT = 'e3e781ef166162438273cc1853d6f318482fea67'
MAT_HASH = '11cdc999966d270bb0c13174dc94031d64af3860430b975be1523b1dedfdf2de'
mat = SRC / 'model_Original.mat'
assert hashlib.sha256(mat.read_bytes()).hexdigest() == MAT_HASH
model = loadmat(mat, simplify_cells=True)['model_Original']
assert len(model) == 63

def write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, ensure_ascii=False)+'\n')

def seq(value):
    return np.atleast_1d(value).tolist()

def slug(value):
    return re.sub(r'[^a-z0-9]+', '-', value.lower()).strip('-')

# The source's axes are anterior +X, left +Y, superior +Z (sample Lua).
# Our viewer axes are left +X, superior +Y, anterior +Z. This is a proper
# rotation (determinant +1), in metres, without mirroring or rescaling.
def convert(vertices):
    return np.asarray(vertices, dtype=float)[..., [1, 2, 0]]

basic = {
    'Sacrum': ('Sacrum · source group', 'Pelvis', 'Source mesh labelled Sacrum; it includes a coccygeal tip landmark. Its lower outline is not separately segmented as a coccyx.', ['sacrum','coccyx'], 'spine'),
    'Pelvis': ('hip bone', 'Pelvis', 'The ilium, ischium and pubis form the adult hip bone.', ['pelvis','os coxae'], 'pelvis'),
    'Femur': ('femur', 'Thigh & knee', 'The thigh bone extends from the hip to the knee.', ['thigh bone'], 'leg'),
    'Patella': ('patella', 'Thigh & knee', 'The kneecap lies within the quadriceps tendon.', ['kneecap'], 'leg'),
    'Tibia': ('tibia', 'Leg & ankle', 'The tibia is the medial shin bone.', ['shin bone'], 'leg'),
    'Fibula': ('fibula', 'Leg & ankle', 'The slender lateral leg bone ends in the outer ankle prominence.', ['lateral malleolus'], 'leg'),
    'Talus': ('talus', 'Foot · tarsals', 'The talus connects the foot with the leg at the ankle.', ['ankle','tarsal'], 'leg'),
    'Calcaneus': ('calcaneus', 'Foot · tarsals', 'The calcaneus forms the heel.', ['heel bone','tarsal'], 'leg'),
    'Navicular': ('navicular', 'Foot · tarsals', 'A tarsal bone between the talus and cuneiforms.', ['tarsal'], 'leg'),
    'Cuboid': ('cuboid', 'Foot · tarsals', 'A tarsal bone in front of the calcaneus.', ['tarsal'], 'leg'),
    'MedialCuneiform': ('medial cuneiform', 'Foot · tarsals', 'One of the three cuneiform bones of the foot.', ['tarsal','first cuneiform'], 'leg'),
    'IntermediateCuneiform': ('intermediate cuneiform', 'Foot · tarsals', 'One of the three cuneiform bones of the foot.', ['tarsal','second cuneiform'], 'leg'),
    'LateralCuneiform': ('lateral cuneiform', 'Foot · tarsals', 'One of the three cuneiform bones of the foot.', ['tarsal','third cuneiform'], 'leg'),
}
ordinals = {'First':1,'Second':2,'Third':3,'Fourth':4,'Fifth':5}

# Selected teaching landmarks, cross-checked against the paper's Table 1 and
# the anatomy references. Custom kinematic points are retained in the audit
# but not promoted to formal anatomical labels. The source's RFbMM/LFbMM
# descriptions incorrectly say fibular "medial malleolus"; withhold them.
allowed = {
    'SaMC': 'Median sacral crest',
    'PASIS': 'Anterior superior iliac spine', 'PPSIS': 'Posterior superior iliac spine',
    'PIT': 'Ischial tuberosity',
    'FmH': 'Head of femur', 'FmGT': 'Greater trochanter',
    'FmMC': 'Medial condyle of femur', 'FmLC': 'Lateral condyle of femur',
    'PaAP': 'Apex of patella',
    'TMC': 'Medial condyle of tibia', 'TLT': 'Tibial tuberosity',
    'TMM': 'Medial malleolus of tibia', 'TLC': 'Lateral condyle of tibia',
    'FbH': 'Head of fibula', 'FbLM': 'Lateral malleolus of fibula',
}
scene = trimesh.Scene()
records, audit, landmarks = [], [], []
source_triangle_count = 0
for bone in model:
    name = str(bone['BoneName'])
    side = 'midline' if name == 'Sacrum' else 'left' if name.endswith('L') else 'right'
    base = name if side == 'midline' else name[:-1]
    if base in basic:
        label, region, summary, synonyms, reference = basic[base]
    else:
        match = re.fullmatch(r'(First|Second|Third|Fourth|Fifth)(Metatarsal|ProxPhalanx|MidPhalanx|DistPhalanx)', base)
        assert match, name
        number, kind = ordinals[match[1]], match[2]
        if kind == 'Metatarsal':
            label, region = f'metatarsal {number}', 'Foot · metatarsals'
            summary = 'One of the five metatarsals, numbered from the great-toe side.'
        else:
            part = {'ProxPhalanx':'proximal','MidPhalanx':'middle','DistPhalanx':'distal'}[kind]
            label, region = f'toe {number} · {part} phalanx', 'Foot · phalanges'
            summary = 'A toe bone. The great toe has two phalanges; toes 2–5 have three.'
        synonyms, reference = [match[1].lower(), str(number), 'toe','foot'], 'leg'
    display = label if side == 'midline' else side.title()+' '+label
    identifier = 'lower-'+slug(name)
    vertices = convert(bone['vertices_global'])
    faces = np.asarray(bone['faces'], dtype=np.int64)-1
    assert vertices.ndim == 2 and vertices.shape[1] == 3 and np.isfinite(vertices).all()
    assert faces.min() >= 0 and faces.max() < len(vertices)
    mesh = trimesh.Trimesh(vertices=vertices, faces=faces, process=False)
    mesh.metadata = {'structure_id':identifier, 'representation':'symmetrized reconstruction', 'review_status':'draft'}
    scene.add_geometry(mesh, geom_name=identifier, node_name=identifier)
    source_triangle_count += len(faces)
    points = []
    names, descriptions, indices = seq(bone['LandmarkNames']), seq(bone['LandmarkDescriptions']), seq(bone['LandmarkIndices'])
    assert len(names) == len(indices)
    for i,(code,index) in enumerate(zip(names,indices)):
        code, index = str(code), int(index)-1
        description = str(descriptions[i]).strip() if i < len(descriptions) else None
        key = code if code == 'SaMC' else code[1:]
        title = allowed.get(key)
        evidence = 'MAT LandmarkDescriptions and paper Table 1'
        if code.endswith('FmLC'):
            evidence = 'Paper Table 1 supplies description absent from MAT LandmarkDescriptions'
        if code.endswith('TLC'):
            evidence = 'MAT LandmarkDescriptions; this additional label is absent from paper Table 1'
        point = {'id':code,'sourceMesh':name,'sourceVertexIndex1Based':index+1,
                 'sourceDescription':description,'position':vertices[index].tolist(),
                 'label':title,'published':bool(title),'evidence':evidence}
        if not title:
            point['withheldReason'] = 'Misleading fibular medial-malleolus label: unresolved source issue.' if code.endswith('FbMM') else 'Custom, nonstandard or compound-source landmark; anatomy review needed before teaching use.'
        audit.append(point)
        if title:
            published = dict(point, structureId=identifier, reviewStatus='draft', expertReviewer=None, expertReviewedAt=None)
            points.append(published); landmarks.append(published)
    records.append({
        'id':identifier,'name':display,'sourceName':name,'sourceConcept':'BMFToolkit:'+name,
        'region':region,'layer':'skeleton','side':side,'synonyms':synonyms,
        'summary':summary,'reference':reference,'sources':['bmf2018','bmftoolkit',reference],
        'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,
        'contentVersion':'0.3.0','representation':'symmetrized reconstruction','scale':'gross anatomy',
        'sourceSide':'right half mirrored' if side == 'midline' else 'mirrored from right' if side == 'left' else 'right-side CT segmentation, smoothed and posed',
        'landmarks':points,'vertices':len(vertices),'triangles':len(faces),
        'bounds':mesh.bounds.tolist(),
    })

glb = scene.export(file_type='glb', include_normals=True)
(OUT/'assets/female-lower-body.glb').write_bytes(glb)
asset = {'file':'assets/female-lower-body.glb','sha256':hashlib.sha256(glb).hexdigest(),
         'bytes':len(glb),'triangles':source_triangle_count,'objects':len(records),
         'bounds':scene.bounds.tolist(),'source':'bmftoolkit'}
assets = json.loads((OUT/'data/assets.json').read_text())
write('data/assets.json',[a for a in assets if a['file'] != asset['file']]+[asset])
write('data/lower-body.json', records)
write('data/lower-body-evidence.json', {
    'version':'0.3.0','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,
    'sourceCommit':COMMIT,'sourceFile':'data/model_Original.mat','sourceSHA256':MAT_HASH,
    'sourceURL':f'https://raw.githubusercontent.com/manishsreenivasa/BMFToolkit/{COMMIT}/data/model_Original.mat',
    'license':'zlib; authors describe data and code as publicly reusable',
    'credit':'Manish Sreenivasa and Daniel Gonzalez-Alvarado, Bone Mesh Female Toolkit (2017), accompanying preprint v2 (2018); underlying images courtesy of the U.S. National Library of Medicine.',
    'donor':'Visible Human Female, 59 years; one source individual, not a population average.',
    'processing':'Source authors segmented right-side CT bones, repaired/resampled/smoothed them, adjusted pose and impingements, then mirrored right-side geometry. Their sacrum was constructed from its right half. Human Atlas retains every source triangle, changes coordinate axes, encodes GLB and applies display materials. No extra rescaling or registration to HRA.',
    'coordinateTransform':{'source':'X anterior, Y left, Z superior; metres','viewer':'X left, Y superior, Z anterior; metres','matrix':[[0,1,0],[0,0,1],[1,0,0]],'determinant':1},
    'sourceObjects':63,'sourceTriangles':source_triangle_count,'displayedLandmarks':len(landmarks),
    'landmarkAudit':audit,
    'limitations':[
        'Bilateral symmetry is constructed. The left side is not an independent donor segmentation.',
        'The source authors visually approximated a neutral pose; the feet needed substantial pose correction.',
        'CT misalignment and two corrupted scans were handled by the authors; a first-metatarsal bony growth was manually removed.',
        'Source Sacrum includes a coccygeal tip; 63 selectable meshes is not a whole-body bone count.',
        'No cartilage, joint capsules, ligaments, muscles, vessels or nerves are included in this reference.',
        'Landmark pins indicate exact supplied mesh vertices, not the extent of an anatomical feature.',
        'RFbMM/LFbMM are withheld because a fibular medial-malleolus label is anatomically misleading.',
        'No independent Human Atlas anatomy, laterality, landmark or final-render sign-off.'
    ],'asset':asset
})
shutil.copyfile(SRC/'LICENSE',OUT/'sources/BMFToolkit-LICENSE.txt')
shutil.copyfile(SRC/'README.md',OUT/'sources/BMFToolkit-README.txt')
sources = json.loads((OUT/'data/sources.json').read_text())
new = [
    {'id':'bmf2018','title':'Sreenivasa & Gonzalez-Alvarado · Female lower-body bone meshes',
     'url':'https://arxiv.org/abs/1804.03655v2','section':'Author preprint v2 · 13 July 2018 · Methods, known issues and Table 1',
     'use':'Primary evidence for the symmetrized reference, donor context, source limitations and landmark names. No paper figures reproduced.','accessed':'2026-10-20'},
    {'id':'bmftoolkit','title':'Bone Mesh Female Toolkit · pinned source dataset',
     'url':f'https://github.com/manishsreenivasa/BMFToolkit/tree/{COMMIT}',
     'section':'model_Original.mat, source licence and coordinate convention',
     'use':'63 source meshes with supplied landmark indices. Every source triangle retained. Axes and display materials changed; left side mirrored upstream.','license':'zlib','accessed':'2026-10-20'},
    {'id':'denver2023','title':'University of Denver · Visible Human lower-extremity geometries',
     'url':'https://digitalcommons.du.edu/visiblehuman/1/','section':'Candidate asset · 2022 dataset / 2023 paper',
     'use':'Candidate for independently segmented female lower-limb bones, muscles and joint tissues. Download endpoints returned HTTP 403; no geometry imported.','license':'CC BY 4.0','accessed':'2026-10-20'}
]
write('data/sources.json',[s for s in sources if s['id'] not in {s['id'] for s in new}]+new)
print(json.dumps({'objects':len(records),'landmarks':len(landmarks),'withheld':len(audit)-len(landmarks),'asset':asset},indent=2))
