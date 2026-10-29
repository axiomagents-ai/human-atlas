"""Assemble a distributable runtime, not a source repository or hosted deployment archive."""
from pathlib import Path
import argparse,json,hashlib,shutil,stat,subprocess,zipfile,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[1];D=R/'dist';H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_text());ap=argparse.ArgumentParser();ap.add_argument('--out',type=Path,required=True);args=ap.parse_args();out=args.out.resolve();out.mkdir(parents=True,exist_ok=True);version=J(R/'package.json')['version'];name='HumanAtlas-Offline-'+version;root=out/name
if root.exists():raise SystemExit('Output folder already exists. Use a new output directory.')
root.mkdir();atlas=root/'atlas';atlas.mkdir()
for p in sorted(D.rglob('*')):
 rel=p.relative_to(D)
 if '.openai' in rel.parts:continue
 if p.is_symlink():raise ValueError('Source symlink is not allowed: '+str(p))
 if p.is_file():q=atlas/rel;q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,q)
for p in sorted((R/'offline').glob('*')):
 if p.is_file():shutil.copy2(p,root/p.name)
for p in sorted((R/'offline/app').glob('*')):
 if p.is_file():shutil.copy2(p,atlas/p.name)
# Edition marker comes from the package builder, not a hostname probe.
for edition_page in ['learn.html','review.html','larynx.html','trachea.html','main-bronchi.html','lobar-bronchi.html','segmental-bronchi.html']:
 p=atlas/edition_page;p.write_text(p.read_text().replace('<head>','<head><meta name="human-atlas-edition" content="offline">',1))
