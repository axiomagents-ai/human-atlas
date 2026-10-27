"""Visibility-matched +Z source projections. No new geometry or browser/medical approval."""
from pathlib import Path
import json,struct,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];D=R/'dist';raw=(D/'assets/male-stomach.glb').read_bytes();n=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+n]);base=28+n
assert hashlib.sha256(raw).hexdigest()=='d59073e725fea1e04d76f15c90c9640c12d11f3a6200e286a5e72db35ad0383c'
def arr(i,width,dt):
 a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];return np.frombuffer(raw,dtype=dt,count=a['count']*width,offset=base+v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(-1,width)
geometry={}
for node in doc['nodes']:
 p=doc['meshes'][node['mesh']]['primitives'][0];geometry[node['name']]=(arr(p['attributes']['POSITION'],3,'<f4'),arr(p['indices'],1,'<u4').reshape(-1,3))
receipts=[]
for key,ids in [('esophagus',['st-male-fj2563']),('stomach',['st-male-fj2564']),('both',['st-male-fj2563','st-male-fj2564'])]:
 fig,ax=plt.subplots(figsize=(7,6),facecolor='#f7f5ed');ax.set_facecolor('#f7f5ed');polygons=[];depth=[];shades=[]
 for id in ids:
  p,f=geometry[id];t=p[f];polygons.extend(t[:,:,:2]);depth.extend(t[:,:,2].mean(1));normal=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30);light=.55+.4*np.abs(normal[:,2]);shades.extend(light[:,None]*([.76,.59,.45] if '2563' in id else [.70,.72,.59]))
 order=np.argsort(depth);ax.add_collection(PolyCollection(np.asarray(polygons)[order],facecolors=np.asarray(shades)[order],edgecolors='none'))
 p=np.concatenate([geometry[id][0][:,:2] for id in ids]);lo,hi=p.min(0),p.max(0);m=np.maximum((hi-lo)*.12,.01);ax.set_xlim(lo[0]-m[0],hi[0]+m[0]);ax.set_ylim(lo[1]-m[1],hi[1]+m[1]);ax.set_aspect('equal');ax.axis('off');fig.subplots_adjust(.04,.04,.96,.96)
 out=D/'assets'/('esophagus-source-'+key+'.png');fig.savefig(out,dpi=110,facecolor=fig.get_facecolor(),metadata={'Software':'Human Atlas source projection v0.41'});plt.close(fig)
 b=out.read_bytes();receipts.append({'file':str(out.relative_to(D)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),'sourceIds':ids,'view':'+Z orthographic','selectionHighlight':False,'browserRendered':False})
(D/'data/esophagus-projections.json').write_text(json.dumps({'release':'0.41.0','assetSHA256':hashlib.sha256(raw).hexdigest(),'projections':receipts,'limitations':['Offline source projections with teaching colours; no selection highlighting, calibrated dimensions or actual WebGL/device acceptance.']},indent=2)+'\n')
print(json.dumps(receipts,indent=2))
