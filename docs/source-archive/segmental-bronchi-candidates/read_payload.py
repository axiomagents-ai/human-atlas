"""Read the exact segmental-bronchi payload. No geometry or array changes."""
from pathlib import Path,PurePosixPath
import argparse,hashlib,io,json,sys,tarfile
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent
H=lambda b:hashlib.sha256(b).hexdigest()
def strict_physical():
 manifest=json.loads((O/'manifest.json').read_text());expected={f['file']:f for f in manifest['files']}
 assert len(expected)==len(manifest['files']) and set(p.name for p in O.iterdir())==set(expected)|{'manifest.json'}
 for name,f in expected.items():
  assert Path(name).name==name;path=O/name;assert path.is_file() and not path.is_symlink();b=path.read_bytes();assert len(b)==f['bytes'] and H(b)==f['sha256']
 return manifest

def payload(name='selected-source.glb',verify_all=False):
 strict_physical();index=json.loads((O/'payload-index.json').read_text());parts=[]
 for p in index['parts']:
  assert Path(p['file']).name==p['file'];b=(O/p['file']).read_bytes();assert len(b)==p['bytes'] and H(b)==p['sha256'];parts.append(b)
 raw=b''.join(parts);assert len(raw)==index['compressedBytes'] and H(raw)==index['compressedSHA256'];assert H((O/'logical-manifest.json').read_bytes())==index['logicalManifestSHA256'];expected={f['file']:f for f in index['files']};assert len(expected)==len(index['files']);result={}
 with tarfile.open(fileobj=io.BytesIO(raw),mode='r:gz') as archive:
  members=archive.getmembers();assert {m.name for m in members}==set(expected) and len(members)==len(expected)
  for m in members:
   path=PurePosixPath(m.name);assert m.isfile() and not path.is_absolute() and '..' not in path.parts and len(path.parts)==1
   if not verify_all and m.name!=name:continue
   b=archive.extractfile(m).read();f=expected[m.name];assert len(b)==f['bytes'] and H(b)==f['sha256'];result[m.name]=b
 if verify_all:
  logical=json.loads((O/'logical-manifest.json').read_text());assert len({f['file'] for f in logical['files']})==len(logical['files'])
  for f in logical['files']:
   assert Path(f['file']).name==f['file'];b=result[f['file']] if f['file'] in result else (O/f['file']).read_bytes();assert len(b)==f['bytes'] and H(b)==f['sha256']
 return result if verify_all else result[name]
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--glb',action='store_true');ap.add_argument('--verify',action='store_true');ap.add_argument('--out',type=Path);a=ap.parse_args()
 if a.verify or a.out:
  data=payload(verify_all=True)
  if a.out:
   a.out.mkdir(parents=True,exist_ok=False);logical=json.loads((O/'logical-manifest.json').read_text())
   for f in logical['files']:
    b=data[f['file']] if f['file'] in data else (O/f['file']).read_bytes();(a.out/f['file']).write_bytes(b)
   (a.out/'manifest.json').write_bytes((O/'logical-manifest.json').read_bytes())
  print(json.dumps({'status':'passed','logicalPayloadFiles':len(data),'logicalPayloadBytes':sum(map(len,data.values())),'materialized':str(a.out) if a.out else None}))
 else:sys.stdout.buffer.write(payload())
