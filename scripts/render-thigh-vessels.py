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
b = (ROOT / 'dist/assets/male-thigh.glb').read_bytes()
n = struct.unpack_from('<I', b, 12)[0]
j = json.loads(b[20:20+n])
start = 28+n
records = json.loads((ROOT / 'dist/data/thigh.json').read_text())
def array(index, width, dtype):
    a = j['accessors'][index]
    v = j['bufferViews'][a['bufferView']]
    return np.frombuffer(b, dtype=dtype, count=a['count']*width,
        offset=start+v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, width)
geometry = {}
for node in j['nodes']:
    p = j['meshes'][node['mesh']]['primitives'][0]
    geometry[node['name']] = (array(p['attributes']['POSITION'], 3, '<f4'), array(p['indices'], 1, '<u4').reshape(-1, 3))

fig, axes = plt.subplots(1, 4, figsize=(15, 9), facecolor='#f4f3ec')
specs = [
    ('Arteries and veins · source-frame front', lambda r: r['group'] in ['artery','vein','bone'], (0, 1), 2),
    ('Selected arteries · source-frame front', lambda r: r['group'] in ['artery','bone'], (0, 1), 2),
    ('Selected veins · source-frame front', lambda r: r['group'] in ['vein','bone'], (0, 1), 2),
    ('Full supplied great saphenous extent', lambda r: r['sourceConcept']=='FMA21379' or r['group']=='bone', (0, 1), 2),
]
for ax, (title, include, projection, depth_axis) in zip(axes, specs):
    polygons, colours, depths, bounds = [], [], [], []
    for record in records:
        if not include(record):
            continue
        positions, faces = geometry[record['id']]
        triangles = positions[faces]
        depth = triangles[:, :, depth_axis].mean(axis=1) * (-1 if 'back' in title else 1)
        if record['group'] != 'bone' and 'Full supplied' in title: bounds.append(positions[:, projection])
        polygons.extend(triangles[:, :, projection])
        depths.extend(depth)
        chosen = record['sourceConcept'] == 'FMA38934' and 'Deep anterior' in title
        normal = np.cross(triangles[:, 1]-triangles[:, 0], triangles[:, 2]-triangles[:, 0])
        normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-30)
        light = .55 + .35 * np.abs(normal[:, depth_axis])
        base = np.array([.31,.63,.48]) if chosen else np.array({'anterior':[.67,.32,.26],'medial':[.68,.46,.33],'posterior':[.55,.31,.39],'bone':[.85,.81,.70],'artery':[.76,.24,.20],'vein':[.26,.43,.72]}[record['group']])
        colours.extend(np.clip(light[:, None] * base[None, :], 0, 1))
    order = np.argsort(depths)
    ax.add_collection(PolyCollection(np.asarray(polygons)[order], facecolors=np.asarray(colours)[order], edgecolors='none', rasterized=True))
    if 'Full supplied' not in title:
        bounds=[geometry[r['id']][0][:,projection] for r in records if r['group'] in ['anterior','medial','posterior']]
    pts = np.concatenate(bounds)
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    margin = np.maximum((hi-lo)*.07, .005)
    ax.set_xlim(lo[0]-margin[0], hi[0]+margin[0])
    ax.set_ylim(lo[1]-margin[1], hi[1]+margin[1])
    ax.set_aspect('equal');ax.axis('off');ax.set_facecolor('#f4f3ec')
    ax.set_title(title, fontsize=12, color='#304e40', pad=25)
fig.suptitle('Human Atlas 0.6 · CPU source-geometry audit — NOT browser QA or medical approval', color='#304e40', fontsize=14)
fig.tight_layout(rect=(0, 0, 1, .94))
target = ROOT / 'tmp/thigh-vessels-audit.png'
target.parent.mkdir(exist_ok=True)
fig.savefig(target, dpi=130, facecolor=fig.get_facecolor())
print(target)
