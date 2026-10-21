"""Six offline source projections; no browser/WebGL or scientific approval."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';records=json.loads((OUT/'data/lungs.json').read_text());geometry={}
for sex in ['female','male']:
 raw=(OUT/'assets'/(sex+'-lungs.glb')).read_bytes();n=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+n]);start=28+n
 def arr(i,width,dtype):
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(raw,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
 for node in doc['nodes']:
  p=doc['meshes'][node['mesh']]['primitives'][0];geometry[node['name']]=(arr(p['attributes']['POSITION'],3,'<f4').copy(),arr(p['indices'],1,'<u4').reshape(-1,3).copy())
colours={'segment':[.73,.58,.55],'airway':[.84,.71,.47],'cartilage':[.62,.71,.68],'hilum':[.53,.61,.59]}
lobes={'left-upper':[.79,.56,.51],'left-lower':[.57,.63,.55],'right-upper':[.78,.67,.50],'right-middle':[.68,.51,.58],'right-lower':[.56,.67,.66]}
fig,axes=plt.subplots(2,3,figsize=(16,11),facecolor='#f5f3eb')
views=[('Source lobe groups · +Z',['segment'],1),('Selected airways · +Z',['airway'],1),('Airways & cartilage · −Z',['airway','cartilage'],-1)]
for row,sex in enumerate(['female','male']):
 for col,(name,groups,direction) in enumerate(views):
  ax=axes[row,col];chosen=[r for r in records if r['reference']==sex and r['group'] in groups];polygons=[];depth=[];shades=[]
  for r in chosen:
   p,f=geometry[r['id']];tri=p[f];polygons.extend(tri[:,:,:2]*[direction,1]);depth.extend(tri[:,:,2].mean(1)*direction);normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.4*np.abs(normal[:,2]);colour=lobes[r['lobe']]if r['group']=='segment'else colours[r['group']];shades.extend(light[:,None]*colour)
  order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polygons)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
  p=np.concatenate([geometry[r['id']][0][:,:2]*[direction,1] for r in chosen]);lo,hi=p.min(0),p.max(0);margin=np.maximum((hi-lo)*.12,.003);ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(sex.title()+' · '+name,fontsize=11,color='#334e40',pad=15)
fig.suptitle('Human Atlas 0.15 · selected HRA respiratory surfaces — offline projections, not browser/WebGL or medical acceptance',fontsize=13,color='#334e40');fig.tight_layout(rect=(0,0,1,.94));target=ROOT/'tmp/lungs-audit/geometry.png';target.parent.mkdir(exist_ok=True,parents=True);fig.savefig(target,dpi=130,facecolor=fig.get_facecolor());print(target)
