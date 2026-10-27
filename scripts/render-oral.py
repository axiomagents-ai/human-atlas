"""All source triangles, static +Z/-Z projections. No browser/3D-device or medical acceptance."""
from pathlib import Path
import sys,json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.collections import PolyCollection
R=Path(__file__).resolve().parents[1];D=R/'dist';S=Path(sys.argv[1]) if len(sys.argv)>1 else R/'docs/source-archive/hra-oral';audit=json.loads((S/'hra-tongue-audit.json').read_text());receipts=[]
for rec in audit['records']:
 node=rec['sourceNode'];p=np.frombuffer((S/'hra-tongue'/rec['positionFile']).read_bytes(),dtype='<f4').reshape(-1,3);f=np.frombuffer((S/'hra-tongue'/rec['indexFile']).read_bytes(),dtype='<u4' if rec['indexComponentType']==5125 else '<u2').reshape(-1,3);assert len(f)==rec['triangles'];t=p[f];norm=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);norm/=np.maximum(np.linalg.norm(norm,axis=1,keepdims=True),1e-30)
 for view,direction in [('front',1),('back',-1)]:
  fig,ax=plt.subplots(figsize=(8,6),facecolor='#f7f5ed');ax.set_facecolor('#f7f5ed');order=np.argsort(t[:,:,2].mean(1)*direction);colour=np.array([.72,.56,.44]) if node<516 else np.array([.48,.63,.51]);light=.55+.40*np.abs(norm[:,2]);ax.add_collection(PolyCollection((t[:,:,:2]*[direction,1])[order],facecolors=(light[:,None]*colour)[order],edgecolors='none'))
  lo,hi=(p[:,:2]*[direction,1]).min(0),(p[:,:2]*[direction,1]).max(0);margin=np.maximum((hi-lo)*.12,.001);ax.set_xlim(lo[0]-margin[0],hi[0]+margin[0]);ax.set_ylim(lo[1]-margin[1],hi[1]+margin[1]);ax.set_aspect('equal');ax.axis('off');fig.subplots_adjust(.03,.03,.97,.97)
  file=f'assets/oral-source-{node}-{view}.png';fig.savefig(D/file,dpi=110,facecolor=fig.get_facecolor(),metadata={'Software':'Human Atlas exact source projection0.42'});plt.close(fig);raw=(D/file).read_bytes();receipts.append({'file':file,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'sourceId':f'tg-female-{node}','sourceNode':node,'view':view,'projection':('+' if direction==1 else '-')+'Z orthographic','trianglesProjected':len(f),'sourcePositionSHA256':rec['positionSHA256'],'sourceIndexSHA256':rec['sourceIndexSHA256'],'perObjectFit':True,'browserRendered':False})
(D/'data/oral-projections.json').write_text(json.dumps(receipts,indent=2)+'\n');print(json.dumps({'projections':len(receipts),'totalBytes':sum(x['bytes'] for x in receipts),'sourceTriangles':sum(r['triangles'] for r in audit['records'])}))
