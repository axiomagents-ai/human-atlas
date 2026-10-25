"""Full selected-source projections for internal geometry QA; no browser/scientific acceptance."""
from pathlib import Path
import json,struct
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];raw=(R/'dist/assets/male-prostate.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+n]);b=raw[28+n:]
def arr(i):
 a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];w=3 if a['type']=='VEC3' else 1
 return np.frombuffer(b,dtype='<f4' if a['componentType']==5126 else '<u4',count=a['count']*w,offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,3)
colours={'zones':'#d4bbab','ends':'#c8b89b','ducts':'#bacbb2','landmarks':'#c5b8cc','unidentified':'#d2bd87'}
fig,axes=plt.subplots(2,3,figsize=(14,9));fig.patch.set_facecolor('#f6f5eb')
views=[('Recognized13 · source X/Y',lambda n:n['extras']['tissue_group']!='unidentified',0,1),('Recognized13 · source Z/Y',lambda n:n['extras']['tissue_group']!='unidentified',2,1),('Zones and stroma only',lambda n:n['extras']['tissue_group']=='zones',0,1),('Duct + unidentified object\n15 components each',lambda n:n['extras']['tissue_group'] in ['ducts','unidentified'],0,1),('Source apex/base patches',lambda n:n['extras']['tissue_group']=='ends',0,1),('Utricle/verumontanum source objects',lambda n:n['extras']['tissue_group']=='landmarks',0,1)]
for ax,(title,choose,x,y) in zip(axes.flat,views):
 ax.set_facecolor('#f6f5eb')
 for node in doc['nodes']:
  if not choose(node):continue
  pr=doc['meshes'][node['mesh']]['primitives'][0];p=arr(pr['attributes']['POSITION']);f=arr(pr['indices']);ax.add_collection(PolyCollection(p[f][:,:,[x,y]],facecolors=colours[node['extras']['tissue_group']],edgecolors='#65745d',linewidths=.12,alpha=.7))
 ax.autoscale();ax.set_aspect('equal');ax.set_xlabel('Source '+['X','Y','Z'][x]);ax.set_ylabel('Source '+['X','Y','Z'][y]);ax.set_title(title,fontsize=11);ax.locator_params(axis='x',nbins=4);ax.tick_params(labelsize=9)
fig.suptitle('Current HRA v1.2 · fourteen unchanged source objects\nOffline projections: original coordinates, no app joining/repair or browser WebGL acceptance',fontsize=15);fig.tight_layout(rect=(0,0,1,.91));out=R/'docs/qa/prostate-source-projections.png';fig.savefig(out,dpi=130);print(out)
