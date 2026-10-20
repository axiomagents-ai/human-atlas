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
b = (ROOT / 'dist/assets/open3d-limb.glb').read_bytes()
n = struct.unpack_from('<I', b, 12)[0]
j = json.loads(b[20:20+n])
start = 28+n
records = json.loads((ROOT / 'dist/data/limb.json').read_text())
def array(index, width, dtype):
    a = j['accessors'][index]
    v = j['bufferViews'][a['bufferView']]
    return np.frombuffer(b, dtype=dtype, count=a['count']*width,
        offset=start+v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, width)
geometry = {}
for node in j['nodes']:
    p = j['meshes'][node['mesh']]['primitives'][0]
    geometry[node['name']] = (array(p['attributes']['POSITION'], 3, '<f4'), array(p['indices'], 1, '<u4').reshape(-1, 3))

fig, axes = plt.subplots(1, 4, figsize=(14, 9), facecolor='#f4f3ec')
specs = [
    ('Original right-side nerves and bones', lambda r: r['group'] in ['nerve','bone'], (0, 1), 2),
    ('Selected nerves with vessel context', lambda r: r['group'] in ['nerve','bone','vessel'], (0, 1), 2),
    ('Three knee ligament bodies · back', lambda r: r['group']=='ligament' or r['id'] in ['open3d-tibia','open3d-fibula'], (0, 1), 2),
    ('Cartilage and main meniscal objects', lambda r: r['group'] in ['cartilage','meniscus'], (0, 1), 2),
]
for ax, (title, include, projection, depth_axis) in zip(axes, specs):
    polygons, colours, depths, bounds = [], [], [], []
    for record in records:
        if not include(record):
            continue
        positions, faces = geometry[record['id']]
        triangles = positions[faces]
        depth = triangles[:, :, depth_axis].mean(axis=1) * (-1 if 'back' in title else 1)
        bounds.append(positions[:,projection])
        polygons.extend(triangles[:, :, projection])
        depths.extend(depth)
        chosen = False
        normal = np.cross(triangles[:, 1]-triangles[:, 0], triangles[:, 2]-triangles[:, 0])
        normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-30)
        light = .55 + .35 * np.abs(normal[:, depth_axis])
        base = np.array([.31,.63,.48]) if chosen else np.array({'nerve':[.80,.62,.17],'muscle':[.66,.32,.26],'bone':[.85,.81,.70],'vessel':[.32,.45,.65],'ligament':[.77,.66,.43],'capsule':[.70,.62,.48],'cartilage':[.46,.68,.69],'meniscus':[.36,.59,.54]}[record['group']])
        colours.extend(np.clip(light[:, None] * base[None, :], 0, 1))
    order = np.argsort(depths)
    ax.add_collection(PolyCollection(np.asarray(polygons)[order], facecolors=np.asarray(colours)[order], edgecolors='none', rasterized=True))
    if 'knee' in title or 'Cartilage' in title:
        bounds=[geometry[r['id']][0][:,projection] for r in records if r['group'] in ['ligament','cartilage','meniscus','capsule']]
    pts = np.concatenate(bounds)
    lo, hi = pts.min(axis=0), pts.max(axis=0)
    margin = np.maximum((hi-lo)*.07, .005)
    ax.set_xlim(lo[0]-margin[0], hi[0]+margin[0])
    ax.set_ylim(lo[1]-margin[1], hi[1]+margin[1])
    ax.set_aspect('equal');ax.axis('off');ax.set_facecolor('#f4f3ec')
    ax.set_title(title, fontsize=12, color='#304e40', pad=25)
fig.suptitle('Human Atlas 0.7 · CPU source-geometry audit — NOT browser QA or medical approval', color='#304e40', fontsize=14)
fig.tight_layout(rect=(0, 0, 1, .94))
target = ROOT / 'tmp/limb-audit.png'
target.parent.mkdir(exist_ok=True)
fig.savefig(target, dpi=130, facecolor=fig.get_facecolor())
print(target)
