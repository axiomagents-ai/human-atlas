"""Six offline source projections; no browser/WebGL or scientific approval."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';records=json.loads((OUT/'data/urinary.json').read_text());geometry={}
for sex in ['female','male']:
 raw=(OUT/'assets'/(sex+'-urinary.glb')).read_bytes();n=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+n]);start=28+n
 def arr(i,width,dtype):
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(raw,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
 for node in doc['nodes']:
  p=doc['meshes'][node['mesh']]['primitives'][0];geometry[node['name']]=(arr(p['attributes']['POSITION'],3,'<f4').copy(),arr(p['indices'],1,'<u4').reshape(-1,3).copy())
colours={'cover':[.70,.46,.40],'cortex':[.79,.61,.49],'medulla':[.73,.36,.33],'drainage':[.84,.72,.47],'bladder':[.70,.54,.60],'region':[.44,.64,.62]}
fig,axes=plt.subplots(2,3,figsize=(16,12),facecolor='#f5f3eb')
for row,sex in enumerate(['female','male']):
 for col,view in enumerate(['surface','layers','drainage']):
  ax=axes[row,col];local=[r for r in records if r['reference']==sex];chosen=[]
  for r in local:
   if view=='surface' and(r['group']not in ['cover','bladder','drainage']or r['role']in ['outer-cortex','minor-calyx','major-calyx','pelvis','trigone']):continue
   if view=='layers' and(r['region']!='left'or r['group']not in ['cortex','medulla','drainage']):continue
   if view=='drainage' and(r['group']not in ['medulla','drainage','bladder']or r['role']=='pyramid'or r['labelConflict']):continue
   chosen.append(r)
  polygons=[];depth=[];shades=[]
  for r in chosen:
   p,f=geometry[r['id']];tri=p[f];polygons.extend(tri[:,:,:2]);depth.extend(tri[:,:,2].mean(1));normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.4*np.abs(normal[:,2]);shades.extend(light[:,None]*colours[r['group']])
  order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polygons)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
  framing=[r for r in local if view!='layers'or(r['region']=='left'and r['role']!='ureter')];p=np.concatenate([geometry[r['id']][0][:,:2] for r in framing]);lo,hi=p.min(0),p.max(0);margin=np.maximum((hi-lo)*.1,.003);ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(sex.title()+' · '+{'surface':'organ surfaces','layers':'left kidney layers','drainage':'collecting surfaces'}[view],fontsize=12,color='#334e40',pad=15)
fig.suptitle('Human Atlas 0.13 · original HRA urinary projections — not browser QA or medical approval',fontsize=15,color='#334e40');fig.tight_layout(rect=(0,0,1,.95));target=ROOT/'tmp/urinary-audit/geometry.png';target.parent.mkdir(exist_ok=True,parents=True);fig.savefig(target,dpi=130,facecolor=fig.get_facecolor());print(target)
