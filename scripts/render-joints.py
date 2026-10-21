"""Offline source projections, not browser/WebGL/device or medical approval."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1];b=(ROOT/'dist/assets/open3d-joints.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];doc=json.loads(b[20:20+n]);start=28+n
records=json.loads((ROOT/'dist/data/joints.json').read_text())
def arr(i,width,dtype):
 a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(b,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
g={}
for node in doc['nodes']:
 pr=doc['meshes'][node['mesh']]['primitives'][0];g[node['name']]=(arr(pr['attributes']['POSITION'],3,'<f4'),arr(pr['indices'],1,'<u4').reshape(-1,3))
C={'bone':[.85,.80,.69],'cartilage':[.46,.68,.69],'labrum':[.36,.59,.54],'disc':[.57,.42,.59],'capsule':[.74,.65,.48],'ligament':[.78,.71,.55]}
specs=[('GH · source layers','gh',False),('GH · socket revealed, oblique','gh',True),('AC · source layers','ac',False),('AC · disc revealed','ac',True),('SC · source layers','sc',False),('SC · disc revealed','sc',True)]
hide={'gh':['joint-humerus','joint-humeral-cartilage'],'ac':['joint-clavicle','joint-ac-clavicular-cartilage'],'sc':['joint-clavicle','joint-sc-clavicular-cartilage']}
fig,axes=plt.subplots(2,3,figsize=(17,12),facecolor='#f4f3ec')
for ax,(title,region,reveal)in zip(axes.flatten(),specs):
 direction=np.array([-1,.12,.65]if reveal and region=='gh'else[0,0,1],dtype=float);direction/=np.linalg.norm(direction);right=np.cross([0,1,0],direction);right/=np.linalg.norm(right);up=np.cross(direction,right);basis=np.asarray([right,up]).T
 polys=[];shades=[];depth=[]
 for r in records:
  if region not in r['regions']:continue
  if reveal and(r['group']in ['capsule','ligament']or r['id']in hide[region]):continue
  p,f=g[r['id']];tri=p[f];polys.extend(tri@basis);depth.extend((tri@direction).mean(axis=1));normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.35*np.abs(normal@direction);shades.extend(light[:,None]*np.array(C[r['group']])[None,:])
 order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polys)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
 pts=np.concatenate([g[r['id']][0]@basis for r in records if region in r['regions']and r['group']!='bone']);lo,hi=pts.min(axis=0),pts.max(axis=0);margin=np.maximum((hi-lo)*.15,.004)
 ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=12,color='#304e40',pad=20);ax.set_facecolor('#f4f3ec')
fig.suptitle('Human Atlas 0.12 · source joint projections — not browser QA or medical approval',fontsize=15,color='#304e40');fig.tight_layout(rect=(0,0,1,.94));target=ROOT/'tmp/joints-audit.png';target.parent.mkdir(exist_ok=True);fig.savefig(target,dpi=135,facecolor=fig.get_facecolor());print(target)
