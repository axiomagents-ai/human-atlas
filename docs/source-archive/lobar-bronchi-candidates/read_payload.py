"""Read the exact small raw lobar-bronchi source packet. --glb emits binary; --verify checks the packet.
Unlike larger source packets, every member fits below8MiB, so no lossless chunk storage is needed.
"""
from pathlib import Path,PurePosixPath
import argparse,hashlib,json,shutil,sys
sys.dont_write_bytecode=True
O=Path(__file__).resolve().parent;H=lambda b:hashlib.sha256(b).hexdigest()
def files():
 index=json.loads((O/'manifest.json').read_text());expected={f['file']:f for f in index['files']};assert len(expected)==len(index['files'])
 for name in expected:
  path=PurePosixPath(name);assert not path.is_absolute() and len(path.parts)==1 and '..' not in path.parts
 return expected

def payload(name='selected-source.glb',verify_all=False):
 expected=files();selected=[n for n in expected if n.endswith(('.bin','.glb'))] if verify_all else [name];result={}
 for key in selected:
  f=expected[key];p=O/key;assert p.is_file() and not p.is_symlink();b=p.read_bytes();assert len(b)==f['bytes'] and H(b)==f['sha256'];result[key]=b
 return result if verify_all else result[name]

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--glb',action='store_true');ap.add_argument('--verify',action='store_true');ap.add_argument('--out',type=Path);a=ap.parse_args()
 if a.verify or a.out:
  expected=files();all_bytes={}
  for name,f in expected.items():
   p=O/name;assert p.is_file() and not p.is_symlink();b=p.read_bytes();assert len(b)==f['bytes'] and H(b)==f['sha256'];all_bytes[name]=b
  if a.out:
   a.out.mkdir(parents=True,exist_ok=False)
   for name,b in all_bytes.items():(a.out/name).write_bytes(b)
   (a.out/'manifest.json').write_bytes((O/'manifest.json').read_bytes())
  data=payload(verify_all=True);print(json.dumps({'status':'passed','packetFiles':len(expected),'packetBytes':sum(map(len,all_bytes.values())),'logicalPayloadFiles':len(data),'logicalPayloadBytes':sum(map(len,data.values())),'materialized':str(a.out) if a.out else None}))
 else:sys.stdout.buffer.write(payload())
