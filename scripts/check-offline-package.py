"""Independent ZIP extraction/hash + actual loopbackHTTP payload test. No browser execution."""
from pathlib import Path,PurePosixPath
import argparse,concurrent.futures,hashlib,http.client,importlib.util,json,os,stat,sys,tempfile,threading,urllib.parse,zipfile,subprocess
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[1];D=R/'dist';H=lambda b:hashlib.sha256(b).hexdigest();ap=argparse.ArgumentParser();ap.add_argument('--zip',type=Path,required=True);ap.add_argument('--report',type=Path,required=True);ap.add_argument('--require-clean',action='store_true');args=ap.parse_args();seen=set();version=json.loads((R/'package.json').read_text())['version'];package_name='HumanAtlas-Offline-'+version
with tempfile.TemporaryDirectory(prefix='atlas-offline-verify-') as tmp:
 temp=Path(tmp)
 with zipfile.ZipFile(args.zip) as z:
  assert z.testzip() is None
  for i in z.infolist():
   path=PurePosixPath(i.filename);assert not path.is_absolute() and '..' not in path.parts and i.filename not in seen;seen.add(i.filename);assert not stat.S_ISLNK(i.external_attr>>16);assert path.parts[0]==package_name
   dest=temp/str(path);dest.parent.mkdir(parents=True,exist_ok=True);dest.write_bytes(z.read(i));dest.chmod((i.external_attr>>16)&0o777)
 root=temp/package_name;manifest=json.load(open(root/'package-manifest.json'));assert manifest['release']==version
 if args.require_clean:
  assert not manifest['sourceTreeDirtyAtBuild'];assert manifest['sourceCommit']==subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip();assert not subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip()
 expected={x['file'] for x in manifest['files']}|{'package-manifest.json'};assert expected=={str(p.relative_to(root)) for p in root.rglob('*') if p.is_file()}
 for x in manifest['files']:
  b=(root/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256']
 base=json.load(open(D/'data/assets.json'));assert len(base)==51
 for x in base:assert (root/'atlas'/x['file']).read_bytes()==(D/x['file']).read_bytes()
 full=root/'atlas/assets/offline-tongue-source.glb';assert full.stat().st_size==16646736 and H(full.read_bytes())=='33d747da33bd2c647b268e554e4489b6cea20ae702a428488ecc766a7ff54de4';assert len(json.load(open(root/'atlas/data/assets.json')))==60;assert manifest['runtimeModelGLBs']==60
 full_salivary=root/'atlas/assets/offline-salivary-source.glb';assert full_salivary.stat().st_size==4060040 and H(full_salivary.read_bytes())=='5ad9059db8e5b470b5f0081f2b39542c927b6e8750744ae3b01746381466a18c'
 full_dental=root/'atlas/assets/offline-dental-source.glb';assert full_dental.stat().st_size==60406864 and H(full_dental.read_bytes())=='14808e598e8f96e5a4db8a42df9fde4a3b09c6d2e3c1c5ef28d8ac7f0a5bd0dd'
 full_palate=root/'atlas/assets/offline-palate-source.glb';assert full_palate.stat().st_size==22581984 and H(full_palate.read_bytes())=='efcbe50bca44fbfbcabfb017202d164481d0a16b730b4ee24e2dda55193e4208'
 full_larynx=root/'atlas/assets/offline-larynx-source.glb';assert full_larynx.stat().st_size==464844 and H(full_larynx.read_bytes())=='3bc878a60860573c266de7f43f54adbd903272827ebc95808fe7e487f1890e3b'
 full_trachea=root/'atlas/assets/offline-trachea-source.glb';assert full_trachea.stat().st_size==730252 and H(full_trachea.read_bytes())=='c128753be1bc038613cf22996831117ed7f090e16ecd9a0577882ebed4ab0e2a'
 full_main_bronchi=root/'atlas/assets/offline-main-bronchi-source.glb';assert full_main_bronchi.stat().st_size==2859608 and H(full_main_bronchi.read_bytes())=='647953d1d88d55e9c84a68b9f711fa4288e06deda97e58b48c33e0fb2bcfe809'
 full_lobar_bronchi=root/'atlas/assets/offline-lobar-bronchi-source.glb';assert full_lobar_bronchi.stat().st_size==4401084 and H(full_lobar_bronchi.read_bytes())=='bd9f63b56fabda5b601f921a19c27a0d11e8b52acad31a0ac30b00e7a8af8b7c'
 full_segmental=root/'atlas/assets/offline-segmental-bronchi-source.glb';assert full_segmental.stat().st_size==18140704 and H(full_segmental.read_bytes())=='f5415376f251cdef7805752a665bf4cc0f9217b75d6f0bb8b3ff881329f461f6'
 for p in ['Start-Mac.command','Start-Linux.sh','launch.py']:assert (root/p).stat().st_mode&stat.S_IXUSR
 result=subprocess.run([sys.executable,str(root/'launch.py'),'--verify-only'],capture_output=True,text=True,timeout=30);assert result.returncode==0,result.stderr
 spec=importlib.util.spec_from_file_location('package_launcher',root/'launch.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);server=m.AtlasServer(root/'atlas',0);thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();port=server.server_port
 resources=[x for x in manifest['files'] if x['file'].startswith('atlas/')];totalHTTP=0
 def get(x):
  c=http.client.HTTPConnection('127.0.0.1',port,timeout=30);c.request('GET','/'+urllib.parse.quote(x['file'][6:]));r=c.getresponse();b=r.read();assert r.status==200,(x['file'],r.status);assert H(b)==x['sha256'];assert "connect-src 'self'" in r.getheader('Content-Security-Policy');c.close();return len(b)
 try:
  with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:totalHTTP=sum(pool.map(get,resources))
 finally:server.shutdown();server.server_close();thread.join(timeout=5)
 # Actual packaged edition markers and lesson content must match the shared backup fingerprint.
 for page in ['learn.html','review.html','larynx.html','trachea.html','main-bronchi.html','lobar-bronchi.html','segmental-bronchi.html']:
  assert '<meta name="human-atlas-edition" content="offline">' in (root/'atlas'/page).read_text()
 schema=json.load(open(root/'atlas/data/backup-schema.json'))
 for item in schema['offlineSourceFiles']:assert H((root/'atlas'/item['file']).read_bytes())==item['sha256']
 learning=json.load(open(root/'atlas/data/learning.json'));assert learning['version']=='0.57.0'
 tour=next(t for t in learning['tours'] if t['id']=='palate-depth');assert len(tour['steps'])==6
 for item in tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 larynx_tour=next(t for t in learning['tours'] if t['id']=='larynx-depth');assert len(larynx_tour['steps'])==6
 for item in larynx_tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 trachea_tour=next(t for t in learning['tours'] if t['id']=='trachea-depth');assert len(trachea_tour['steps'])==6
 for item in trachea_tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 main_bronchi_tour=next(t for t in learning['tours'] if t['id']=='main-bronchi-depth');assert len(main_bronchi_tour['steps'])==6
 for item in main_bronchi_tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 lobar_bronchi_tour=next(t for t in learning['tours'] if t['id']=='lobar-bronchi-depth');assert len(lobar_bronchi_tour['steps'])==6
 for item in lobar_bronchi_tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 segmental_tour=next(t for t in learning['tours'] if t['id']=='segmental-bronchi-depth');assert len(segmental_tour['steps'])==6
 for item in segmental_tour['steps']:
  file,fragment=item['href'].split('#');assert 'id="'+fragment+'"' in (root/'atlas'/file).read_text()
 # Every model is a self-contained GLB, so active buffer/image resources need no CDN or decoder.
 import struct,re
 for page in (root/'atlas').glob('offline-*.html'):
  match=re.search(r'<script type="importmap">(.*?)</script>',page.read_text())
  if match:
   imports=json.loads(match[1])['imports'];assert imports['three']=='./vendor/build/three.module.js';assert imports['three/addons/']=='./vendor/examples/jsm/';assert (page.parent/imports['three']).is_file();assert (page.parent/imports['three/addons/']).is_dir()
 for p in (root/'atlas/assets').glob('*.glb'):
  b=p.read_bytes();n=struct.unpack_from('<I',b,12)[0];d=json.loads(b[20:20+n]);assert all('uri' not in x for x in d.get('buffers',[]));assert all('uri' not in x for x in d.get('images',[]));assert not d.get('extensionsRequired')
report={'release':version,'status':'passed','archive':str(args.zip),'archiveSHA256':H(args.zip.read_bytes()),'archiveBytes':args.zip.stat().st_size,'sourceCommit':manifest['sourceCommit'],'sourceTreeDirtyAtBuild':manifest['sourceTreeDirtyAtBuild'],'zipFilesVerified':len(seen),'httpFilesCompared':len(resources),'httpPayloadBytesCompared':totalHTTP,'baseRuntimeGLBsPreserved':51,'additionalExactTongueGLB':True,'additionalExactSalivaryGLB':True,'additionalExactDentalGLB':True,'additionalExactPalateGLB':True,'additionalExactLarynxGLB':True,'additionalExactTracheaGLB':True,'additionalExactMainBronchiGLB':True,'additionalExactLobarBronchiGLB':True,'additionalExactSegmentalBronchiGLB':True,'localRuntimeGLBs':60,'launcherVerifyOnlyPassed':True,'loopbackHTTPAssetsPassed':True,'externalRequestsMadeByTest':0,'browserTested':False,'deviceTested':False,'medicalApproval':False,'limitations':['ZIP/file/launcher-checksum and actualPython loopbackHTTP payload tests, plus static model dependency inspection. No browser execution/traffic, WebGL/Mol*, Mac/Windows shell launch, accessibility or learner acceptance.']};args.report.parent.mkdir(parents=True,exist_ok=True);args.report.write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report))
