"""Independent original/interleaved-source comparison, without importer reuse."""
from pathlib import Path
import hashlib,json,struct
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';H=lambda b:hashlib.sha256(b).hexdigest()
read=lambda p:json.loads(p.read_text())
e=read(OUT/'data/lungs-evidence.json');records=read(OUT/'data/lungs.json')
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
 raw=(OUT/'sources/hra-lungs'/i['file']).read_bytes();assert H(raw)==i['sha256'] and len(raw)==i['bytes'];assert H((OUT/'sources/hra-lungs'/i['metadata']).read_bytes())==i['metadataSHA256']
 d,b=glb(raw);assert not d.get('images') and not d.get('textures');assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes'])
 originals[i['file']]=(d,b);source_objects+=sum('mesh' in n for n in d['nodes'])
for asset in e['assets']:
 raw=(OUT/asset['file']).read_bytes();assert H(raw)==asset['sha256'] and len(raw)==asset['bytes'];d,b=glb(raw);assert not any(any(k in n for k in ['matrix','translation','rotation','scale']) for n in d['nodes']);runtime[asset['source'].removeprefix('hra-lungs-')]=(d,b)
assert source_objects==len(records)+len(e['excluded'])==132
assert len(records)==128
vertices=normals=triangles=0;keys=set()
for r in records:
 d,b=originals[r['sourceFile']];n=d['nodes'][r['sourceNode']];assert n['name']==r['sourceName'] and n['mesh']==r['sourceMesh'] and n['extras']==r['sourceExtras'];assert n['extras']['label']==r['sourceLabel'] and n['extras']['ontologyid']==r['sourceConcept']
 ps=d['meshes'][n['mesh']]['primitives'];assert len(ps)==1;sp=ps[0];a,ab=runtime[r['reference']];an=next(n for n in a['nodes'] if n['name']==r['id']);ap=a['meshes'][an['mesh']]['primitives'][0]
 assert an['extras']['source_file']==r['sourceFile'] and an['extras']['source_node']==r['sourceNode'] and an['extras']['source_name']==r['sourceName'] and an['extras']['tissue_group']==r['group'] and an['extras']['reference']==r['reference']
 assert sp['attributes']==r['sourceAttributes'];assert set(ap['attributes'])=={'POSITION','NORMAL'}
 key=(r['sourceFile'],r['sourceNode']);assert key not in keys;keys.add(key)
 for si,oi,name in [(sp['attributes']['POSITION'],ap['attributes']['POSITION'],'positionSHA256'),(sp['attributes']['NORMAL'],ap['attributes']['NORMAL'],'normalSHA256'),(sp['indices'],ap['indices'],'indexSHA256')]:
  before=unpack(d,b,si);after=unpack(a,ab,oi);assert before==after and H(after)==r[name],(r['id'],name)
 assert d['accessors'][sp['attributes']['POSITION']]['count']==r['vertices'] and d['accessors'][sp['indices']]['count']==r['triangles']*3
 vertices+=r['vertices'];normals+=r['vertices'];triangles+=r['triangles']
assert (vertices,normals,triangles)==(337302,337302,659443)
assert len([r for r in records if r['identityUncertain']])==6
assert {r['sourceNode'] for r in records if r['labelConflict']}=={16,84,85}
assert {r['sourceNode'] for r in records if r['identityMissing']}=={37,63}
assert all(r['reference']=='male' for r in records if r['identityUncertain'])
assert next(r for r in records if r['id']=='lu-male-37')['sourceExtras']['source_spatial_entity']=='-'
catalogue=read(OUT/'sources/hra-lungs/source-primitives.json');assert len(catalogue)==132 and sum(c['retained'] for c in catalogue)==128
hierarchy=read(OUT/'sources/hra-lungs/source-hierarchy.json')
for sex in ['female','male']:
 sourcefile='VH_'+('F' if sex=='female' else 'M')+'_Lung.glb';d,b=originals[sourcefile];assert hierarchy[sex]==d['nodes']
 for c in [x for x in catalogue if x['sourceFile']==sourcefile]:
  n=d['nodes'][c['sourceNode']];assert n['name']==c['sourceName'] and n['extras']==c['sourceExtras'];sp=d['meshes'][n['mesh']]['primitives'][0]
  for index,key in [(sp['attributes']['POSITION'],'positionSHA256'),(sp['attributes']['NORMAL'],'normalSHA256'),(sp['indices'],'indexSHA256')]:assert H(unpack(d,b,index))==c[key]
  assert c['retained']==(c['sourceNode']not in [3,19])
 assert len([r for r in records if r['reference']==sex and r['group']=='segment'])==20
 assert len([r for r in records if r['reference']==sex and r['group']=='hilum'])==5
 for r in [r for r in records if r['reference']==sex and r['lobe']]:assert r['sourceLobeNode'] in r['sourceAncestors'] and 'lobe' in d['nodes'][r['sourceLobeNode']]['name']
# Oriented triangle corner positions AND normals, cyclic ordering only; no tolerance.
from collections import Counter
def triangles_for(d,b,node):
 n=d['nodes'][node];sp=d['meshes'][n['mesh']]['primitives'][0];p=unpack(d,b,sp['attributes']['POSITION']);normal=unpack(d,b,sp['attributes']['NORMAL']);idx=[v[0] for v in struct.iter_unpack('<I',unpack(d,b,sp['indices']))];out=Counter()
 for i in range(0,len(idx),3):
  corners=[p[j*12:j*12+12]+normal[j*12:j*12+12] for j in idx[i:i+3]];out[min(b''.join(corners[k:]+corners[:k]) for k in range(3))]+=1
 return out
for sex,groups in [('male',[(3,[5,12]),(19,[23,25,35])]),('female',[(3,[5,17]),(19,[26,30,35])])]:
 d,b=originals['VH_'+('F'if sex=='female'else'M')+'_Lung.glb']
 for aggregate,parts in groups:
  a=triangles_for(d,b,aggregate);combined=Counter()
  for part in parts:combined.update(triangles_for(d,b,part))
  assert sum(a.values())==sum(combined.values())
  assert (a==combined)==(sex=='male')
assert len(e['excluded'])==4 and all(r['sourceNode']in[3,19] for r in e['excluded'])
baseline=(OUT/e['preservation']['baseline']).read_bytes();assert H(baseline)==e['preservation']['sha256'];prior=json.loads(baseline)['assets'];assert len(prior)==17
for a in prior:assert H((OUT/a['file']).read_bytes())==a['sha256']
result={'status':'passed','version':'0.15.0','entries':128,'originalFiles':2,'verticesCompared':vertices,'normalsCompared':normals,'orderedTrianglesCompared':triangles,'allInterleavedSourceAccessorsPreserved':True,'earlier3DAssetsPreserved':17,'assets':{a['file']:a['sha256'] for a in e['assets']},'medicalApproval':False,'browserTested':False}
(OUT/'data/lungs-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
