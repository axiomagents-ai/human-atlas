"""Read the exact dental source payload from lossless, bounded Git members."""
from pathlib import Path,PurePosixPath
import hashlib,io,json,tarfile
R=Path(__file__).resolve().parents[1];O=R/'docs/source-archive/dental-candidates';H=lambda b:hashlib.sha256(b).hexdigest()
def payload(name=None,verify_all=False):
 index=json.loads((O/'payload-index.json').read_text());parts=[]
 for p in index['parts']:
  assert Path(p['file']).name==p['file'];b=(O/p['file']).read_bytes();assert len(b)==p['bytes'] and H(b)==p['sha256'];parts.append(b)
 raw=b''.join(parts);assert len(raw)==index['compressedBytes'] and H(raw)==index['compressedSHA256'];assert H((O/'logical-manifest.json').read_bytes())==index['logicalManifestSHA256'];expected={f['file']:f for f in index['files']};assert len(expected)==len(index['files']);result={}
 with tarfile.open(fileobj=io.BytesIO(raw),mode='r:gz') as archive:
  members=archive.getmembers();assert {m.name for m in members}==set(expected) and len(members)==len(expected)
  for m in members:
   path=PurePosixPath(m.name);assert m.isfile() and not path.is_absolute() and '..' not in path.parts and len(path.parts)==1
   if not verify_all and m.name!=name:continue
   b=archive.extractfile(m).read();f=expected[m.name];assert len(b)==f['bytes'] and H(b)==f['sha256'];result[m.name]=b
 if name is not None:return result[name]
 return result
