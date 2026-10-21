"""Offline source projections only, not browser/device or medical approval."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1];b=(ROOT/'dist/assets/open3d-upper.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];doc=json.loads(b[20:20+n]);start=28+n
r=json.loads((ROOT/'dist/data/upper.json').read_text())
def arr(i,width,dtype):
 a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(b,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
g={}
for node in doc['nodes']:
 p=doc['meshes'][node['mesh']]['primitives'][0];g[node['name']]=(arr(p['attributes']['POSITION'],3,'<f4'),arr(p['indices'],1,'<u4').reshape(-1,3))
colours={'plexus':[.69,.55,.15],'nerve':[.77,.63,.26],'bone':[.85,.80,.69],'muscle':[.65,.34,.29],'artery':[.71,.29,.26],'vein':[.29,.44,.63]}
major=['upper-axillary','upper-musculocutaneous','upper-median','upper-radial','upper-ulnar','upper-median-lateral-root','upper-median-medial-root','upper-lateral-cord','upper-medial-cord','upper-posterior-cord']
specs=[
 ('Plexus · clavicle hidden',lambda x:x['group']in ['plexus','nerve','bone','artery'] and x['id']!='upper-clavicle',lambda x:x['group']=='plexus',False),
 ('Five major nerves · full source extents',lambda x:x['id']in major or x['group']=='bone',lambda x:x['id']in major,False),
 ('Deep arm · five overlying objects hidden',lambda x:x['group']in ['plexus','nerve','bone','artery','muscle'] and x['id']not in ['upper-deltoid','upper-pectoralis-major','upper-pectoralis-minor','upper-biceps-long','upper-biceps-short'],lambda x:x['group']in ['plexus','muscle'],False),
 ('All selected neural objects · back',lambda x:x['group']in ['plexus','nerve','bone'],lambda x:x['group']in ['plexus','nerve'],True),
]
fig,axes=plt.subplots(1,4,figsize=(17,10),facecolor='#f4f3ec')
for ax,(title,include,frame,back)in zip(axes,specs):
 polys=[];shades=[];depth=[]
 for x in r:
  if not include(x):continue
  p,f=g[x['id']];tri=p[f];xy=tri[:,:,[0,1]].copy();xy[:,:,0]*=-1 if back else 1;polys.extend(xy);depth.extend(tri[:,:,2].mean(axis=1)*(-1 if back else 1))
  normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.35*np.abs(normal[:,2]);shades.extend(light[:,None]*np.asarray(colours[x['group']])[None,:])
 order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polys)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
 pts=np.concatenate([g[x['id']][0][:,[0,1]]for x in r if frame(x)]).copy();pts[:,0]*=-1 if back else 1;lo,hi=pts.min(axis=0),pts.max(axis=0);margin=np.maximum((hi-lo)*.18,.006)
 ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=11,color='#304e40',pad=20);ax.set_facecolor('#f4f3ec')
fig.suptitle('Human Atlas 0.11 · original-right upper-limb source projections — not browser QA or medical approval',fontsize=14,color='#304e40');fig.tight_layout(rect=(0,0,1,.94));p=ROOT/'tmp/upper-audit.png';p.parent.mkdir(exist_ok=True);fig.savefig(p,dpi=140,facecolor=fig.get_facecolor());print(p)
