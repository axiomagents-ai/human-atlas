"""Bounded BP3D testis importer: exact source normals/ordered faces, documented conversion."""
from pathlib import Path
import json,hashlib,struct,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=Path(sys.argv[1]);R=D/'sources/bp3d-testis';R.mkdir(exist_ok=True);A=ROOT/'docs/source-archive/bp3d-testis';A.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n');V='0.32.0'
PINS={'FJ3138.obj':'bb9e548f7059fb21370b8c9612ce10fe70aa9b96945c1faea33d7cc9ed113639','FJ3142.obj':'1dc84c4d16139902662f08c97bc2581cb698cf8411855bcca5474e154f4ad86e'}
base=R/'baseline-0.31-assets.json'
if not base.exists():W(base,{'release':'0.31.0','assets':json.loads((D/'data/assets.json').read_text())})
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
 r={**item,'name':item['sourceLabel'],'summary':'A complete supplied reduced whole-testis surface. Seminiferous tubules, vessels and microscopic cells are not segmented.','labelNote':'BodyParts3D constructed male reference. Original source normals and ordered triangles retained with documented millimetre-to-metre axis conversion. Generic testis identity aggregates these same two elements and is not duplicated. No source histology, measured sperm production, puberty state, hormone measurement or fertility assessment.','synonyms':[item['sourceLabel'],'testicle','testis',item['sourceMesh']],'sources':['bp3d-testis','bp3d-construction'],'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':V,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction'};records.append(r);objects.append((r,p,normal,f))
assert len(records)==2 and sum(r['vertices'] for r in records)==215 and sum(r['triangles'] for r in records)==422
b=bytearray();views=[];accessors=[];meshes=[];nodes=[]
def acc(a,comp,kind,target,bounds=False):
 b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target});v={'bufferView':len(views)-1,'componentType':comp,'count':len(a),'type':kind}
 if bounds:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
 accessors.append(v);return len(accessors)-1
for r,p,normal,f in objects:
 pa=acc(p,5126,'VEC3',34962,True);na=acc(normal,5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963);meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pa,'NORMAL':na},'indices':ia,'material':0}]});nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':r['reference'],'anatomy_role':r['role'],'source_file':r['sourceFile'],'source_node':r['sourceNode'],'source_name':r['sourceName'],'source_side':r['sourceSide']}})
out={'asset':{'version':'2.0','generator':'Human Atlas exact BodyParts3D testis assembly '+V},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.3,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(b)}],'bufferViews':views,'accessors':accessors};j=json.dumps(out,separators=(',',':')).encode();j+=b' '*(-len(j)%4);payload=struct.pack('<III',0x46546c67,2,28+len(j)+len(b))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(b),0x004e4942)+b;file='assets/male-testis.glb';(D/file).write_bytes(payload)
a={'file':file,'bytes':len(payload),'sha256':H(payload),'objects':2,'triangles':sum(r['triangles'] for r in records),'source':'bp3d-testis','bounds':[np.min([r['bounds'][0] for r in records],0).tolist(),np.max([r['bounds'][1] for r in records],0).tolist()]}
archive=json.loads((R/'archive-receipt.json').read_text())
sources=[{'id':'bp3d-testis','title':'BodyParts3D 4.0 · left and right testis surfaces','url':'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html','section':'IS-A99 source: FJ3138/FMA7212 left; FJ3142/FMA7211 right','use':'Complete supplied reduced male organ surfaces, current publisher CC BY 4.0. Legacy OBJ CC BY-SA 2.1 Japan header notice retained. Generic FMA7210 aggregate is not duplicated. No app approval.','license':'CC BY 4.0','accessed':'2026-10-24'},next(s for s in json.loads((D/'data/sources.json').read_text()) if s['id']=='bp3d-construction')]+json.loads((ROOT/'scripts/testis-concept-sources.json').read_text())
e={'version':V,'releaseDate':'2026-10-24','accessed':'2026-10-24','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'license':'CC BY 4.0','inputs':inputs,'archive':archive,'assets':[a],'counts':{'male':{'objects':2,'vertices':215,'normals':215,'triangles':422}},'referenceCoverage':{'male':2,'otherReference':0},'preservation':{'baseline':'sources/bp3d-testis/'+base.name,'sha256':H(base.read_bytes()),'priorAssets':43},'transformations':['Source OBJ vertex and normal order retained. Positions (x,z,-y)/1000 from source millimetres to metres, represented as Float32; source normals (nx,nz,-ny) as Float32 without recomputation. Every ordered triangle retained as UInt32.','No app smoothing, decimation, repair, welding, mirroring, source clipping or registration. Source materials replaced by teaching colours. Display root recentering does not alter stored geometry. Exact originals retained outside the runtime payload; upstream archive and hashes linked.'],'limitations':['Bounded pinned/current HRA tree and official catalogue checks supply no testis geometry. BodyParts3D supplies two unique reduced male source surfaces. This is a bounded availability finding, not a universal absence claim.','Left FJ3138/FMA7212 and right FJ3142/FMA7211 preserve exact source identities. Generic FMA7210 aggregates those elements and is not a third organ. Selected mappings remain unchanged across the earlier retained and current identity tables; global table differences are documented.','Both source surfaces have closed connected genus-zero topology, with zero boundaries, nonmanifold edges, degenerates, duplicate or shared position-only faces. Computational integrity does not prove anatomical accuracy, tissue volume or function.','No segmented capsule, seminiferous tubules, interstitium, ducts, vessels, Sertoli cells, germ cells or Leydig cells. No complete duct continuity, source histology, fixed cell ratios, sperm counts/output, puberty stage, measured hormones or fertility prediction.','Twelve original tissue/cell concepts remain separate. Sertoli-cell junctions are distinct from the basal lamina. Selected germ-cell positions do not form a uniform radial conveyor, complete stage series or cycle timeline.','BodyParts3D is a constructed male anatomical reference, not population norms or evidence of sex differences. Current publisher CC BY 4.0 and legacy OBJ CC BY-SA 2.1 Japan notices are both retained.','All43 prior runtime GLBs remain unchanged. Original university-referenced text/SVG; no external artwork or passages copied. Independent anatomy/histology/illustration, actual WebGL/device, accessibility and learner acceptance remain open.'],'browserInspectionRecord':'data/testis-browser-check.json'}
for n,x in [('testis',records),('testis-evidence',e),('testis-sources',sources)]:W(D/'data'/(n+'.json'),x)
for name,items,key in [('assets',[a],'file'),('sources',sources,'id')]:
 p=D/'data'/(name+'.json');old=json.loads(p.read_text());ids={x[key] for x in items};W(p,[x for x in old if x[key] not in ids]+items)
print(json.dumps({'asset':a,'objects':len(records)}))
