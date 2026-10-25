"""Bounded BP3D deferens importer: exact source normals/ordered faces, documented conversion."""
from pathlib import Path
import json,hashlib,struct,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=Path(sys.argv[1]);R=D/'sources/bp3d-deferens';R.mkdir(exist_ok=True);A=ROOT/'docs/source-archive/bp3d-deferens';A.mkdir(parents=True,exist_ok=True)
SLUG='deferens';CONFIG=json.loads((ROOT/'scripts/paired-reproductive-config.json').read_text())[SLUG]
H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n');V='0.34.0'
PINS={'FJ3135.obj': '75091a49ea2b9d0074eab9564d9d484094c82006a2e10bcb7d4f5f1c4e2b5648', 'FJ3140.obj': 'f5fa6eca33541ceffdd87a910e4fb2e804f3bcd4418ee06555dcbb0b60aa581d'}
base=R/'baseline-0.33-assets.json'
if not base.exists():W(base,{'release':'0.33.0','assets':json.loads(__import__('subprocess').check_output(['git','show','8201abe7ee0c57ff2cb6e29d0ad745bc3065d626:dist/data/assets.json'],cwd=ROOT))})
manifest=json.loads((S/'delivery-manifest.json').read_text())
for section,target in [('deployEvidence',R),('archiveOnly',A)]:
 for x in manifest[section]:
  raw=(S/x['file']).read_bytes();assert len(raw)==x['bytes'] and H(raw)==x['sha256'];dest=target/x['file'];dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(raw)
W(R/'delivery-manifest.json',manifest)
selected=json.loads((S/'selected.json').read_text());inputs=json.loads((S/'inputs.json').read_text());records=[];objects=[]
for item in selected:
 raw=(A/item['sourceFile']).read_bytes();assert H(raw)==PINS[item['sourceFile']]==item['sourceSHA256'];positions=[];normals=[];faces=[];header={}
 for line in raw.decode().splitlines():
  x=line.split()
  if line.startswith('# ') and ' : ' in line:k,v=line[2:].split(' : ',1);header[k]=v
  if line.startswith('# Bounds(mm):') or line.startswith('# Volume(cm3):'):
   key,value=line[2:].split(':',1);header[key.strip()]=value.strip()
  if not x:continue
  if x[0]=='v':positions.append(list(map(float,x[1:])))
  if x[0]=='vn':normals.append(list(map(float,x[1:])))
  if x[0]=='f':
   assert len(x)==4 and all(t.split('/')[0]==t.split('/')[-1] for t in x[1:]);faces.append([int(t.split('/')[0])-1 for t in x[1:]])
 v=np.array(positions,dtype='<f8');n=np.array(normals,dtype='<f8');f=np.array(faces,dtype='<u4');p=(v[:,[0,2,1]]*[.001,.001,-.001]).astype('<f4');normal=(n[:,[0,2,1]]*[1,1,-1]).astype('<f4')
 assert v.shape==n.shape and np.isfinite(p).all() and np.isfinite(normal).all() and f.max()<len(v);assert header==item['sourceExtras'] and header['Concept ID']==item['sourceConcept'] and header['File ID']==item['sourceMesh']
 for buf,key in [(v,'sourcePositionFloat64SHA256'),(n,'sourceNormalFloat64SHA256'),(p,'positionSHA256'),(normal,'normalSHA256'),(f,'indexSHA256')]:assert H(buf.tobytes())==item[key]
 c=CONFIG
 note='Constructed adult male BodyParts3D reference with inherited source reduction. Source identities, normals and ordered triangles are retained through documented coordinate conversion. '+c['sourceNote']+' No measured transport, contractility, secretion or fertility assessment.'
 r={**item,'name':item['sourceLabel'],'summary':c['summary'],'labelNote':note,'synonyms':[item['sourceLabel'],c['title'],'vas deferens' if SLUG=='deferens' else 'seminal gland',item['sourceMesh']],'sources':['bp3d-'+SLUG,'bp3d-construction'],'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':V,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction'};records.append(r);objects.append((r,p,normal,f))

assert len(records)==2 and sum(r['vertices'] for r in records)==1650 and sum(r['triangles'] for r in records)==2054
b=bytearray();views=[];accessors=[];meshes=[];nodes=[]
def acc(a,comp,kind,target,bounds=False):
 b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target});v={'bufferView':len(views)-1,'componentType':comp,'count':len(a),'type':kind}
 if bounds:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
 accessors.append(v);return len(accessors)-1
