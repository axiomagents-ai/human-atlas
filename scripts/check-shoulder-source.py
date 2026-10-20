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
vertices=triangles=0
for r in records:
 node=next(n for n in doc['nodes'] if n['name']==r['id']);assert not any(k in node for k in ['translation','rotation','scale','matrix'])
 primitive=doc['meshes'][node['mesh']]['primitives'];assert len(primitive)==1;primitive=primitive[0]
 raw=archive.read(paths[r['sourceMeshes'][0]]);assert hashlib.sha256(raw).hexdigest()==r['sourceSHA256']
 assert (ROOT/'dist/sources/bp3d-shoulder'/ (r['sourceMeshes'][0]+'.obj')).read_bytes()==raw
 text=raw.decode();points=bytearray();indices=bytearray()
 for row in re.findall(r'^v\s+([^\r\n]+)',text,re.M):
  x,y,z=map(float,row.split());points.extend(struct.pack('<fff',x/1000,z/1000,-y/1000))
 for row in re.findall(r'^f\s+([^\r\n]+)',text,re.M):
  values=row.split();assert len(values)==3;indices.extend(struct.pack('<III',*(int(v.split('/')[0])-1 for v in values)))
 assert actual(primitive['attributes']['POSITION'],12)==points,('Changed source position',r['id'])
 assert actual(primitive['indices'],4)==indices,('Changed triangle topology/order',r['id'])
 assert len(points)==r['vertices']*12 and len(indices)==r['triangles']*12
 vertices+=r['vertices'];triangles+=r['triangles']
assert len(records)==21 and triangles==evidence['asset']['triangles']
report=dict(status='passed',release='0.9.0',checkedOn='2026-10-20',assetSHA256=hashlib.sha256(payload).hexdigest(),sourceArchiveSHA256=archive_hash,entries=len(records),verticesCompared=vertices,trianglesCompared=triangles,comparison='Every original OBJ vertex and ordered triangle, with only the documented unit/axis conversion and Float32 encoding.',medicalApproval=False,browserTested=False)
(ROOT/'dist/data/shoulder-source-check.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
