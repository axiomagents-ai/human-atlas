"""Extract an honest regional knee packet from a pinned HRA GLB.

Usage: python scripts/prepare-knee.py /absolute/source-directory
Requires numpy. Retains every selected position, normal and ordered triangle.
No registration, completion, reflection, decimation or joint motion is added.
"""
from pathlib import Path
from collections import Counter
import hashlib
import json
import struct
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
SRC = Path(sys.argv[1])
PIN = 'b036a91aaf7234f462b1249d4a5f4fb0e982f412'
BASE = f'https://raw.githubusercontent.com/hubmapconsortium/ccf-releases/{PIN}/v1.3/'
INPUTS = [
    ('VH_F_Knee_L.glb', 'models/', '7cf9a73e1332ba674d92577b50ace274a774c3044d990463dc37338bc119125f'),
    ('knee-female-left.md', 'markdown/ref-organs/', 'f3226247523eada9b2be5af3f923f93b136cea7606010f732dd7da0af88ac815'),
    ('ASCT-B_VH_Knee.csv', 'asct-b/', '3bb5ffd96bd82d8e6ebeb89343ccb24feeb7d05ead7d613b761ade8716b441df'),
]
sha = lambda b: hashlib.sha256(b).hexdigest()
write_json = lambda path, value: path.write_text(json.dumps(value, indent=2) + '\n')
snapshot = OUT / 'sources/hra-knee'
snapshot.mkdir(exist_ok=True)
inputs = []
for name, folder, expected in INPUTS:
    raw = (SRC / name).read_bytes()
    assert sha(raw) == expected, ('Unrecognised upstream bytes', name)
    (snapshot / name).write_bytes(raw)
    inputs.append({'url': BASE + folder + name, 'file': 'sources/hra-knee/' + name,
        'sha256': expected, 'bytes': len(raw)})

raw = (SRC / 'VH_F_Knee_L.glb').read_bytes()
assert raw[:4] == b'glTF' and struct.unpack_from('<I', raw, 8)[0] == len(raw)
length = struct.unpack_from('<I', raw, 12)[0]
source = json.loads(raw[20:20+length])
bin_start = 28 + length
assert all(not any(k in n for k in ['matrix', 'translation', 'rotation', 'scale']) for n in source['nodes'])

def read_array(index):
    a = source['accessors'][index]
    view = source['bufferViews'][a['bufferView']]
    assert 'sparse' not in a and not a.get('normalized')
    width = {'SCALAR': 1, 'VEC3': 3}[a['type']]
    dtype = np.dtype({5123: '<u2', 5125: '<u4', 5126: '<f4'}[a['componentType']])
    stride = view.get('byteStride', dtype.itemsize * width)
    offset = bin_start + view.get('byteOffset', 0) + a.get('byteOffset', 0)
    assert offset + (a['count']-1)*stride + width*dtype.itemsize <= len(raw)
    return np.ndarray((a['count'], width), dtype=dtype, buffer=raw, offset=offset,
        strides=(stride, dtype.itemsize)).copy()