for r,p,normal,f in objects:
 pa=acc(p,5126,'VEC3',34962,True);na=acc(normal,5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963);meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pa,'NORMAL':na},'indices':ia,'material':0}]});nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':r['reference'],'anatomy_role':r['role'],'source_file':r['sourceFile'],'source_node':r['sourceNode'],'source_name':r['sourceName'],'source_side':r['sourceSide']}})
out={'asset':{'version':'2.0','generator':'Human Atlas exact BodyParts3D deferens assembly '+V},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.3,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(b)}],'bufferViews':views,'accessors':accessors};j=json.dumps(out,separators=(',',':')).encode();j+=b' '*(-len(j)%4);payload=struct.pack('<III',0x46546c67,2,28+len(j)+len(b))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(b),0x004e4942)+b;file='assets/male-deferens.glb';(D/file).write_bytes(payload)
a={'file':file,'bytes':len(payload),'sha256':H(payload),'objects':2,'triangles':sum(r['triangles'] for r in records),'source':'bp3d-deferens','bounds':[np.min([r['bounds'][0] for r in records],0).tolist(),np.max([r['bounds'][1] for r in records],0).tolist()]}
archive=json.loads((R/'archive-receipt.json').read_text())
sources=[{'id':'bp3d-'+SLUG,'title':'BodyParts3D4.0 · '+CONFIG['title']+' source surfaces','url':'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html','section':'; '.join(x['sourceMesh']+'/'+x['sourceConcept']+' '+x['sourceSide'] for x in records),'use':CONFIG['sourceNote']+' Current publisher CC BY4.0; legacy CC BY-SA2.1 Japan notices retained.','license':'CC BY 4.0','accessed':'2026-10-25'},next(s for s in json.loads((D/'data/sources.json').read_text()) if s['id']=='bp3d-construction')]+json.loads((ROOT/('scripts/'+SLUG+'-concept-sources.json')).read_text())
e={'version':V,'releaseDate':'2026-10-25','accessed':'2026-10-25','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'license':'CC BY 4.0','inputs':inputs,'archive':archive,'assets':[a],'counts':{'male':{'objects':2,'vertices':CONFIG['vertices'],'normals':CONFIG['vertices'],'triangles':CONFIG['triangles']}},'referenceCoverage':{'male':2,'otherReference':0},'preservation':{'baseline':'sources/bp3d-'+SLUG+'/'+base.name,'sha256':H(base.read_bytes()),'priorAssets':45},'transformations':['Source OBJ vertex/normal order retained. Positions (x,z,-y)*0.001 then Float32; normals (nx,nz,-ny) then Float32 without recomputation. Ordered UInt32 triangles preserved.','No runtime welding, smoothing, repair, further reduction, mirroring, clipping, source joining or app registration. Coordinate welding is analysis only. Teaching colours and display recentering do not alter stored coordinates.'],'limitations':CONFIG['limitations'],'browserInspectionRecord':'data/'+SLUG+'-browser-check.json'}
for n,x in [('deferens',records),('deferens-evidence',e),('deferens-sources',sources)]:W(D/'data'/(n+'.json'),x)
for name,items,key in [('assets',[a],'file'),('sources',sources,'id')]:
 p=D/'data'/(name+'.json');old=json.loads(p.read_text());ids={x[key] for x in items};W(p,[x for x in old if x[key] not in ids]+items)
print(json.dumps({'asset':a,'objects':len(records)}))
