"""Local HTTP contract tests only. No browser, external request, GPU or device acceptance."""
from pathlib import Path
import importlib.util,sys,tempfile,threading,http.client,json,hashlib,concurrent.futures
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[1];spec=importlib.util.spec_from_file_location('atlas_launcher',R/'offline/launch.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
cases=0
with tempfile.TemporaryDirectory() as tmp:
 root=Path(tmp);atlas=root/'atlas';atlas.mkdir();(atlas/'offline-home.html').write_text('<!doctype html><h1>Local atlas fixture</h1>');(atlas/'test.js').write_text('export const local = true;');(atlas/'test.json').write_text('{"local":true}');(atlas/'model.glb').write_bytes(bytes(range(256))*16);(atlas/'empty.txt').write_bytes(b'');(root/'secret.txt').write_text('outside');(atlas/'nested').mkdir();(atlas/'link').symlink_to(root/'secret.txt');(atlas/'linked-dir').symlink_to(root,target_is_directory=True)
 files=[dict(file=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in [atlas/'offline-home.html',atlas/'test.js',atlas/'test.json',atlas/'model.glb',atlas/'empty.txt']];(root/'package-manifest.json').write_text(json.dumps(dict(files=files)));assert m.verify(root)['files']==files
 original=(atlas/'test.js').read_bytes();(atlas/'test.js').write_bytes(b'changed')
 try:m.verify(root);raise AssertionError('Changed file was accepted')
 except ValueError:cases+=1
 (atlas/'test.js').write_bytes(original)
 server=m.AtlasServer(atlas,0);assert server.server_address[0]=='127.0.0.1';thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start();port=server.server_port
 def req(path,method='GET',headers=None):
  c=http.client.HTTPConnection('127.0.0.1',port,timeout=5);c.request(method,path,headers=headers or {});r=c.getresponse();result=(r.status,dict(r.getheaders()),r.read());c.close();return result
 try:
  for path,ctype in [('/','text/html'),('/test.js','text/javascript'),('/test.json','application/json'),('/model.glb','model/gltf-binary')]:
   status,h,b=req(path);assert status==200 and h['Content-Type'].startswith(ctype);assert "connect-src 'self'" in h['Content-Security-Policy'] and "frame-ancestors 'self'" in h['Content-Security-Policy'];assert h['Cache-Control']=='no-store' and h['X-Content-Type-Options']=='nosniff';assert 'Access-Control-Allow-Origin' not in h;cases+=1
  for path in ['/../secret.txt','/%2e%2e/secret.txt','/nested/%2e%2e/test.js','/.git/config','/linked-dir/secret.txt','/link','/nested\\secret']:
   assert req(path)[0] in [403,404];cases+=1
  for path in ['/missing','/nested/','/data/.openai/hosting.json']:assert req(path)[0] in [403,404];cases+=1
  assert req('/test.js',headers={'Host':'evil.invalid:'+str(port)})[0]==403;cases+=1
  assert req('https://evil.invalid/test.js',headers={'Host':'127.0.0.1:'+str(port)})[0]==400;cases+=1
  for method in ['POST','PUT','DELETE','PATCH','OPTIONS']:assert req('/test.js',method)[0]==405;cases+=1
  for value,start,end in [('bytes=0-15',0,15),('bytes=4090-',4090,4095),('bytes=-8',4088,4095),('bytes=4000-9999',4000,4095)]:
   status,h,b=req('/model.glb',headers={'Range':value});assert status==206 and b==(atlas/'model.glb').read_bytes()[start:end+1];assert h['Content-Range']==f'bytes {start}-{end}/4096';cases+=1
  for bad in ['bytes=4096-','bytes=1-0','bytes=-0','bytes=0-1,3-4','bytes=-','bogus']:
   status,h,b=req('/model.glb',headers={'Range':bad});assert status==416 and h['Content-Range']=='bytes */4096' and b==b'';cases+=1
  status,h,b=req('/model.glb','HEAD',{'Range':'bytes=1-10'});assert status==206 and h['Content-Length']=='10' and b==b'';cases+=1
  assert req('/empty.txt')[2]==b'';assert req('/empty.txt',headers={'Range':'bytes=0-'})[0]==416;cases+=2
  with concurrent.futures.ThreadPoolExecutor(4) as pool:assert all(x[0]==200 for x in pool.map(req,['/model.glb']*16));cases+=16
  try:m.AtlasServer(atlas,port);raise AssertionError('Occupied port was accepted')
  except OSError:cases+=1
 finally:server.shutdown();server.server_close();thread.join(timeout=5)
result={'release':'0.43.0','status':'passed','httpContractCases':cases,'bindAddress':'127.0.0.1','readOnlyMethods':True,'pathAndHostGuards':True,'rangeAndMIMETypes':True,'localOnlyCSP':True,'externalRequestsMadeByTest':0,'browserTested':False,'deviceTested':False,'medicalApproval':False,'limitations':['Python loopbackHTTP fixture tests only. No browser/CSP execution, source-link browsing, GPU/Mol*, OS launcher, accessibility or learner acceptance.']};(R/'dist/data/offline-server-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