# Names are tied to exact source nodes. The two entheses have no ontology ID
# upstream and are annotation patches, never promoted to ligament bodies.
definitions = [
    ('femur', 'VH_F_femur_L', 'Femur · regional reference', 'bone', ['thigh bone'],
     'Regional HRA femur object. Only the supplied geometry is shown; this is not a complete whole-body femur selection.',
     'Regional bone mesh; whole-bone completeness is not established.', ['hra-knee', 'leg']),
    ('tibia', 'VH_F_tibia_L', 'Tibia · regional reference', 'bone', ['shinbone'],
     'Regional HRA tibia object in its source position. It is not used to fill the missing whole-body tibia.',
     'Regional bone mesh; whole-bone completeness is not established.', ['hra-knee', 'leg']),
    ('fibula', 'VH_F_fibula_L', 'Fibula · regional reference', 'bone', [],
     'Regional HRA fibula object, retained in the same coordinate frame as the other knee objects. Whole-bone coverage is not asserted.',
     'Regional bone mesh; whole-bone completeness is not established.', ['hra-knee', 'leg']),
    ('patella', 'VH_F_patella_L', 'Patella', 'bone', ['kneecap'],
     'The patella, or kneecap, lies in front of the knee. This packet includes its bone mesh, but no separate patellar articular-cartilage mesh.',
     'One source patella object; patellar cartilage is absent from this packet.', ['hra-knee', 'aaos-knee']),
    ('femoral-cartilage', 'VH_F_articular_cartilage_of_knee_L', 'Femoral articular cartilage', 'cartilage', [],
     'Articular cartilage covers articulating bone surfaces in the knee. The source identifies this object as cartilage of the distal left femur; it does not include all knee cartilage.',
     'Femoral source object only; tibial and patellar cartilage are not modelled here.', ['hra-knee', 'aaos-knee']),
    ('menisci', 'VH_F_meniscus_L', 'Menisci · grouped source object', 'meniscus', ['meniscus', 'fibrocartilage'],
     'The knee has two fibrocartilaginous menisci between the femur and tibia. HRA supplies one grouped object here; medial and lateral menisci cannot be selected separately.',
     'One grouped source mesh, not two independently labelled meniscus segments.', ['hra-knee', 'aaos-meniscus']),
    ('anterior-cruciate-enthesis', 'VH_F_anterior_cruciate_enthesis_L', 'Anterior cruciate enthesis · source patch', 'attachment', ['ACL attachment'],
     'HRA names this small surface object “anterior_cruciate_enthesis”. It is an attachment annotation patch on the femur, not an anterior cruciate ligament body. Its upstream label and ontology fields are blank.',
     'Source-named surface annotation only; complete ACL geometry is absent.', ['hra-knee']),
    ('posterior-cruciate-enthesis', 'VH_F_posterior_cruciate_enthesis_L', 'Posterior cruciate enthesis · source patch', 'attachment', ['PCL attachment'],
     'HRA names this small surface object “posterior_cruciate_enthesis”. It is an attachment annotation patch on the femur, not a posterior cruciate ligament body. Its upstream label and ontology fields are blank.',
     'Source-named surface annotation only; complete PCL geometry is absent.', ['hra-knee']),
]
records, geometry = [], []
nodes_by_name = {n['name']: (i, n) for i, n in enumerate(source['nodes'])}
for slug, source_name, name, tissue, aliases, summary, coverage, sources in definitions:
    node_index, node = nodes_by_name[source_name]
    mesh = source['meshes'][node['mesh']]
    assert len(mesh['primitives']) == 1
    p = mesh['primitives'][0]
    assert p.get('mode', 4) == 4
    positions = read_array(p['attributes']['POSITION']).astype('<f4')
    normals = read_array(p['attributes']['NORMAL']).astype('<f4')
    indices = read_array(p['indices']).astype('<u4').reshape(-1, 3)
    assert positions.shape == normals.shape and np.isfinite(positions).all() and np.isfinite(normals).all()
    assert indices.max() < len(positions)
    extras = node.get('extras', {})
    concept = extras.get('ontologyid')
    if concept == '-':
        concept = None
    record = {'id': 'knee-' + slug, 'name': name, 'sourceName': source_name,
        'sourceNodeIndex': node_index, 'sourceConcept': concept, 'sourceMetadata': extras,
        'tissue': tissue, 'region': {'bone': 'Bones · regional', 'cartilage': 'Articular cartilage',
            'meniscus': 'Menisci', 'attachment': 'Attachment annotations'}[tissue],
        'side': 'left', 'body': 'female', 'layer': 'skeleton', 'synonyms': aliases,
        'summary': summary, 'coverage': coverage, 'sources': sources,
        'representation': 'source-derived regional reconstruction' if tissue != 'attachment' else 'source annotation patch; not a ligament',
        'reviewStatus': 'draft', 'expertReviewer': None, 'expertReviewedAt': None,
        'contentVersion': '0.4.1', 'vertices': len(positions), 'triangles': len(indices),
        'bounds': [positions.min(axis=0).tolist(), positions.max(axis=0).tolist()],
        'positionSHA256': sha(positions.tobytes()), 'normalSHA256': sha(normals.tobytes()),
        'indexSHA256': sha(indices.tobytes())}
    records.append(record)
    geometry.append((record, positions, normals, indices))

