"""Four offline source projections; no browser/WebGL or scientific approval."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';records=json.loads((OUT/'data/uterus.json').read_text());geometry={}
for sex in ['female']:
 raw=(OUT/'assets'/(sex+'-uterus.glb')).read_bytes();n=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+n]);start=28+n
 def arr(i,width,dtype):
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(raw,dtype=dtype,count=a['count']*width,offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
 for node in doc['nodes']:
  p=doc['meshes'][node['mesh']]['primitives'][0];geometry[node['name']]=(arr(p['attributes']['POSITION'],3,'<f4').copy(),arr(p['indices'],1,'<u4').reshape(-1,3).copy())
colours={'uterus':[.83,.72,.67],'cervix':[.79,.63,.56],'tubes':[.71,.77,.65],'unresolved':[.82,.74,.53]}
fig,axes=plt.subplots(2,3,figsize=(15,9),facecolor='#f5f3eb')
views=[('Default16 labelled objects · +Z',['uterus','cervix','tubes'],1),('Anterior source wall · +Z',['id:ut-female-u-7'],1),('Posterior source wall · −Z',['id:ut-female-u-6'],-1),('Cervical source objects · −Z',['cervix'],-1),('Tube source objects · +Z',['tubes'],1),('Unidentified source object · +Z',['unresolved'],1)]
for ax,(name,groups,direction) in zip(axes.flat,views):
  sex='female'
  chosen=[r for r in records if r['reference']==sex and (r['group'] in groups or 'id:'+r['id'] in groups) and (not name.startswith('Default') or r['wallVariant']!='anterior')];polygons=[];depth=[];shades=[]
  for r in chosen:
   p,f=geometry[r['id']];tri=p[f];polygons.extend(tri[:,:,:2]*[direction,1]);depth.extend(tri[:,:,2].mean(1)*direction);normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.4*np.abs(normal[:,2]);colour=colours[r['group']];shades.extend(light[:,None]*colour)
  order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polygons)[order],facecolors=np.asarray(shades)[order],edgecolors='none',rasterized=True))
  p=np.concatenate([geometry[r['id']][0][:,:2]*[direction,1] for r in chosen]);lo,hi=p.min(0),p.max(0);margin=np.maximum((hi-lo)*.12,.003);ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');ax.set_title(name,fontsize=11,color='#334e40',pad=15)
fig.suptitle('Human Atlas 0.30 · source uterus/tube assembly — offline projections, not browser/WebGL or medical acceptance',fontsize=13,color='#334e40');fig.tight_layout(rect=(0,0,1,.94));target=ROOT/'tmp/uterus-audit/geometry.png';target.parent.mkdir(exist_ok=True,parents=True);fig.savefig(target,dpi=130,facecolor=fig.get_facecolor());print(target)
