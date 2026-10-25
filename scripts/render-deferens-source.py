"""Offline projections for source QA; not browser rendering or anatomical acceptance."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];raw=(R/'dist/assets/male-deferens.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+n]);b=raw[28+n:]
def a(i):
 x=d['accessors'][i];v=d['bufferViews'][x['bufferView']];return np.frombuffer(b,dtype='<f4' if x['componentType']==5126 else '<u4',count=x['count']*(3 if x['type']=='VEC3' else 1),offset=v.get('byteOffset',0)+x.get('byteOffset',0)).reshape(-1,3)
fig,axes=plt.subplots(2,2,figsize=(10,7));fig.patch.set_facecolor('#f6f5eb')
for row,node in enumerate(d['nodes']):
 pr=d['meshes'][node['mesh']]['primitives'][0];p=a(pr['attributes']['POSITION']);f=a(pr['indices'])
 for col,(x,y) in enumerate([(0,1),(2,1)]):
  ax=axes[row,col];ax.set_facecolor('#f6f5eb');ax.add_collection(PolyCollection(p[f][:,:,[x,y]],facecolors='#d9c4b7' if row==0 else '#bacbb2',edgecolors='#65745d',linewidths=.3,alpha=.8));ax.autoscale();ax.set_aspect('equal');ax.set_xlabel('Converted '+['X','Y','Z'][x]);ax.set_ylabel('Converted '+['X','Y','Z'][y]);ax.set_title(('Left' if row==0 else 'Right')+' ductus deferens\npreserved source geometry',fontsize=11)
fig.suptitle('Two original whole-organ surfaces · offline geometry QA\nDocumented axis/unit conversion; no app registration, histology or browser WebGL acceptance',fontsize=13);fig.tight_layout(rect=(0,0,1,.9));out=R/'docs/qa/deferens-source-projections.png';out.parent.mkdir(exist_ok=True);fig.savefig(out,dpi=140);print(out)
