"""Static, visibility-matched orthographic projections of retained source geometry."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];raw=(R/'dist/assets/female-sternum.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+n]);b=raw[28+n:]
def array(i):
 a=d['accessors'][i];v=d['bufferViews'][a['bufferView']];return np.frombuffer(b,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*(3 if a['type']=='VEC3' else 1),offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,3)
objects=[]
for node in d['nodes']:
 p=d['meshes'][node['mesh']]['primitives'][0];objects.append((array(p['attributes']['POSITION']),array(p['indices'])))
allpoints=np.concatenate([x[0] for x in objects]);lo=allpoints.min(0);hi=allpoints.max(0);margin=(hi-lo)*.1
for key,indices in [('sternum',[0]),('qualified',[1]),('comparison',[0,1])]:
 fig,axs=plt.subplots(1,2,figsize=(6.5,4.7));fig.patch.set_facecolor('#eeeee7')
 for ax,(x,y),title in zip(axs,[(0,1),(2,1)],['Front · X / Y','Side · Z / Y']):
  ax.set_facecolor('#eeeee7')
  for i in indices:
   p,f=objects[i];ax.add_collection(PolyCollection(p[f][:,:,[x,y]],facecolors=['#c9988b','#d2bd87'][i],edgecolors='#65745d',linewidths=.12,alpha=.9,rasterized=True))
  ax.set_xlim(lo[x]-margin[x],hi[x]+margin[x]);ax.set_ylim(lo[y]-margin[y],hi[y]+margin[y]);ax.set_aspect('equal');ax.set_title(title,fontsize=10,color='#53624e');ax.set_xticks([]);ax.set_yticks([])
  for spine in ax.spines.values():spine.set_visible(False)
 fig.text(.5,.035,'Original source frame · same bounds in every preset',ha='center',fontsize=9,color='#53624e');fig.subplots_adjust(left=.04,right=.97,bottom=.08,top=.92,wspace=.08)
 out=R/'dist/assets'/('sternum-'+key+'.png');fig.savefig(out,dpi=100,optimize=True) if False else fig.savefig(out,dpi=100);plt.close(fig);print(out,out.stat().st_size)
