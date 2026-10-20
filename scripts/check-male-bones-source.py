"""Independent full-payload check against pinned source OBJ coordinates/topology.

Usage: python scripts/check-male-bones-source.py /absolute/bp3d-source
This is not a browser or scientific-approval test.
"""
from pathlib import Path
import hashlib
import json
import re
import struct
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SRC = Path(sys.argv[1])
records = json.loads((ROOT / 'dist/data/male-bones.json').read_text())
evidence = json.loads((ROOT / 'dist/data/male-bones-evidence.json').read_text())
payload = (ROOT / 'dist/assets/male-bones.glb').read_bytes()
json_length = struct.unpack_from('<I', payload, 12)[0]
document = json.loads(payload[20:20 + json_length])
binary_start = 28 + json_length
archive_path = SRC / 'partof_BP3D_4.0_obj_99.zip'
assert hashlib.sha256(archive_path.read_bytes()).hexdigest() == next(d['sha256'] for d in evidence['inputs'] if d['file'].endswith('.zip'))
archive = zipfile.ZipFile(archive_path)
files = {Path(n).stem: n for n in archive.namelist() if n.endswith('.obj')}

def actual(accessor_id, item_bytes):
    acc = document['accessors'][accessor_id]
    view = document['bufferViews'][acc['bufferView']]
    assert 'byteStride' not in view
    offset = binary_start + view.get('byteOffset', 0) + acc.get('byteOffset', 0)
    return payload[offset:offset + acc['count'] * item_bytes]

def original(fid):
    raw = archive.read(files[fid])
    text = raw.decode()
    assert '# File ID : ' + fid in text
    vertices = re.findall(r'^v\s+([^\r\n]+)', text, re.MULTILINE)
    faces = re.findall(r'^f\s+([^\r\n]+)', text, re.MULTILINE)
    xyz = bytearray()
    for row in vertices:
        x, y, z = map(float, row.split())
        xyz.extend(struct.pack('<fff', x / 1000, z / 1000, -y / 1000))
    indices = bytearray()
    for row in faces:
        values = row.split()
        assert len(values) == 3
        indices.extend(struct.pack('<III', *(int(v.split('/')[0]) - 1 for v in values)))
    return bytes(xyz), bytes(indices), hashlib.sha256(raw).hexdigest()

total_vertices = total_triangles = 0
for record in records:
    node = next(n for n in document['nodes'] if n['name'] == record['id'])
    assert not any(k in node for k in ['matrix', 'translation', 'rotation', 'scale'])
    primitives = document['meshes'][node['mesh']]['primitives']
    assert len(primitives) == 1
    primitive = primitives[0]
    assert len(record['sourceMeshes']) == 1
    fid = record['sourceMeshes'][0]
    xyz, indices, source_hash = original(fid)
    assert source_hash == next(d['sha256'] for d in record['sourceObjects'] if d['fileId'] == fid)
    assert actual(primitive['attributes']['POSITION'], 12) == xyz, ('Source positions changed', record['id'])
    assert actual(primitive['indices'], 4) == indices, ('Source triangle topology/order changed', record['id'])
    assert len(xyz) == record['vertices'] * 12
    assert len(indices) == record['triangles'] * 12
    total_vertices += record['vertices']
    total_triangles += record['triangles']
for duplicate in evidence['duplicateGeometry']:
    retained = original(duplicate['retained'])
    omitted = original(duplicate['excluded'])
    assert retained[:2] == omitted[:2], 'Deduplication requires exact original vertex and ordered-face identity'
assert len(records) == 201
assert total_triangles == evidence['asset']['triangles']
report = {'status': 'passed', 'release': '0.4.0', 'checkedOn': '2026-10-20',
    'assetSHA256': hashlib.sha256(payload).hexdigest(),
    'sourceArchiveSHA256': hashlib.sha256(archive_path.read_bytes()).hexdigest(),
    'entries': len(records), 'verticesCompared': total_vertices,
    'trianglesCompared': total_triangles, 'comparison': 'Every original OBJ vertex and ordered triangle, after only documented unit/axis conversion and Float32 encoding.',
    'duplicateSourcePayloadsVerified': len(evidence['duplicateGeometry']),
    'browserTested': False, 'medicalApproval': False,
    'limitations': ['Not browser QA', 'Not independent anatomical approval']}
(ROOT / 'dist/data/male-bones-source-check.json').write_text(json.dumps(report, indent=2) + '\n')
print(json.dumps(report, indent=2))
