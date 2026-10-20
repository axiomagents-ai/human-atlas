"""CPU mesh/landmark projections for asset QA, never browser screenshots."""
from pathlib import Path
import json
import numpy as np
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection

ROOT=Path(__file__).resolve().parents[1]
scene=trimesh.load(ROOT/'dist/assets/female-lower-body.glb',force='scene')
records=json.loads((ROOT/'dist/data/lower-body.json').read_text())
fig,axes=plt.subplots(1,3,figsize=(12,8),dpi=150)
fig.set_facecolor('#f6f5f1')
groups=[('Whole lower body',list(scene.geometry),False),
        ('Right femur · source landmarks',['lower-femurr'],True),
        ('Right foot · individual source bones',[r['id'] for r in records if r['side']=='right' and r['region'].startswith('Foot')],False)]
for ax,(title,ids,pins) in zip(axes,groups):
    triangles=[];colors=[]
    angle=-25 if not pins else -12
    a=np.radians(angle);rot=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
    for i,identifier in enumerate(ids):
        mesh=scene.geometry[identifier]
        t=np.asarray(mesh.vertices)[mesh.faces]@rot.T
        normal=np.asarray(mesh.vertex_normals)[mesh.faces].mean(axis=1)@rot.T
        normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-12)
        light=np.array([-.4,.6,1.]);light/=np.linalg.norm(light)
        shade=.4+.55*np.abs(normal@light)
        base=np.array([.8,.75,.64]) if len(ids)>1 else np.array([.49,.66,.59])
        triangles.append(t);colors.append(np.clip(base*shade[:,None]+.05,0,1))
    t=np.concatenate(triangles);c=np.concatenate(colors);order=np.argsort(t.mean(axis=1)[:,2])
    ax.add_collection(PolyCollection(t[order,:,:2],facecolors=c[order],edgecolors='none',antialiased=False))
    lo=t.min(axis=(0,1));hi=t.max(axis=(0,1));center=(hi+lo)/2
    span=hi-lo;h=max(span[1],span[0]*1.7)*1.12
    ax.set_xlim(center[0]-h/3.4,center[0]+h/3.4);ax.set_ylim(center[1]-h/2,center[1]+h/2)
    if pins:
        for p in next(r for r in records if r['id']==ids[0])['landmarks']:
            v=np.array(p['position'])@rot.T
            ax.scatter(v[0],v[1],s=28,c='#b85435',edgecolors='white',zorder=5)
            ax.annotate(p['id'],v[:2],xytext=(8,4),textcoords='offset points',fontsize=7,color='#673d2e')
    ax.set_title(title,fontsize=11,color='#315f54',pad=15);ax.set_aspect('equal');ax.axis('off')
fig.suptitle('Human Atlas · source geometry audit · symmetrized female reference',fontsize=14,color='#24302e')
fig.text(.5,.02,'CPU projections of imported meshes. Landmark pins are source vertices; anatomical approval and browser QA remain open.',ha='center',fontsize=9,color='#666666')
fig.tight_layout(rect=(0,.04,1,.95))
(ROOT/'tmp').mkdir(exist_ok=True)
fig.savefig(ROOT/'tmp/lower-body-asset-review.png')
print(ROOT/'tmp/lower-body-asset-review.png')