binary = bytearray()
views, accessors, meshes, nodes = [], [], [], []
def accessor(array, component, kind, target, bounds=False):
    binary.extend(b'\0' * (-len(binary) % 4))
    offset = len(binary)
    binary.extend(array.tobytes())
    views.append({'buffer': 0, 'byteOffset': offset, 'byteLength': array.nbytes, 'target': target})
    value = {'bufferView': len(views)-1, 'componentType': component, 'count': len(array), 'type': kind}
    if bounds:
        value.update(min=array.min(axis=0).tolist(), max=array.max(axis=0).tolist())
    accessors.append(value)
    return len(accessors)-1
for record, positions, normals, indices in geometry:
    pi = accessor(positions, 5126, 'VEC3', 34962, True)
    ni = accessor(normals, 5126, 'VEC3', 34962)
    ii = accessor(indices.reshape(-1), 5125, 'SCALAR', 34963)
    meshes.append({'name': record['id'], 'primitives': [{'attributes': {'POSITION': pi, 'NORMAL': ni}, 'indices': ii, 'material': 0}]})
    nodes.append({'name': record['id'], 'mesh': len(meshes)-1, 'extras': {
        'structure_id': record['id'], 'source_node': record['sourceName'], 'tissue': record['tissue'], 'review_status': 'draft'}})
document = {'asset': {'version': '2.0', 'generator': 'Human Atlas exact HRA knee extraction 0.4.1'},
    'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}], 'nodes': nodes, 'meshes': meshes,
    'materials': [{'pbrMetallicRoughness': {'baseColorFactor': [.84, .78, .66, 1], 'metallicFactor': 0, 'roughnessFactor': .68}, 'doubleSided': True}],
    'buffers': [{'byteLength': len(binary)}], 'bufferViews': views, 'accessors': accessors}
header = json.dumps(document, separators=(',', ':')).encode()
header += b' ' * (-len(header) % 4)
payload = struct.pack('<III', 0x46546c67, 2, 28+len(header)+len(binary)) + struct.pack('<II', len(header), 0x4e4f534a) + header + struct.pack('<II', len(binary), 0x004e4942) + binary
(OUT / 'assets/female-knee.glb').write_bytes(payload)
asset = {'file': 'assets/female-knee.glb', 'sha256': sha(payload), 'bytes': len(payload),
    'triangles': sum(r['triangles'] for r in records), 'objects': len(records),
    'bounds': [np.min([r['bounds'][0] for r in records], axis=0).tolist(), np.max([r['bounds'][1] for r in records], axis=0).tolist()],
    'source': 'hra-knee'}
assert asset['triangles'] == 16900 and sum(r['vertices'] for r in records) == 8662
assets = json.loads((OUT / 'data/assets.json').read_text())
write_json(OUT / 'data/assets.json', [a for a in assets if a['file'] != asset['file']] + [asset])
write_json(OUT / 'data/knee.json', records)
retained = {r['sourceName'] for r in records}
withheld = [{'sourceName': n['name'], 'sourceMetadata': n.get('extras', {}),
    'reason': 'Additional overlapping surface/landmark annotation; not imported as a separate tissue or a full ligament.'}
    for n in source['nodes'] if 'mesh' in n and n['name'] not in retained]
