"""Import source-identified bones without rerunning/overwriting earlier importers.

Usage: python scripts/prepare-male-bones.py /absolute/bp3d-source
Requires numpy only. The pinned original OBJ triangles are retained; exact
duplicate hyoid geometry is retained once and explicitly audited.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv
import hashlib
import json
import re
import struct
import sys
import zipfile
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
SRC = Path(sys.argv[1])
BASE = 'https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/'
PINNED = {
    'partof_BP3D_4.0_obj_99.zip': '9fbc713fffeee924a5a657d9813d84d7eb957bded63adb854931dd5e3eb61c97',
    'isa_element_parts.txt': 'ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761',
    'isa_parts_list_e.txt': 'ab7796deedd49205e77f3609a1cb8c53e2bbee14ecb5c9a6ca05227469780513',
    'partof_element_parts.txt': '3f5f6df1028eb122b30de77c711597b6bb8e5541658e5985859fd228adbf88ea',
    'partof_parts_list_e.txt': '9224080557053e6f1322f1e13ab27f0ecde0db19bb3b505f0631afad230eeebd',
}
sha = lambda value: hashlib.sha256(value).hexdigest()
write_json = lambda path, value: path.write_text(json.dumps(value, indent=2) + '\n')
inputs = []
for name, expected in PINNED.items():
    data = (SRC / name).read_bytes()
    assert sha(data) == expected, ('Unrecognised source snapshot', name)
    inputs.append({'url': BASE + name, 'file': name, 'sha256': expected, 'bytes': len(data)})

def table(name):
    with (SRC / name).open() as handle:
        return list(csv.DictReader(handle, delimiter='\t'))

isa, names = defaultdict(set), {}
for row in table('isa_element_parts.txt'):
    cid = row['concept id']
    isa[cid].add(row['element file id'])
    names[cid] = row['name']
partof = defaultdict(set)
for row in table('partof_element_parts.txt'):
    partof[row['concept id']].add(row['element file id'])
part_names = {r['concept id']: r['en'] for r in table('partof_parts_list_e.txt')}
english = {r['concept id']: r['en'] for r in table('isa_parts_list_e.txt')}
overview = json.loads((OUT / 'data/structures.json').read_text())
owners = {}
for record in overview:
    if record['layer'] != 'skeleton':
        continue
    for fid in record['maleSourceMeshes']:
        assert fid not in owners
        owners[fid] = record

archive = zipfile.ZipFile(SRC / 'partof_BP3D_4.0_obj_99.zip')
files = {Path(n).stem: n for n in archive.namelist() if n.endswith('.obj')}
bone_class = isa['FMA5018']
missing = sorted(bone_class - files.keys())
assert missing == ['FJ3266', 'FJ3270', 'FJ3372', 'FJ3376']
definitions = []
for cid, members in isa.items():
    if len(members) == 1 and members <= bone_class and members <= files.keys():
        definitions.append((cid, names[cid], sorted(members), 'IS-A singleton within FMA5018'))
assert len(definitions) == 195

# The hyoid is one named bone with two source files; their geometry is identical.
definitions.append(('FMA52749', names['FMA52749'], sorted(isa['FMA52749']), 'IS-A named hyoid bone'))
# Their bone membership is established by IS-A, but the specific little-toe
# concept-to-file links are missing from that table. Use exact primary PART-OF
# singleton metadata only for identity, never as the general bone filter.
for cid in ['FMA230986', 'FMA230988']:
    assert english[cid] == part_names[cid]
    assert len(partof[cid]) == 1 and partof[cid] <= bone_class
    definitions.append((cid, part_names[cid], sorted(partof[cid]), 'IS-A bone membership; exact PART-OF singleton identity'))
# These are parts of one sternum, not three independent bones.
for cid in ['FMA7486', 'FMA7487', 'FMA7488']:
    assert len(isa[cid]) == 1 and isa[cid] <= set(next(r for r in overview if r['id'] == 'sternum')['maleSourceMeshes'])
    definitions.append((cid, names[cid], sorted(isa[cid]), 'Explicit sternum-part whitelist'))
assert len(definitions) == 201

def obj(fid):
    raw = archive.read(files[fid])
    vertices, faces = [], []
    for line in raw.decode().splitlines():
        if line.startswith('v '):
            values = line.split()
            assert len(values) == 4
            vertices.append([float(x) for x in values[1:]])
        elif line.startswith('f '):
            values = line.split()[1:]
            assert len(values) == 3, 'Do not silently triangulate or alter source faces'
            face = [int(x.split('/')[0]) - 1 for x in values]
            assert min(face) >= 0
            faces.append(face)
    v = np.asarray(vertices, dtype=np.float64)
    f = np.asarray(faces, dtype='<u4')
    assert np.isfinite(v).all() and f.max() < len(v)
    # Same determinant +1 transform as the existing overview: mm/Z-up to m/Y-up.
    positions = (v[:, [0, 2, 1]] * [0.001, 0.001, -0.001]).astype('<f4')
    return positions, f, sha(raw)

ordinals = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth']
records, duplicate_audit, geometry = [], [], []
used, seen_geometry = set(), {}
for cid, source_name, catalogue, identity_evidence in definitions:
    retained, excluded, pieces, hashes = [], [], [], []
    for fid in catalogue:
        assert fid not in used, ('Overlapping individual definitions', fid)
        used.add(fid)
        positions, faces, source_hash = obj(fid)
        payload_hash = sha(positions.tobytes() + faces.tobytes())
        hashes.append({'fileId': fid, 'sha256': source_hash, 'geometrySHA256': payload_hash})
        if payload_hash in seen_geometry:
            representative, owner = seen_geometry[payload_hash]
            assert cid == owner, 'Cross-concept duplicate needs investigation, not automatic removal'
            excluded.append(fid)
            duplicate_audit.append({'concept': cid, 'retained': representative, 'excluded': fid,
                'geometrySHA256': payload_hash, 'reason': 'Every transformed vertex and ordered triangle is identical.'})
            continue
        seen_geometry[payload_hash] = (fid, cid)
        retained.append(fid)
        pieces.append((positions, faces))
    assert len(pieces) == 1, 'This release has one retained source payload per named entry'
    positions, faces = pieces[0]
    side = 'left' if 'left' in source_name.split() else 'right' if 'right' in source_name.split() else 'midline'
    parent_ids = {owners[fid]['id'] for fid in catalogue if fid in owners}
    assert len(parent_ids) <= 1
    parent = next(iter(parent_ids), None)
    parent_record = next((r for r in overview if r['id'] == parent), None)
    region = parent_record['region'] if parent_record else 'Head & neck'
    reference = parent_record['reference'] if parent_record else 'skull'
    label = source_name[0].upper() + source_name[1:]
    aliases = []
    category = 'Bone'
    summary = 'Source-identified ' + source_name + ' from the adult male BodyParts3D reference. Fine landmarks and joint soft tissues are not added in this scene.'
    for segment, prefix in [('cervical', 'C'), ('thoracic', 'T'), ('lumbar', 'L')]:
        if source_name.endswith(segment + ' vertebra'):
            number = ordinals.index(source_name.split()[0]) + 1
            label = prefix + str(number) + ' · ' + label
            aliases += [prefix + str(number), segment + ' vertebra ' + str(number)]
            category = 'Vertebra'
    if source_name in ['atlas', 'axis']:
        code = 'C1' if source_name == 'atlas' else 'C2'
        label = code + ' · ' + label
        aliases += [code, 'first cervical vertebra' if code == 'C1' else 'second cervical vertebra']
        category = 'Vertebra'
    if source_name.endswith(' rib'):
        number = ordinals.index(source_name.split()[1]) + 1
        aliases += [side + ' rib ' + str(number)]
        category = 'Rib'
        summary = f'Rib {number} on the reference body’s {side} side. Costal cartilage is not included in this bone-only scene.'
    if cid in ['FMA7486', 'FMA7487', 'FMA7488']:
        category = 'Sternum part'
        summary = 'A separately named part of the sternum, not an additional independent bone. The sternum consists of the manubrium, body and xiphoid process.'
    if cid == 'FMA52749':
        summary = 'One hyoid bone. The source catalogue supplies two files with identical geometry; this detailed view retains one exact copy and records both source IDs.'
    if parent and parent.endswith('-hand'):
        category = 'Carpal' if set(catalogue) <= isa['FMA23889'] else 'Metacarpal' if set(catalogue) <= isa['FMA9612'] else 'Hand phalanx'
    if parent and parent.endswith('-foot'):
        category = 'Tarsal' if set(catalogue) <= isa['FMA24491'] else 'Metatarsal' if set(catalogue) <= isa['FMA24492'] else 'Toe phalanx'
    record = {
        'id': 'bone-' + cid.lower(), 'name': label, 'sourceName': source_name,
        'sourceConcept': cid, 'sourceMeshes': retained, 'catalogueSourceMeshes': catalogue,
        'excludedDuplicateMeshes': excluded, 'identityEvidence': identity_evidence,
        'region': region, 'layer': 'skeleton', 'side': side, 'category': category,
        'overviewId': parent, 'synonyms': aliases, 'summary': summary,
        'reference': reference, 'sources': ['bodyparts3d', reference],
        'reviewStatus': 'draft', 'expertReviewer': None, 'expertReviewedAt': None,
        'contentVersion': '0.4.0', 'representation': 'source-derived reconstruction',
        'scale': 'gross anatomy', 'vertices': len(positions), 'triangles': len(faces),
        'bounds': [positions.min(axis=0).tolist(), positions.max(axis=0).tolist()],
        'positionSHA256': sha(positions.tobytes()), 'indexSHA256': sha(faces.tobytes()),
        'sourceObjects': hashes,
    }
    records.append(record)
    geometry.append((record, positions, faces))
assert used == (bone_class & files.keys()) | set().union(*(isa[c] for c in ['FMA7486', 'FMA7487', 'FMA7488']))
assert len(duplicate_audit) == 1 and duplicate_audit[0]['excluded'] == 'FJ3201'
records.sort(key=lambda r: (['Head & neck', 'Spine', 'Thorax', 'Shoulder', 'Upper limb', 'Pelvis', 'Lower limb'].index(r['region']), r['sourceConcept']))

# Minimal GLB writer: no topology changes, resampling, source transforms or joins
# beyond the explicitly documented coordinate conversion. Normals affect shading only.
binary = bytearray()
views, accessors, meshes, nodes = [], [], [], []
def accessor(array, component, kind, target, bounds=False):
    while len(binary) % 4:
        binary.append(0)
    offset = len(binary)
    binary.extend(array.tobytes())
    vi = len(views)
    views.append({'buffer': 0, 'byteOffset': offset, 'byteLength': array.nbytes, 'target': target})
    value = {'bufferView': vi, 'componentType': component, 'count': len(array), 'type': kind}
    if bounds:
        value.update(min=array.min(axis=0).tolist(), max=array.max(axis=0).tolist())
    accessors.append(value)
    return len(accessors) - 1

for record, positions, faces in geometry:
    normals = np.zeros(positions.shape, dtype=np.float64)
    triangles = positions[faces]
    face_normals = np.cross(triangles[:, 1] - triangles[:, 0], triangles[:, 2] - triangles[:, 0])
    for corner in range(3):
        np.add.at(normals, faces[:, corner], face_normals)
    normals /= np.maximum(np.linalg.norm(normals, axis=1, keepdims=True), 1e-30)
    pi = accessor(positions, 5126, 'VEC3', 34962, True)
    ni = accessor(normals.astype('<f4'), 5126, 'VEC3', 34962)
    ii = accessor(faces.reshape(-1), 5125, 'SCALAR', 34963)
    meshes.append({'name': record['id'], 'primitives': [{'attributes': {'POSITION': pi, 'NORMAL': ni}, 'indices': ii, 'material': 0}]})
    nodes.append({'name': record['id'], 'mesh': len(meshes) - 1,
        'extras': {'structure_id': record['id'], 'source_concept': record['sourceConcept'], 'review_status': 'draft'}})
while len(binary) % 4:
    binary.append(0)
document = {'asset': {'version': '2.0', 'generator': 'Human Atlas audited original-OBJ importer 0.4.0'},
    'scene': 0, 'scenes': [{'nodes': list(range(len(nodes)))}], 'nodes': nodes, 'meshes': meshes,
    'materials': [{'pbrMetallicRoughness': {'baseColorFactor': [.84, .78, .66, 1], 'metallicFactor': 0, 'roughnessFactor': .68}, 'doubleSided': True}],
    'buffers': [{'byteLength': len(binary)}], 'bufferViews': views, 'accessors': accessors}
header = json.dumps(document, separators=(',', ':')).encode()
header += b' ' * (-len(header) % 4)
payload = struct.pack('<III', 0x46546c67, 2, 28 + len(header) + len(binary)) + struct.pack('<II', len(header), 0x4e4f534a) + header + struct.pack('<II', len(binary), 0x004e4942) + binary
assert len(payload) < 25 * 1024 * 1024
asset_path = OUT / 'assets/male-bones.glb'
asset_path.write_bytes(payload)
total_bounds = [np.min([r['bounds'][0] for r in records], axis=0).tolist(), np.max([r['bounds'][1] for r in records], axis=0).tolist()]
asset = {'file': 'assets/male-bones.glb', 'sha256': sha(payload), 'bytes': len(payload),
    'triangles': sum(r['triangles'] for r in records), 'objects': len(records), 'bounds': total_bounds, 'source': 'bodyparts3d-4.0'}
assets = json.loads((OUT / 'data/assets.json').read_text())
assets = [a for a in assets if a['file'] != asset['file']] + [asset]
write_json(OUT / 'data/assets.json', assets)
write_json(OUT / 'data/male-bones.json', records)
snapshot_dir = OUT / 'sources/bp3d-detail'
snapshot_dir.mkdir(exist_ok=True)
for name in PINNED:
    if name.endswith('.txt'):
        (snapshot_dir / name).write_bytes((SRC / name).read_bytes())
evidence = {
    'version': '0.4.0', 'accessed': '2026-10-20', 'reviewStatus': 'draft', 'expertReviewer': None, 'expertReviewedAt': None,
    'source': 'BodyParts3D 4.0, upstream 99% polygon-reduction release; adult male reference',
    'license': 'CC BY 4.0', 'licenseURL': 'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html',
    'credit': 'BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International',
    'legacyHeaderNotice': 'Original OBJ headers still say CC BY-SA 2.1 Japan. Current official licence page, updated 27 February 2025, states CC BY 4.0; both observations are retained.',
    'inputs': inputs, 'asset': asset,
    'boneMembership': 'IS-A FMA5018 bone organ, plus explicitly whitelisted sternum parts FMA7486/FMA7487/FMA7488. PART-OF containment is never used as the general bone filter.',
    'identityExceptions': [{'concept': c, 'files': sorted(partof[c]), 'reason': 'Specific singleton identity absent from IS-A element table; exact PART-OF singleton and English tables agree. Files are independently within IS-A bone-organ membership.'} for c in ['FMA230986', 'FMA230988']],
    'duplicateGeometry': duplicate_audit,
    'counts': {'entries': len(records), 'retainedSourceMeshes': len(seen_geometry), 'catalogueSourceMeshesPresent': len(used),
        'sternumPartEntries': 3, 'missingCatalogueMeshes': len(missing), 'categories': dict(Counter(r['category'] for r in records))},
    'missingSourceMeshes': [{'fileId': fid, 'sourceGroup': 'Sesamoid bone of left foot' if fid in ['FJ3266', 'FJ3270'] else 'Sesamoid bone of right foot', 'status': 'No OBJ in pinned source archive; not fabricated or counted as available'} for fid in missing],
    'transformations': {'coordinates': 'Millimetres/Z-up to metres/Y-up: (x,y,z) -> (x,z,-y) * 0.001; determinant +1 rotation plus unit conversion, matching the overview frame.',
        'topology': 'Every ordered source triangle and vertex retained for each nonduplicate payload. No additional decimation, remeshing, hole filling, pose changes or reflection.',
        'duplicate': 'Identical FJ3201 hyoid payload omitted in favour of FJ2772; both IDs are recorded on the same hyoid entry. The original overview is unchanged.',
        'display': 'Float32 GLB encoding, recalculated shading normals and neutral materials. Overview and detailed assets are mutually exclusive scenes.'},
    'authorityChecks': [
        {'source': ref, 'url': next(s['url'] for s in json.loads((OUT / 'data/sources.json').read_text()) if s['id'] == ref), 'checked': '2026-10-20', 'scope': scope}
        for ref, scope in [('spine', 'C1–C7, T1–T12 and L1–L5; names and regional numbering.'), ('thorax', 'Twelve rib pairs; three parts of one sternum; bone versus costal cartilage.'), ('arm', 'Eight carpals, five metacarpals and fourteen hand phalanges per side.'), ('leg', 'Seven tarsals, five metatarsals and fourteen toe phalanges per side.')]
    ],
    'limitations': ['201 selectable source entries are not a claim to show all 206 adult bones: the three sternum parts count separately here.',
        'No separately mapped coccyx or auditory ossicles in this packet. Four catalogue foot sesamoid meshes are absent.',
        'Upstream reduced geometry cannot support microscopic detail or invented fine landmarks; no landmark pins are added.',
        'The whole-body female coverage gap, HRA lumbar numbering issue and constructed BMFToolkit symmetry are unchanged.',
        'Independent anatomy/laterality/fidelity review, supported browser QA and Mac/iPad acceptance remain open.'],
}
write_json(OUT / 'data/male-bones-evidence.json', evidence)
print(json.dumps({'entries': len(records), 'bytes': len(payload), 'triangles': asset['triangles'], 'categories': evidence['counts']['categories'], 'duplicates': duplicate_audit}, indent=2))
