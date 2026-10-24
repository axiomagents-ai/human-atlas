"""Bounded BP3D epididymis importer: exact source normals/ordered faces, documented conversion."""
from pathlib import Path
import json,hashlib,struct,sys
import numpy as np
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=Path(sys.argv[1]);R=D/'sources/bp3d-epididymis';R.mkdir(exist_ok=True);A=ROOT/'docs/source-archive/bp3d-epididymis';A.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,j:p.write_text(json.dumps(j,indent=2)+'\n');V='0.33.0'
PINS={'FJ3136.obj':'b593e1536bdf93f9c9115207e979d94df238d088e08509b2e2751d8d4ebcd52a','FJ3141.obj':'23469ccd7ac340ef3f4184fb850c7658420e9f7f294d91331f10cb3187824bf5'}
base=R/'baseline-0.32-assets.json'
if not base.exists():W(base,{'release':'0.32.0','assets':json.loads((D/'data/assets.json').read_text())})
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
 note='Constructed male BodyParts3D reference with inherited source reduction. Source identity, normals and ordered triangles are retained through documented coordinate conversion. Internal tissues and duct connections are not identified. No measured maturation, transport, puberty state or fertility assessment. '
 if item['sourceSide']=='right':note+='The coarse handle-shaped source feature needs anatomical review; it does not identify the internal duct or prove an open passage.'
 r={**item,'name':item['sourceLabel'],'summary':'A supplied reduced epididymis-labelled surface. The internal duct, lining cells and wall layers are not separately segmented.','labelNote':note,'synonyms':[item['sourceLabel'],'epididymis',item['sourceMesh']],'sources':['bp3d-epididymis','bp3d-construction'],'reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'contentVersion':V,'license':'CC BY 4.0','representation':'source-derived anatomical reconstruction'};records.append(r);objects.append((r,p,normal,f))

assert len(records)==2 and sum(r['vertices'] for r in records)==299 and sum(r['triangles'] for r in records)==314
b=bytearray();views=[];accessors=[];meshes=[];nodes=[]
def acc(a,comp,kind,target,bounds=False):
 b.extend(b'\0'*(-len(b)%4));offset=len(b);b.extend(a.tobytes());views.append({'buffer':0,'byteOffset':offset,'byteLength':a.nbytes,'target':target});v={'bufferView':len(views)-1,'componentType':comp,'count':len(a),'type':kind}
 if bounds:v.update(min=a.min(0).tolist(),max=a.max(0).tolist())
 accessors.append(v);return len(accessors)-1
for r,p,normal,f in objects:
 pa=acc(p,5126,'VEC3',34962,True);na=acc(normal,5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963);meshes.append({'name':r['id'],'primitives':[{'attributes':{'POSITION':pa,'NORMAL':na},'indices':ia,'material':0}]});nodes.append({'name':r['id'],'mesh':len(meshes)-1,'extras':{'structure_id':r['id'],'tissue_group':r['group'],'reference':r['reference'],'anatomy_role':r['role'],'source_file':r['sourceFile'],'source_node':r['sourceNode'],'source_name':r['sourceName'],'source_side':r['sourceSide']}})
out={'asset':{'version':'2.0','generator':'Human Atlas exact BodyParts3D epididymis assembly '+V},'scene':0,'scenes':[{'nodes':list(range(len(nodes)))}],'nodes':nodes,'meshes':meshes,'materials':[{'doubleSided':True,'pbrMetallicRoughness':{'baseColorFactor':[.65,.35,.3,1],'metallicFactor':0,'roughnessFactor':.7}}],'buffers':[{'byteLength':len(b)}],'bufferViews':views,'accessors':accessors};j=json.dumps(out,separators=(',',':')).encode();j+=b' '*(-len(j)%4);payload=struct.pack('<III',0x46546c67,2,28+len(j)+len(b))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(b),0x004e4942)+b;file='assets/male-epididymis.glb';(D/file).write_bytes(payload)
a={'file':file,'bytes':len(payload),'sha256':H(payload),'objects':2,'triangles':sum(r['triangles'] for r in records),'source':'bp3d-epididymis','bounds':[np.min([r['bounds'][0] for r in records],0).tolist(),np.max([r['bounds'][1] for r in records],0).tolist()]}
archive=json.loads((R/'archive-receipt.json').read_text())
sources=[{'id':'bp3d-epididymis','title':'BodyParts3D 4.0 · left and right epididymis surfaces','url':'https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html','section':'IS-A99 source: FJ3136/FMA18257 left; FJ3141/FMA18256 right','use':'Supplied reduced male organ surfaces; indexed normal seams retained. Current publisher CC BY4.0; legacy OBJ CC BY-SA2.1 Japan header notice unchanged. Generic FMA18255 aggregate not duplicated. Coarse right surface handle is not a segmented internal duct or patency proof.','license':'CC BY 4.0','accessed':'2026-10-24'},next(s for s in json.loads((D/'data/sources.json').read_text()) if s['id']=='bp3d-construction')]+json.loads((ROOT/'scripts/epididymis-concept-sources.json').read_text())
e={'version':V,'releaseDate':'2026-10-24','accessed':'2026-10-24','reviewStatus':'draft','expertReviewer':None,'expertReviewedAt':None,'medicalApproval':False,'browserTested':False,'license':'CC BY 4.0','inputs':inputs,'archive':archive,'assets':[a],'counts':{'male':{'objects':2,'vertices':299,'normals':299,'triangles':314}},'referenceCoverage':{'male':2,'otherReference':0},'preservation':{'baseline':'sources/bp3d-epididymis/'+base.name,'sha256':H(base.read_bytes()),'priorAssets':44},'transformations':['Source OBJ vertex/normal order retained. Positions (x,z,-y)*0.001 from source millimetres to metres then Float32; normals (nx,nz,-ny) then Float32 without recomputation. All ordered triangles preserved as UInt32.','No app smoothing, further reduction, repair, runtime welding, mirroring, clipping or registration. Exact-coordinate welding is analysis only. Source materials replaced with teaching colours; display recentering does not alter stored coordinates. Full selected raw originals are outside the runtime web payload.'],'limitations':['Retained bounded HRA repository/catalogue evidence has no epididymis model. BodyParts3D supplies two unique reduced surfaces. This is bounded availability, not a universal absence claim.','Left FJ3136/FMA18257 and right FJ3141/FMA18256 retain their original identities. Generic FMA18255 aggregates these two elements and is not a third object. Constructed male reference and inherited source reduction are not population norms or a raw specimen scan.','Source-index normal seams produce114 left /112 right boundary edges and11/21 components. Exact-coordinate analysis yields121/38 unique positions, one component per surface and zero boundary/nonmanifold edges. Left Euler2 and right Euler0 are computational topology; the right coarse handle is not an identified epididymal duct or proof of patency. No runtime welding, repair, joined lumen or anatomical validity is inferred.','No source-segmented internal duct, epithelial lining, stereocilia, smooth muscle, vessels, sperm or other cell geometry. Source header bounds/volume strings are retained metadata, not app measurements. No source microscopic registration, sperm count, measured maturation/transport, puberty state or fertility assessment.','Twelve separate original teaching concepts distinguish coiled-duct context, section plane, pseudostratified epithelium, principal/basal cells, nonmotile stereocilia, polarity, basal lamina, muscle/stroma, luminal space and sperm symbols. The selected profile is not a traced source section or a universal head/body/tail map.','Full upstream ZIP hash/member CRC receipts and exact raw originals/tables/licence are retained. Current publisher CC BY4.0 and historical OBJ CC BY-SA2.1 Japan notices remain distinct.','All44 prior runtime GLBs unchanged. Original university-referenced text/SVG with no copied external art or passages. Independent anatomy/histology/illustration, actual WebGL/device, accessibility and learner acceptance remain open.'],'browserInspectionRecord':'data/epididymis-browser-check.json'}
for n,x in [('epididymis',records),('epididymis-evidence',e),('epididymis-sources',sources)]:W(D/'data'/(n+'.json'),x)
for name,items,key in [('assets',[a],'file'),('sources',sources,'id')]:
 p=D/'data'/(name+'.json');old=json.loads(p.read_text());ids={x[key] for x in items};W(p,[x for x in old if x[key] not in ids]+items)
print(json.dumps({'asset':a,'objects':len(records)}))
