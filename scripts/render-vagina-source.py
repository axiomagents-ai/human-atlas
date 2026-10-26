"""Offline projections of both exact source objects; no anatomical/browser acceptance."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];raw=(R/'dist/assets/female-vagina.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];d=json.loads(raw[20:20+n]);b=raw[28+n:]
def a(i):
 x=d['accessors'][i];v=d['bufferViews'][x['bufferView']];return np.frombuffer(b,dtype='<f4' if x['componentType']==5126 else '<u4',count=x['count']*(3 if x['type']=='VEC3' else 1),offset=v.get('byteOffset',0)+x.get('byteOffset',0)).reshape(-1,3)
fig,axs=plt.subplots(1,2,figsize=(10,5));axes=[axs];fig.patch.set_facecolor('#f6f5eb')
for row,node in enumerate(d['nodes']):
 pr=d['meshes'][node['mesh']]['primitives'][0];p=a(pr['attributes']['POSITION']);f=a(pr['indices'])
 for col,(x,y) in enumerate([(0,1),(2,1)]):
  ax=axes[row][col];ax.set_facecolor('#f6f5eb');ax.add_collection(PolyCollection(p[f][:,:,[x,y]],facecolors='#d4bbab',edgecolors='#65745d',linewidths=.25,alpha=.8));ax.autoscale();ax.set_aspect('equal');ax.set_xlabel('Source '+['X','Y','Z'][x]);ax.set_ylabel('Source '+['X','Y','Z'][y]);ax.set_title('Identified vaginal source surface'+'\nOriginal open/disconnected surface',fontsize=11);ax.locator_params(axis='x',nbins=4);ax.tick_params(labelsize=9)
fig.suptitle('Vagina source selection · HRA united-female v1.10\nOriginal coordinates · 138 boundary edges · two components\nComputational projections only; no anatomical or WebGL acceptance',fontsize=12);fig.tight_layout(rect=(0,0,1,.85));out=R/'docs/qa/vagina-source-projections.png';fig.savefig(out,dpi=135);print(out)