source=R/'docs/source-archive/hra-oral/hra-tongue/selected-source.glb';raw=source.read_bytes();assert len(raw)==16646736 and H(raw)=='33d747da33bd2c647b268e554e4489b6cea20ae702a428488ecc766a7ff54de4';file=atlas/'assets/offline-tongue-source.glb';file.write_bytes(raw)
asset={'file':'assets/offline-tongue-source.glb','bytes':len(raw),'sha256':H(raw),'objects':5,'positions':555960,'triangles':276246,'source':'hra-oral','changes':'No array/geometry/index/material-value changes in retained source GLB; local viewer uses teaching display materials.'}
assets=J(atlas/'data/assets.json');assets.append(asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
salivary_source=R/'docs/source-archive/salivary-candidates/selected-source.glb';salivary_raw=salivary_source.read_bytes();assert len(salivary_raw)==4060040 and H(salivary_raw)=='5ad9059db8e5b470b5f0081f2b39542c927b6e8750744ae3b01746381466a18c';(atlas/'assets/offline-salivary-source.glb').write_bytes(salivary_raw)
salivary_asset={'file':'assets/offline-salivary-source.glb','bytes':len(salivary_raw),'sha256':H(salivary_raw),'objects':6,'positions':79452,'triangles':39470,'source':'hra-salivary','changes':'Exact selected-source arrays, source index types, hierarchy and original material values; teaching display materials only.'}
assets.append(salivary_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
from dental_payload import payload as dental_payload
dental_raw=dental_payload('selected-source.glb');assert len(dental_raw)==60406864 and H(dental_raw)=='14808e598e8f96e5a4db8a42df9fde4a3b09c6d2e3c1c5ef28d8ac7f0a5bd0dd';(atlas/'assets/offline-dental-source.glb').write_bytes(dental_raw)
dental_asset={'file':'assets/offline-dental-source.glb','bytes':len(dental_raw),'sha256':H(dental_raw),'objects':4,'positions':2062129,'triangles':912467,'source':'hra-dental','changes':'Original position/normal arrays, ordered source indices/types, hierarchy and material values retained; display-only teaching materials.'}
assets.append(dental_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
import importlib.util
palate_spec=importlib.util.spec_from_file_location('palate_payload',R/'docs/source-archive/palate-candidates/read_payload.py');palate_module=importlib.util.module_from_spec(palate_spec);palate_spec.loader.exec_module(palate_module);palate_raw=palate_module.payload();assert len(palate_raw)==22581984 and H(palate_raw)=='efcbe50bca44fbfbcabfb017202d164481d0a16b730b4ee24e2dda55193e4208';(atlas/'assets/offline-palate-source.glb').write_bytes(palate_raw)
palate_asset={'file':'assets/offline-palate-source.glb','bytes':len(palate_raw),'sha256':H(palate_raw),'objects':6,'positions':755789,'triangles':376619,'source':'hra-palate','changes':'Exact source positions/normals/orderedindices/types/hierarchy/material values; teaching display materials only.'}
assets.append(palate_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
larynx_raw=(R/'docs/source-archive/larynx-candidates/selected-source.glb').read_bytes();assert len(larynx_raw)==464844 and H(larynx_raw)=='3bc878a60860573c266de7f43f54adbd903272827ebc95808fe7e487f1890e3b';(atlas/'assets/offline-larynx-source.glb').write_bytes(larynx_raw)
larynx_asset={'file':'assets/offline-larynx-source.glb','bytes':len(larynx_raw),'sha256':H(larynx_raw),'objects':7,'positions':8761,'triangles':17491,'source':'hra-larynx','changes':'Exact position/normal/COLOR_0/orderedUInt16index bytes, hierarchy and material values; teaching display materials only.'}
assets.append(larynx_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
trachea_raw=(R/'docs/source-archive/trachea-candidates/selected-source.glb').read_bytes();assert len(trachea_raw)==730252 and H(trachea_raw)=='c128753be1bc038613cf22996831117ed7f090e16ecd9a0577882ebed4ab0e2a';(atlas/'assets/offline-trachea-source.glb').write_bytes(trachea_raw)
trachea_asset={'file':'assets/offline-trachea-source.glb','bytes':len(trachea_raw),'sha256':H(trachea_raw),'objects':3,'positions':13988,'triangles':27720,'source':'hra-trachea','changes':'Exact arrays, source index types, hierarchy and material values; separate teaching materials only.'}
assets.append(trachea_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
main_bronchi_raw=(R/'docs/source-archive/main-bronchi-candidates/selected-source.glb').read_bytes();assert len(main_bronchi_raw)==2859608 and H(main_bronchi_raw)=='647953d1d88d55e9c84a68b9f711fa4288e06deda97e58b48c33e0fb2bcfe809';(atlas/'assets/offline-main-bronchi-source.glb').write_bytes(main_bronchi_raw)
main_bronchi_asset={'file':'assets/offline-main-bronchi-source.glb','bytes':len(main_bronchi_raw),'sha256':H(main_bronchi_raw),'objects':4,'positions':66460,'triangles':33865,'source':'hra-main-bronchi','changes':'Exact14arrays/index types, materials including emissive values and parent hierarchy retained; teaching display materials separate.'}
assets.append(main_bronchi_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
lobar_bronchi_raw=(R/'docs/source-archive/lobar-bronchi-candidates/selected-source.glb').read_bytes();assert len(lobar_bronchi_raw)==4401084 and H(lobar_bronchi_raw)=='bd9f63b56fabda5b601f921a19c27a0d11e8b52acad31a0ac30b00e7a8af8b7c';(atlas/'assets/offline-lobar-bronchi-source.glb').write_bytes(lobar_bronchi_raw)
lobar_bronchi_asset={'file':'assets/offline-lobar-bronchi-source.glb','bytes':len(lobar_bronchi_raw),'sha256':H(lobar_bronchi_raw),'objects':7,'positions':102390,'triangles':52697,'source':'hra-lobar-bronchi','changes':'All23originalarrays/index types, material values, side-branch hierarchy and extras retained; teaching display materials separate.'}
assets.append(lobar_bronchi_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
segmental_spec=importlib.util.spec_from_file_location('segmental_payload',R/'docs/source-archive/segmental-bronchi-candidates/read_payload.py');segmental_module=importlib.util.module_from_spec(segmental_spec);segmental_spec.loader.exec_module(segmental_module);segmental_raw=segmental_module.payload();assert len(segmental_raw)==18140704 and H(segmental_raw)=='f5415376f251cdef7805752a665bf4cc0f9217b75d6f0bb8b3ff881329f461f6';(atlas/'assets/offline-segmental-bronchi-source.glb').write_bytes(segmental_raw)
segmental_bronchi_asset={'file':'assets/offline-segmental-bronchi-source.glb','bytes':len(segmental_raw),'sha256':H(segmental_raw),'objects':22,'positions':395507,'triangles':207636,'source':'hra-segmental-bronchi','changes':'All68originalarrays, mixed UInt32cartilage/UInt16airway indices, absent airway colours, material values, side containers and hierarchy retained; display materials separate.'}
assets.append(segmental_bronchi_asset);(atlas/'data/assets.json').write_text(json.dumps(assets,indent=2)+'\n')
local={'release':version,'edition':'portable-offline-prototype','nativeApplication':False,'requirements':['Python3.10+','Modern browser; WebGL2 for3D'],'coreAssetsLocal':True,'externalConnectionsPolicy':"connect-src 'self'",'citationsRequireInternet':True,'tongueAsset':asset,'salivaryAsset':salivary_asset,'dentalAsset':dental_asset,'palateAsset':palate_asset,'larynxAsset':larynx_asset,'tracheaAsset':trachea_asset,'mainBronchiAsset':main_bronchi_asset,'lobarBronchiAsset':lobar_bronchi_asset,'segmentalBronchiAsset':segmental_bronchi_asset,'browserTested':False,'deviceTested':False,'medicalApproval':False};(atlas/'data/offline-edition.json').write_text(json.dumps(local,indent=2)+'\n')
# The downloaded runtime adds a local-only navigation link; the hosted page remains a projection study.
p=atlas/'oral.html';s=p.read_text();s=s.replace('</footer>','<p><a href="offline-tongue.html">Open full-quality local3Dsource →</a></p></footer>');p.write_text(s)
head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip();dirty=bool(subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip());files=[]
for p in sorted(root.rglob('*')):
 if p.is_symlink():raise ValueError('No symlinks in output.')
 if not p.is_file():continue
 raw=p.read_bytes();files.append({'file':str(p.relative_to(root)),'bytes':len(raw),'sha256':H(raw)})
manifest={'release':version,'sourceCommit':head,'sourceTreeDirtyAtBuild':dirty,'edition':'portable-offline-prototype','runtimeModelGLBs':60,'baseRuntimeModelGLBs':51,'additionalExactTongueGLB':asset,'additionalExactSalivaryGLB':salivary_asset,'additionalExactDentalGLB':dental_asset,'additionalExactPalateGLB':palate_asset,'additionalExactLarynxGLB':larynx_asset,'additionalExactTracheaGLB':trachea_asset,'additionalExactMainBronchiGLB':main_bronchi_asset,'additionalExactLobarBronchiGLB':lobar_bronchi_asset,'additionalExactSegmentalBronchiGLB':segmental_bronchi_asset,'files':files,'manifestSelfHashExcluded':True,'browserTested':False,'medicalApproval':False};(root/'package-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
archive=out/(name+'.zip')
with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p in sorted(root.rglob('*')):
  if not p.is_file():continue
  info=zipfile.ZipInfo(str(p.relative_to(out)),(2026,10,27,0,0,0));info.create_system=3;mode=0o755 if p.suffix in {'.py','.sh','.command'} else 0o644;info.external_attr=(stat.S_IFREG|mode)<<16;info.compress_type=zipfile.ZIP_DEFLATED;z.writestr(info,p.read_bytes())
receipt={'release':version,'root':str(root),'archive':str(archive),'archiveBytes':archive.stat().st_size,'archiveSHA256':H(archive.read_bytes()),'files':len(files)+1,'payloadBytes':sum(x['bytes'] for x in files),'sourceCommit':head,'sourceTreeDirtyAtBuild':dirty,'browserTested':False,'deviceTested':False,'medicalApproval':False};(out/'offline-build.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
