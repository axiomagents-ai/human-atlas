"""Independent original/interleaved-source comparison, without importer reuse."""
from pathlib import Path
import hashlib,json,struct
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';H=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
e=read(OUT/'data/heart-evidence.json');records=read(OUT/'data/heart.json')
def glb(raw):
 assert struct.unpack_from('<III',raw)==(0x46546c67,2,len(raw));n,kind=struct.unpack_from('<II',raw,12);assert kind==0x4e4f534a
 bn,bkind=struct.unpack_from('<II',raw,20+n);assert bkind==0x004e4942 and bn==len(raw)-28-n
 return json.loads(raw[20:20+n]),raw[28+n:]
def unpack(doc,binary,index):
 a=doc['accessors'][index];v=doc['bufferViews'][a['bufferView']];fmt={5123:'H',5125:'I',5126:'f'}[a['componentType']];width={'SCALAR':1,'VEC3':3}[a['type']]
 assert not a.get('sparse') and not a.get('normalized') and v.get('buffer',0)==0
 item=struct.calcsize('<'+fmt*width);stride=v.get('byteStride',item);offset=v.get('byteOffset',0)+a.get('byteOffset',0)
 return b''.join(struct.pack('<'+('I' if a['type']=='SCALAR' else fmt)*width,*struct.unpack_from('<'+fmt*width,binary,offset+i*stride)) for i in range(a['count']))
originals={};runtime={};source_objects=0
for i in e['inputs']:
 raw=(OUT/'sources/hra-heart'/i['file']).read_bytes();assert H(raw)==i['sha256'] and len(raw)==i['bytes'];assert H((OUT/'sources/hra-heart'/i['metadata']).read_bytes())==i['metadataSHA256']
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
 originals[i['file']]=(d,b);source_objects+=sum('mesh' in n for n in d['nodes'])
for asset in e['assets']:
 raw=(OUT/asset['file']).read_bytes();assert H(raw)==asset['sha256'] and len(raw)==asset['bytes'];d,b=glb(raw);assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);runtime[asset['source'].removeprefix('hra-heart-')]=(d,b)
assert source_objects==len(records)==28
vertices=normals=triangles=0;keys=set()
for r in records:
 d,b=originals[r['sourceFile']];n=d['nodes'][r['sourceNode']];assert n['name']==r['sourceName'] and n['mesh']==r['sourceMesh'] and n['extras']==r['sourceExtras'];assert n['extras']['label']==r['sourceLabel'] and n['extras']['ontologyid']==r['sourceConcept']
 ps=d['meshes'][n['mesh']]['primitives'];assert len(ps)==1;sp=ps[0];a,ab=runtime[r['reference']];an=next(n for n in a['nodes'] if n['name']==r['id']);ap=a['meshes'][an['mesh']]['primitives'][0]
 assert an['extras']['source_file']==r['sourceFile'] and an['extras']['source_node']==r['sourceNode'] and an['extras']['source_name']==r['sourceName'] and an['extras']['tissue_group']==r['group'] and an['extras']['reference']==r['reference']
 assert ('COLOR_0' in sp['attributes'])==r['sourceHasVertexColours'];assert set(ap['attributes'])=={'POSITION','NORMAL'}
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key)
 for si,oi,name in [(sp['attributes']['POSITION'],ap['attributes']['POSITION'],'positionSHA256'),(sp['attributes']['NORMAL'],ap['attributes']['NORMAL'],'normalSHA256'),(sp['indices'],ap['indices'],'indexSHA256')]:
  before=unpack(d,b,si);after=unpack(a,ab,oi);assert before==after and H(after)==r[name],(r['id'],name)
 assert d['accessors'][sp['attributes']['POSITION']]['count']==r['vertices'] and d['accessors'][sp['indices']]['count']==r['triangles']*3
 vertices+=r['vertices'];normals+=r['vertices'];triangles+=r['triangles']
assert (vertices,normals,triangles)==(125626,125626,250033)
assert len([r for r in records if r['identityUncertain']])==10
conflicts=[r for r in records if r['labelConflict']];assert len(conflicts)==2 and all(r['reference']=='male' for r in conflicts)
assert {r['sourceExtras']['representation_of'].split('/')[-1] for r in conflicts}=={'fma72655','fma72611'}
baseline=(OUT/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];prior=json.loads(baseline)['assets'];assert len(prior)==15
for a in prior:assert H((OUT/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.14.0','entries':28,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':normals,'orderedTrianglesCompared':triangles,'allInterleavedSourceAccessorsPreserved':True,'earlier3DAssetsPreserved':15,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False}
(OUT/'data/heart-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