assert len(withheld) == 12
evidence = {'version': '0.4.1', 'accessed': '2026-10-20', 'reviewStatus': 'draft',
    'expertReviewer': None, 'expertReviewedAt': None, 'medicalApproval': False,
    'source': 'HRA reference organ Knee Female Left v1.1 (2022-05-06), pinned container release v1.3',
    'upstreamCommit': PIN, 'doi': 'https://doi.org/10.48539/HBM445.ZKHR.632',
    'credit': 'Kristen Browne; Heidi Schlehlein (2022). 3D Reference Organ for Knee, Female, Left v1.1. HuBMAP. Visible Human Female data supplied by the U.S. National Library of Medicine.',
    'license': 'CC BY 4.0', 'licenseURL': 'https://creativecommons.org/licenses/by/4.0/',
    'upstreamReviewer': 'David Rowe (upstream organ metadata only; not a Human Atlas reviewer)',
    'metadataVersionNote': 'Metadata calls the organ v1.1 and links its 3D Data to release v1.2. Our exact GLB bytes are independently pinned from container v1.3; these version labels are not conflated.',
    'inputs': inputs, 'asset': asset, 'counts': dict(Counter(r['tissue'] for r in records)),
    'sourceMeshObjects': 20, 'retainedMeshObjects': 8, 'withheldAnnotations': withheld,
    'transformations': {'geometry': 'Source positions, shading normals and ordered triangles are retained exactly. Indices are encoded as uint32. No decimation, smoothing, pose change, reflection, per-object offset or new geometry.',
        'coordinates': 'Source glTF metre/Y-up frame retained without rotation or scaling. No node transforms occur in the pinned source. The viewer recentres the complete scene for display only; meshes retain all relative positions.',
        'display': 'Source materials are replaced with editorial tissue colours; colours do not encode measured tissue properties. Camera framing and visibility controls are not tissue deformation.',
        'upstream': 'Visible Human-derived HRA reconstruction, not raw imaging or a population average. Upstream modelling details beyond the supplied model and metadata are not established here.'},
    'missingGeometry': ['Complete ACL, PCL, MCL and LCL ligament bodies', 'Separate tibial and patellar articular cartilage',
        'Independently selectable medial and lateral menisci', 'Joint capsule, tendons, muscles, nerves and vessels'],
    'limitations': ['Regional source sample; femur/tibia/fibula objects are never advertised as complete whole bones or mapped to the whole-body coverage inventory.',
        'Two source-named enthesis patches have blank ontology/label fields. Attachment annotations are not ligament reconstructions or independently verified landmarks.',
        'The ASCT+B vocabulary includes ligament names but does not establish mesh availability. It cannot fill missing geometry.',
        'Sparse source surfaces are not validated solids or thickness models; watertightness and full anatomical detail are not established.',
        'No motion, pivot, range of motion, tissue mechanics, dissection registration or disease simulation is implemented.',
        'All structures remain draft; no independent medical or browser/device acceptance.'],
    'authorityChecks': [{'source': 'aaos-knee', 'checked': '2026-10-20', 'scope': 'Kneecap position; articular cartilage differs from menisci; ACL/PCL and collateral ligaments are distinct structures.'},
        {'source': 'aaos-meniscus', 'checked': '2026-10-20', 'scope': 'Two fibrocartilaginous menisci between femur and tibia.'}],
    'sourceCandidates': [{'source': 'Open Knee(s)', 'url': 'https://doi.org/10.18735/b0zv-n395', 'checked': '2026-10-20',
        'result': 'Primary project states CC BY 4.0 and author paper describes 16 tissue geometries. Public directory browsable; normal download route presents a SimTK login. No credentials available, no login attempted, no restriction bypassed, no geometry imported.'},
        {'source': 'Kneeview', 'url': 'https://knee.view.upf.edu/', 'checked': '2026-10-20',
        'result': 'Primary page currently advertises patient-specific bone STL geometries; soft-tissue meshes are future work. Not a source of verified ligament geometry for this milestone.'}],
    'fullJointRequirement': 'Still open: obtain accessible licensed complete ligament surfaces, preserve their source alignment, and pass independent scientific and device review.'}
write_json(OUT / 'data/knee-evidence.json', evidence)
print(json.dumps({'objects': len(records), 'vertices': 8662, 'triangles': asset['triangles'], 'bytes': asset['bytes'], 'withheld': len(withheld)}, indent=2))
