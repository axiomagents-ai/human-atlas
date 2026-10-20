"""CPU-only source asset audit, not a browser screenshot or medical review."""
from pathlib import Path
import json
import struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

ROOT = Path(__file__).resolve().parents[1]
b = (ROOT / 'dist/assets/female-knee.glb').read_bytes()
length = struct.unpack_from('<I', b, 12)[0]
j = json.loads(b[20:20+length]); start = 28+length
records = json.loads((ROOT / 'dist/data/knee.json').read_text())
def array(index, width, dtype):
    a = j['accessors'][index]; v = j['bufferViews'][a['bufferView']]
    return np.frombuffer(b, dtype=dtype, count=a['count']*width,
        offset=start+v.get('byteOffset', 0)+a.get('byteOffset', 0)).reshape(-1, width)
geometry = {}
for node in j['nodes']:
    p = j['meshes'][node['mesh']]['primitives'][0]
    geometry[node['name']] = (array(p['attributes']['POSITION'], 3, '<f4'), array(p['indices'], 1, '<u4').reshape(-1, 3))
colours = {'bone': [.85, .78, .65], 'cartilage': [.48, .68, .64], 'meniscus': [.77, .51, .34], 'attachment': [.65, .34, .52]}
soft = np.concatenate([geometry[r['id']][0] for r in records if r['tissue'] in ['cartilage', 'meniscus']])
fig, axes = plt.subplots(1, 3, figsize=(15, 9), facecolor='#f4f3ec')
for ax, title, include, close in zip(axes,
    ['Full supplied extent (regional bones)', 'Knee close-up (camera crop only)', 'Bones hidden; patches are NOT ligaments'],
    [lambda r: r['tissue'] != 'attachment', lambda r: r['tissue'] != 'attachment', lambda r: r['tissue'] != 'bone'],
    [False, True, True]):
    polygons, color, depths, bounds = [], [], [], []
    for r in records:
        if not include(r): continue
        v, f = geometry[r['id']]; t = v[f]; bounds.append(v)
        normal = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]); normal /= np.maximum(np.linalg.norm(normal, axis=1, keepdims=True), 1e-30)
        light = .6+.35*np.abs(normal[:, 2])
        polygons.extend(t[:, :, [0, 1]]); color.extend(np.array(colours[r['tissue']])[None, :]*light[:, None]); depths.extend(t[:, :, 2].mean(axis=1))
    order = np.argsort(depths)
    ax.add_collection(PolyCollection(np.asarray(polygons)[order], facecolors=np.asarray(color)[order], edgecolors='none', rasterized=True))
    points = soft if close else np.concatenate(bounds)
    lo, hi = points[:, [0, 1]].min(axis=0), points[:, [0, 1]].max(axis=0)
    mid = (lo+hi)/2; span = np.maximum(hi-lo, .06)*(1.9 if close else 1.12)
    ax.set_xlim(mid[0]-span[0]/2, mid[0]+span[0]/2); ax.set_ylim(mid[1]-span[1]/2, mid[1]+span[1]/2)
    ax.set_aspect('equal'); ax.axis('off'); ax.set_title(title, fontsize=11, color='#304e40')
fig.suptitle('Human Atlas 0.4.1 — CPU source-frame projection only; no browser test or medical approval', fontsize=13, color='#304e40')
fig.tight_layout(rect=(0, 0, 1, .96)); target=ROOT/'tmp/knee-audit.png'; target.parent.mkdir(exist_ok=True)
fig.savefig(target, dpi=130, facecolor=fig.get_facecolor()); print(target)
