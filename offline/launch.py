#!/usr/bin/env python3
"""Human Atlas portable prototype. Local, read-only static files; no external services."""
from __future__ import annotations
import argparse,hashlib,http.server,json,mimetypes,os,re,sys,threading,urllib.parse,webbrowser
from pathlib import Path
ROOT=Path(__file__).resolve().parent
CSP="default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: blob:; font-src 'self' data:; connect-src 'self'; worker-src 'self' blob:; frame-src 'self'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'self'"
MIME={'.js':'text/javascript','.mjs':'text/javascript','.json':'application/json','.glb':'model/gltf-binary','.cif':'chemical/x-cif','.wasm':'application/wasm','.svg':'image/svg+xml'}
def verify(root=ROOT):
 root=Path(root).resolve();manifest=json.loads((root/'package-manifest.json').read_text(encoding='utf-8'))
 for item in manifest['files']:
  name=Path(item['file'])
  if name.is_absolute() or '..' in name.parts:raise ValueError('Invalid package path.')
  file=root/name
  if root not in file.resolve().parents:raise ValueError('Package path leaves its folder.')
  if any(p.is_symlink() for p in [file,*list(file.parents)[:len(name.parts)-1]]) or not file.is_file() or file.stat().st_size!=item['bytes']:raise ValueError('Missing or changed file: '+item['file'])
  if hashlib.sha256(file.read_bytes()).hexdigest()!=item['sha256']:raise ValueError('Changed file: '+item['file'])
 return manifest
class AtlasServer(http.server.ThreadingHTTPServer):
 daemon_threads=True
 def __init__(self,root,port):
  self.atlas_root=Path(root).resolve();super().__init__(('127.0.0.1',port),AtlasHandler)
class AtlasHandler(http.server.BaseHTTPRequestHandler):
 protocol_version='HTTP/1.1'
 server_version='HumanAtlasLocal/0.43'
 def log_message(self,*args):pass
 def end_headers(self):
  self.send_header('Content-Security-Policy',CSP);self.send_header('X-Content-Type-Options','nosniff');self.send_header('Referrer-Policy','no-referrer');self.send_header('Cache-Control','no-store');super().end_headers()
 def reject(self,status,message):
  data=message.encode();self.send_response(status);self.send_header('Content-Type','text/plain; charset=utf-8');self.send_header('Content-Length',str(len(data)));self.end_headers()
  if self.command!='HEAD':self.wfile.write(data)
 def do_GET(self):self.serve_file()
 def do_HEAD(self):self.serve_file()
 def do_POST(self):self.reject(405,'This local edition is read-only.')
 do_PUT=do_POST;do_DELETE=do_POST;do_PATCH=do_POST;do_OPTIONS=do_POST
 def serve_file(self):
  allowed={'127.0.0.1:'+str(self.server.server_port),'localhost:'+str(self.server.server_port)}
  if self.headers.get('Host') not in allowed:return self.reject(403,'Use the local address printed by the launcher.')
  q=urllib.parse.urlsplit(self.path)
  if q.scheme or q.netloc:return self.reject(400,'Use a local file path.')
  try:rel=urllib.parse.unquote(q.path,errors='strict')
  except (UnicodeError,ValueError):return self.reject(400,'Invalid path.')
  if '\x00' in rel or '\\' in rel or any(p in {'.','..'} or p.startswith('.') for p in rel.split('/') if p):return self.reject(403,'That path is outside the local atlas.')
  rel=rel.lstrip('/') or 'offline-home.html';root=self.server.atlas_root
  file=root/rel
  if file.is_symlink():return self.reject(403,'Links outside this package are unavailable.')
  try:resolved=file.resolve(strict=True)
  except (FileNotFoundError,OSError):return self.reject(404,'Local study file not found.')
  if root not in resolved.parents or not resolved.is_file():return self.reject(404,'Local study file not found.')
  if any(p.is_symlink() for p in [file,*list(file.parents)[:len(file.relative_to(root).parts)-1]]):return self.reject(403,'Linked paths are unavailable.')
  size=resolved.stat().st_size;start=0;end=size-1;status=200;range_header=self.headers.get('Range')
  if range_header:
   match=re.fullmatch(r'bytes=(\d*)-(\d*)',range_header)
   if not match or not any(match.groups()):return self.bad_range(size)
   a,b=match.groups()
   if a:start=int(a);end=min(int(b),size-1) if b else size-1
   else:
    length=int(b)
    if length<=0:return self.bad_range(size)
    start=max(0,size-length)
   if start>=size or start>end:return self.bad_range(size)
   status=206
  self.send_response(status);self.send_header('Content-Type',MIME.get(resolved.suffix.lower(),mimetypes.guess_type(str(resolved))[0] or 'application/octet-stream'));self.send_header('Content-Length',str(end-start+1));self.send_header('Accept-Ranges','bytes')
  if status==206:self.send_header('Content-Range',f'bytes {start}-{end}/{size}')
  self.end_headers()
  if self.command=='HEAD':return
  try:
   with resolved.open('rb') as f:
    f.seek(start);remaining=end-start+1
    while remaining:
     data=f.read(min(1024*1024,remaining))
     if not data:break
     self.wfile.write(data);remaining-=len(data)
  except (BrokenPipeError,ConnectionResetError):pass
 def bad_range(self,size):
  self.send_response(416);self.send_header('Content-Range','bytes */'+str(size));self.send_header('Content-Length','0');self.end_headers()
def main():
 ap=argparse.ArgumentParser(description='Run the Human Atlas portable research prototype locally.');ap.add_argument('--port',type=int,default=8765);ap.add_argument('--no-browser',action='store_true');ap.add_argument('--verify-only',action='store_true');args=ap.parse_args()
 if sys.version_info<(3,10):ap.error('Python3.10 or newer is required.')
 if not 0<=args.port<=65535:ap.error('Choose a port from0 through65535.')
 try:
  print('Checking local atlas files…',flush=True);manifest=verify();print('Local files verified. Research prototype; independent review remains open.',flush=True)
  if args.verify_only:return 0
  server=AtlasServer(ROOT/'atlas',args.port)
 except (OSError,ValueError,KeyError) as exc:print('Could not start: '+str(exc),file=sys.stderr);print('If port8765 is busy, close the earlier atlas launcher or choose --port 8766.',file=sys.stderr);return 1
 url='http://127.0.0.1:'+str(server.server_port)+'/offline-home.html';print('Open '+url,flush=True);print('Keep this window open. Press Control+C here to stop the atlas.',flush=True)
 if not args.no_browser:threading.Timer(.3,lambda:webbrowser.open(url,new=2)).start()
 try:server.serve_forever(poll_interval=.2)
 except KeyboardInterrupt:print('\nAtlas stopped. Local browser study marks remain in this browser.',flush=True)
 finally:server.server_close()
 return 0
if __name__=='__main__':raise SystemExit(main())
