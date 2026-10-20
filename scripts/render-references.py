"""Orthographic source-mesh projections for asset QA; not browser screenshots."""
from pathlib import Path
import numpy as np
import trimesh
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1]

def project(name,out,size=(5,10),angle=0,cut=False):
    scene=trimesh.load(ROOT/'dist/assets'/f'{name}.glb',force='scene')
    vertices=[];faces=[];colors=[];offset=0
    for key,m in scene.geometry.items():
        base=np.array([.78,.73,.62])
        if name.startswith('eye'):
            base=np.array([.88,.85,.75]) if 'sclera' in key else np.array([.54,.69,.59]) if 'iris' in key else np.array([.82,.60,.43])
        if cut:
            m=m.slice_plane([scene.bounds.mean(axis=0)[0]+.003,0,0],[-1,0,0],cap=False)
        v=np.asarray(m.vertices)
        tri=m.faces
        a=np.radians(angle);r=np.array([[np.cos(a),0,np.sin(a)],[0,1,0],[-np.sin(a),0,np.cos(a)]])
        v=v@r.T
        t=v[tri]
        n=np.asarray(m.vertex_normals)[tri].mean(axis=1)@r.T
        n/=np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
        light=np.array([-.4,.6,1.]);light/=np.linalg.norm(light)
        shade=.43+.52*np.abs(n@light)
        colors.append(np.clip(base[None,:]*shade[:,None]+.04,0,1))
        faces.append(t)
    t=np.concatenate(faces);c=np.concatenate(colors);idx=np.argsort(t.mean(axis=1)[:,2]);t=t[idx];c=c[idx]
    fig,ax=plt.subplots(figsize=size,dpi=150);fig.patch.set_alpha(0);ax.set_facecolor('none')
    ax.add_collection(PolyCollection(t[:,:,:2],facecolors=c,edgecolors='none',antialiased=False))
    mins=t.min(axis=(0,1));maxs=t.max(axis=(0,1));center=(mins+maxs)/2;span=maxs-mins
    height=max(span[1]*1.08,span[0]*size[1]/size[0]*1.08)
    ax.set_xlim(center[0]-height*size[0]/size[1]/2,center[0]+height*size[0]/size[1]/2)
    ax.set_ylim(center[1]-height/2,center[1]+height/2);ax.set_aspect('equal');ax.axis('off')
    fig.subplots_adjust(0,0,1,1);fig.savefig(out,transparent=True);plt.close(fig)
    print(out,flush=True)

if __name__=='__main__':
    tmp=ROOT/'tmp';tmp.mkdir(exist_ok=True)
    for name in ['male-skeleton','male-skin','female-skeleton','female-skin']:
        project(name,tmp/f'{name}.png')
    project('eye-sample',ROOT/'dist/assets/eye-preview.png',size=(5,4),angle=-28,cut=True)
    from PIL import Image,ImageOps,ImageDraw
    images=[]
    for name in ['male-skeleton','male-skin','female-skeleton','female-skin']:
        im=Image.open(tmp/f'{name}.png').convert('RGBA');im.thumbnail((320,640))
        tile=Image.new('RGB',(330,690),'#f3f3eb');tile.paste(im,((330-im.width)//2,35),im)
        ImageDraw.Draw(tile).text((15,12),name,fill='#315f54');images.append(tile)
    sheet=Image.new('RGB',(1320,690),'white')
    for i,im in enumerate(images):sheet.paste(im,(i*330,0))
    sheet.save(tmp/'asset-review.jpg')
