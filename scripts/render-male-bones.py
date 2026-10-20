"""CPU-only geometry audit. These projections are not browser-test evidence."""
from pathlib import Path
import json
import struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

ROOT = Path(__file__).resolve().parents[1]
b = (ROOT / 'dist/assets/male-bones.glb').read_bytes()
n = struct.unpack_from('<I', b, 12)[0]
j = json.loads(b[20:20+n])
start = 28+n
records = json.loads((ROOT / 'dist/data/male-bones.json').read_text())
def array(index, width, dtype):
    a = j['accessors'][index]
    v = j['bufferViews'][a['bufferView']]
    return np.frombuffer(b, dtype=dtype, count=a['count']*width,
        offset=start+v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, width)
geometry = {}
for node in j['nodes']:
    p = j['meshes'][node['mesh']]['primitives'][0]
    geometry[node['name']] = (array(p['attributes']['POSITION'], 3, '<f4'), array(p['indices'], 1, '<u4').reshape(-1, 3))

fig, axes = plt.subplots(1, 4, figsize=(16, 10), facecolor='#f4f3ec')
specs = [
    ('Whole-body source frame', lambda r: True, (0, 1), 2),
    ('24 individual vertebrae', lambda r: r['category'] == 'Vertebra', (0, 1), 2),
    ('Left hand · 27 entries', lambda r: r['overviewId'] == 'left-hand', (0, 1), 2),
    ('Right foot · 26 entries', lambda r: r['overviewId'] == 'right-foot', (0, 2), 1),
]
for ax, (title, include, projection, depth_axis) in zip(axes, specs):
    polygons, colours, depths, bounds = [], [], [], []
    for record in records:
        if not include(record):
            continue
        positions, faces = geometry[record['id']]
        triangles = positions[faces]
        depth = triangles[:, :, depth_axis].mean(axis=1)
        bounds.append(positions[:, projection])
        polygons.extend(triangles[:, :, projection])
        depths.extend(depth)
        chosen = record['sourceConcept'] in ['FMA12525', 'FMA24436', 'FMA24482']
        normal = np.cross(triangles[:, 1]-triangles[:, 0], triangles[:, 2]-triangles[:, 0])
        normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-30)
        light = .55 + .35 * np.abs(normal[:, depth_axis])
        base = np.array([.31, .53, .43]) if chosen else np.array([.82, .75, .62])
        colours.extend(np.clip(light[:, None] * base[None, :], 0, 1))
    order = np.argsort(depths)
    ax.add_collection(PolyCollection(np.asarray(polygons)[order], facecolors=np.asarray(colours)[order], edgecolors='none', rasterized=True))
    pts = np.concatenate(bounds)
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    margin = np.maximum((hi-lo)*.07, .005)
    ax.set_xlim(lo[0]-margin[0], hi[0]+margin[0])
    ax.set_ylim(lo[1]-margin[1], hi[1]+margin[1])
    ax.set_aspect('equal');ax.axis('off');ax.set_facecolor('#f4f3ec')
    ax.set_title(title, fontsize=12, color='#304e40', pad=25)
fig.suptitle('Human Atlas 0.4 · CPU source-geometry audit — NOT browser QA or medical approval', color='#304e40', fontsize=14)
fig.tight_layout(rect=(0, 0, 1, .94))
target = ROOT / 'tmp/male-bones-audit.png'
target.parent.mkdir(exist_ok=True)
fig.savefig(target, dpi=130, facecolor=fig.get_facecolor())
print(target)
