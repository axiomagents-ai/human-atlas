"""Independent byte/value comparison to the retained pinned HRA originals."""
from pathlib import Path
import hashlib,json,struct
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';H=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
e=read(OUT/'data/urinary-evidence.json');records=read(OUT/'data/urinary.json')
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));size=struct.unpack_from('<I',raw,12)[0]
 return json.loads(raw[20:20+size]),raw[28+size:]
def unpack(doc,binary,index):
 a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']];fmt={5123:'H',5125:'I',5126:'f'}[a['componentType']];width={'SCALAR':1,'VEC3':3}[a['type']]
 assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
 item=struct.calcsize('<'+fmt*width);stride=v.get('byteStride',item);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*width,*struct.unpack_from('<'+fmt*width,binary,offset+i*stride)) for i in range(a['count']))
originals={};runtime={};inputs=e['inputs'];source_objects=0
for i in inputs:
 raw=(OUT/'sources/hra-urinary'/i['file']).read_bytes();assert H(raw)==i['sha256'] and len(raw)==i['bytes']
 assert H((OUT/'sources/hra-urinary'/i['metadata']).read_bytes())==i['metadataSHA256']
 doc,binary=glb(raw);assert not doc.get('images') and not doc.get('textures')
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in doc['nodes'])
 originals[i['file']]=(doc,binary);source_objects+=sum('mesh' in n for n in doc['nodes'])
for asset in e['assets']:
 raw=(OUT/asset['file']).read_bytes();assert H(raw)==asset['sha256'];doc,binary=glb(raw)
 assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in doc['nodes'])
 runtime[asset['source'].removeprefix('hra-urinary-')]=(doc,binary)
assert source_objects==len(records)==166
vertices=normals=triangles=0;source_keys=set();runtime_keys=set()
for r in records:
 s,sb=originals[r['sourceFile']];node=s['nodes'][r['sourceNode']];assert node['name']==r['sourceName'] and node['mesh']==r['sourceMesh'] and node['extras']==r['sourceExtras']
 assert node['extras']['label']==r['sourceLabel'] and node['extras']['ontologyid']==r['sourceConcept']
 assert len(s['meshes'][node['mesh']]['primitives'])==1;sp=s['meshes'][node['mesh']]['primitives'][0]
 a,ab=runtime[r['reference']];an=next(n for n in a['nodes'] if n['name']==r['id']);ap=a['meshes'][an['mesh']]['primitives'][0]
 assert an['extras']['source_file']==r['sourceFile'] and an['extras']['source_node']==r['sourceNode'] and an['extras']['source_name']==r['sourceName']
 assert an['extras']['reference']==r['reference'] and an['extras']['region']==r['region'] and an['extras']['tissue_group']==r['group']
 source_keys.add((r['sourceFile'],r['sourceNode']));runtime_keys.add(r['id'])
 for source_idx,out_idx,key in [(sp['attributes']['POSITION'],ap['attributes']['POSITION'],'positionSHA256'),(sp['attributes']['NORMAL'],ap['attributes']['NORMAL'],'normalSHA256'),(sp['indices'],ap['indices'],'indexSHA256')]:
  before=unpack(s,sb,source_idx);after=unpack(a,ab,out_idx);assert before==after and H(after)==r[key],(r['id'],key)
 assert s['accessors'][sp['attributes']['POSITION']]['count']==r['vertices'] and s['accessors'][sp['indices']]['count']==r['triangles']*3
 vertices+=r['vertices'];normals+=r['vertices'];triangles+=r['triangles']
assert len(source_keys)==len(runtime_keys)==166
assert (vertices,normals,triangles)==(253121,253121,495377)
baseline_raw=(OUT/e['preservation']['baseline']).read_bytes();assert H(baseline_raw)==e['preservation']['sha256'];baseline=json.loads(baseline_raw);assert len(baseline['assets'])==13
for a in baseline['assets']:assert H((OUT/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.13.0','entries':166,'originalFiles':10,'verticesCompared':vertices,'normalsCompared':normals,'orderedTrianglesCompared':triangles,'allInterleavedSourceAccessorsPreserved':True,'earlier3DAssetsPreserved':13,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False}
(OUT/'data/urinary-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
