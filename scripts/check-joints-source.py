"""Compare the derived study with the pinned publisher's compressed geometry.
Usage: python scripts/check-joints-source.py /absolute/source-directory
Requires DracoPy 2.2.0 offline. Does not start a browser or approve anatomy.
"""
from pathlib import Path
import json,hashlib,struct,sys,zipfile
import numpy as np
import DracoPy
from importlib.metadata import version
assert version("DracoPy")=="2.2.0", "Use the pinned offline decoder version"
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1])
H=lambda b:hashlib.sha256(b).hexdigest()
e=json.loads((OUT/'data/joints-evidence.json').read_text());r=json.loads((OUT/'data/joints.json').read_text())
source_zip=(SRC/'upper-limb-glb.zip').read_bytes();assert H(source_zip)==e['inputs'][0]['sha256']
z=zipfile.ZipFile(SRC/'upper-limb-glb.zip');assert z.testzip() is None
source=z.read('upper-limb.glb');assert H(source)==e['inputs'][1]['sha256']
sn=struct.unpack_from('<I',source,12)[0];sj=json.loads(source[20:20+sn]);sb=28+sn
actual=(OUT/e['asset']['file']).read_bytes();assert H(actual)==e['asset']['sha256']
an=struct.unpack_from('<I',actual,12)[0];aj=json.loads(actual[20:20+an]);ab=28+an
assert not any(any(k in node for k in ['matrix','translation','rotation','scale']) for node in sj['nodes']+aj['nodes'])
packets=json.loads((OUT/'sources/open3d-joints/source-primitives.json').read_text())
assert len(r)==len(packets)==len(aj['nodes'])==25

def accessor(index,width):
 acc=aj['accessors'][index];view=aj['bufferViews'][acc['bufferView']];assert 'byteStride' not in view
 start=ab+view.get('byteOffset',0)+acc.get('byteOffset',0)
 return actual[start:start+acc['count']*width]

withheld=json.loads((OUT/'sources/open3d-joints/withheld-overlays.json').read_text())
assert len(withheld)==9
assert not set(w['sourceNode']for w in withheld)&set(x['sourceNode']for x in r)
for w in withheld:
 node=sj['nodes'][w['sourceNode']];assert node['name']==w['sourceName']and node['mesh']==w['sourceMesh']
 pr=sj['meshes'][node['mesh']]['primitives'][0];material=sj['materials'][pr['material']]
 assert pr['material']==w['sourceMaterial']==6 and material['name']==w['materialName']=='Overlays.001'and material['alphaMode']==w['alphaMode']=='BLEND'
for record in r:
 node=sj['nodes'][record['sourceNode']];pr=sj['meshes'][node['mesh']]['primitives'][0];m=sj['materials'][pr['material']]
 assert pr['material']==record['sourceMaterial']!=6 and m['name']==record['sourceMaterialName']and not m['name'].startswith('Overlay')

vertices=normals=triangles=0
for record in r:
 node=sj['nodes'][record['sourceNode']];assert node['name']==record['sourceName'];assert node['mesh']==record['sourceMesh']
 pr=sj['meshes'][node['mesh']]['primitives'][0];ext=pr['extensions']['KHR_draco_mesh_compression'];v=sj['bufferViews'][ext['bufferView']]
 raw=source[sb+v.get('byteOffset',0):sb+v.get('byteOffset',0)+v['byteLength']]
 packet=next(p for p in packets if p['id']==record['id']);assert packet['primitive']==pr
 assert H(raw)==packet['sha256'];assert (OUT/'sources/open3d-joints'/packet['compressedFile']).read_bytes()==raw
 decoded=DracoPy.decode(raw);p=np.asarray(decoded.points,dtype='<f4');n=np.asarray(decoded.normals,dtype='<f4');f=np.asarray(decoded.faces,dtype='<u4')
 out_node=next(n for n in aj['nodes'] if n['name']==record['id']);out=aj['meshes'][out_node['mesh']]['primitives'][0]
 assert accessor(out['attributes']['POSITION'],12)==p.tobytes(),record['id']
 assert accessor(out['attributes']['NORMAL'],12)==n.tobytes(),record['id']
 assert accessor(out['indices'],4)==f.tobytes(),record['id']
 assert len(p)==record['vertices'] and len(f)==record['triangles']
 vertices+=len(p);normals+=len(n);triangles+=len(f)
# The untextured editable subset round-trips to the same decoded source arrays.
subset=(OUT/e['editableSubset']['file']).read_bytes();assert H(subset)==e['editableSubset']['sha256']
positions=[];faces=[];names=[];global_count=0;current=None
for line in subset.decode().splitlines():
 if line.startswith('o '):
  current={'name':line[2:],'base':global_count,'points':[],'faces':[]};names.append(current)
 elif line.startswith('v '):current['points'].append([float(x) for x in line.split()[1:]]);global_count+=1
 elif line.startswith('f '):current['faces'].append([int(x)-1-current['base'] for x in line.split()[1:]])
for record,o in zip(r,names):
 assert o['name']==record['sourceName']
 assert H(np.asarray(o['points'],dtype='<f4').tobytes())==record['positionSHA256']
 assert H(np.asarray(o['faces'],dtype='<u4').tobytes())==record['indexSHA256']
report={'status':'passed','release':'0.12.0','checkedOn':'2026-10-21','assetSHA256':H(actual),'sourceArchiveSHA256':H(source_zip),'sourceGLBSHA256':H(source),'editableSubsetSHA256':H(subset),'entries':len(r),'sourceOverlaysWithheld':len(withheld),'verticesCompared':vertices,'normalsCompared':normals,'trianglesCompared':triangles,
 'comparison':'Every decoded source position, normal and ordered triangle is byte-identical. Exact source node/mesh and compressed packet identities checked; no node transformations. Editable untextured subset round-trips exactly.',
 'medicalApproval':False,'browserTested':False,'limitations':['Publisher web export inherits source Draco quantization; it is not the higher-resolution OBJ export.','Not independent scientific approval or browser/device testing.']}
(OUT/'data/joints-source-check.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
