"""Independent original-OBJ versus GLB payload comparison; not medical QA."""
from pathlib import Path
import hashlib, json, re, struct, sys, zipfile
ROOT=Path(__file__).resolve().parents[1]
records=json.loads((ROOT/'dist/data/shoulder.json').read_text())
evidence=json.loads((ROOT/'dist/data/shoulder-evidence.json').read_text())
payload=(ROOT/'dist/assets/male-shoulder.glb').read_bytes()
n=struct.unpack_from('<I',payload,12)[0];doc=json.loads(payload[20:20+n]);start=28+n
source=Path(sys.argv[1])/'isa_BP3D_4.0_obj_99.zip'
archive_hash=hashlib.sha256(source.read_bytes()).hexdigest()
assert archive_hash==evidence['inputs'][0]['sha256']
archive=zipfile.ZipFile(source);paths={Path(n).stem:n for n in archive.namelist() if n.endswith('.obj')}
def actual(index,width):
 a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']];assert 'byteStride' not in v
 offset=start+v.get('byteOffset',0)+a.get('byteOffset',0)
 return payload[offset:offset+a['count']*width]
vertices=triangles=packets=0
for r in records:
 node=next(n for n in doc['nodes'] if n['name']==r['id']);assert not any(k in node for k in ['translation','rotation','scale','matrix'])
 primitive=doc['meshes'][node['mesh']]['primitives'];assert len(primitive)==1;primitive=primitive[0]
 points=bytearray();indices=bytearray()
 assert [s['fileId']for s in r['sourceFiles']]==r['sourceMeshes']
 for item in r['sourceFiles']:
  fid=item['fileId'];raw=archive.read(paths[fid]);assert hashlib.sha256(raw).hexdigest()==item['sha256']
  assert (ROOT/'dist/sources/bp3d-shoulder'/(fid+'.obj')).read_bytes()==raw
  assert item['vertexStart']==len(points)//12 and item['triangleStart']==len(indices)//12
  text=raw.decode();p=bytearray();f=bytearray()
  for row in re.findall(r'^v\s+([^\r\n]+)',text,re.M):
   x,y,z=map(float,row.split());p.extend(struct.pack('<fff',x/1000,z/1000,-y/1000))
  for row in re.findall(r'^f\s+([^\r\n]+)',text,re.M):
   values=row.split();assert len(values)==3;local=[int(v.split('/')[0])-1 for v in values]
   assert min(local)>=0 and max(local)<len(p)//12
   f.extend(struct.pack('<III',*(i+item['vertexStart']for i in local)))
  assert len(p)==item['vertices']*12 and len(f)==item['triangles']*12
  # Independently compare each packet at its declared ranges; no boundary-crossing faces.
  assert actual(primitive['attributes']['POSITION'],12)[item['vertexStart']*12:(item['vertexStart']+item['vertices'])*12]==p
  assert actual(primitive['indices'],4)[item['triangleStart']*12:(item['triangleStart']+item['triangles'])*12]==f
  points.extend(p);indices.extend(f);packets+=1
 assert actual(primitive['attributes']['POSITION'],12)==points,('Changed source position',r['id'])
 assert actual(primitive['indices'],4)==indices,('Changed triangle topology/order',r['id'])
 assert len(points)==r['vertices']*12 and len(indices)==r['triangles']*12
 vertices+=r['vertices'];triangles+=r['triangles']
baseline=(ROOT/'dist'/evidence['preservation']['baseline']).read_bytes();assert hashlib.sha256(baseline).hexdigest()==evidence['preservation']['sha256']
for old in json.loads(baseline)['entries']:
 new=next(r for r in records if r['id']==old['id']);assert all(new[k]==v for k,v in old.items())
assert len(records)==40 and packets==41 and triangles==evidence['asset']['triangles']
report=dict(status='passed',release='0.10.0',checkedOn='2026-10-20',assetSHA256=hashlib.sha256(payload).hexdigest(),sourceArchiveSHA256=archive_hash,entries=len(records),sourcePacketsCompared=packets,priorPayloadsPreserved=21,verticesCompared=vertices,trianglesCompared=triangles,comparison='Every original OBJ vertex and ordered triangle, with only documented unit/axis conversion, Float32 encoding and index offsets for the two-packet artery. Every source packet independently compared; no synthetic join.',medicalApproval=False,browserTested=False)
(ROOT/'dist/data/shoulder-source-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
