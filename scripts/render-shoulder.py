"""Offline source-geometry projections; not browser/device or medical approval."""
from pathlib import Path
import json, struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1]
b=(ROOT/'dist/assets/male-shoulder.glb').read_bytes();n=struct.unpack_from('<I',b,12)[0];doc=json.loads(b[20:20+n]);start=28+n
records=json.loads((ROOT/'dist/data/shoulder.json').read_text())
def array(index,width,dtype):
 a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']]
 return np.frombuffer(b,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
geometry={}
for node in doc['nodes']:
 p=doc['meshes'][node['mesh']]['primitives'][0]
 geometry[node['name']]=(array(p['attributes']['POSITION'],3,'<f4'),array(p['indices'],1,'<u4').reshape(-1,3))
colours={'deltoid':[.72,.42,.33],'cuff':[.61,.36,.42],'anterior':[.68,.35,.29],'posterior':[.55,.39,.36],'other':[.64,.48,.31],'bone':[.85,.78,.65],'artery':[.73,.31,.28],'vein':[.31,.49,.68]}
specs=[('All selected muscles · front',lambda r:r['group']not in ['artery','vein'],False),('Cuff · source-frame back',lambda r:r['group']in ['cuff','bone'],True),('Deep anterior · biceps heads hidden',lambda r:r['group']in ['anterior','bone'] and r['sourceConcept']not in ['FMA37684','FMA37686'],False),('Deep posterior · medial head revealed',lambda r:r['group']in ['posterior','other','bone'] and r['sourceConcept']not in ['FMA37697','FMA37699'],True)]
def render_set(specs,target,vessel=False):
 fig,axes=plt.subplots(1,4,figsize=(17,9),facecolor='#f4f3ec')
 for ax,(title,include,back)in zip(axes,specs):
  polygons=[];shades=[];depths=[]
  for r in records:
   if not include(r):continue
   p,f=geometry[r['id']];tri=p[f];xy=tri[:,:,[0,1]].copy();xy[:,:,0]*=-1 if back else 1
   polygons.extend(xy);depths.extend(tri[:,:,2].mean(axis=1)*(-1 if back else 1))
   normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30)
   light=.55+.35*np.abs(normal[:,2]);base=np.array([.31,.63,.48])if r['sourceConcept']=='FMA37695'and 'Deep posterior'in title else np.array(colours[r['group']])
   shades.extend(light[:,None]*base[None,:])
  order=np.argsort(depths);ax.add_collection(PolyCollection(np.asarray(polygons)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
  if 'Full extent'in title:
   frame=[r for r in records if include(r)]
  elif vessel:
   frame=[r for r in records if r['group']not in ['bone','artery','vein']]
  else:
   frame=[r for r in records if include(r) and (r['group']!='bone' or ('Cuff'in title and r['sourceConcept']in ['FMA13322','FMA13395']))]
  pts=np.concatenate([geometry[r['id']][0][:,[0,1]]for r in frame]).copy();pts[:,0]*=-1 if back else 1
  lo,hi=pts.min(axis=0),pts.max(axis=0);margin=np.maximum((hi-lo)*.1,.006)
  ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=11,color='#304e40',pad=20);ax.set_facecolor('#f4f3ec')
 fig.suptitle('Human Atlas 0.10 · source-geometry projections — not browser QA or medical approval',fontsize=14,color='#304e40')
 fig.tight_layout(rect=(0,0,1,.94));target.parent.mkdir(exist_ok=True);fig.savefig(target,dpi=140,facecolor=fig.get_facecolor());plt.close(fig);print(target)
render_set(specs,ROOT/'tmp/shoulder-audit.png')
vessels=[
 ('Selected arteries · front',lambda r:r['group']in ['artery','bone'],False),
 ('Selected veins · front',lambda r:r['group']in ['vein','bone'],False),
 ('Vessels · source-frame back',lambda r:r['group']in ['artery','vein','bone'],True),
 ('Full extent · selected veins & bones',lambda r:r['group']in ['vein','bone'],False),
]
render_set(vessels,ROOT/'tmp/shoulder-vessels-audit.png',True)
