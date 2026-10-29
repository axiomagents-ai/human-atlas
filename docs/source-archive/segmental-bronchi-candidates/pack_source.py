"""Deterministically losslessly pack selected source binaries, retaining all metadata.
Run after audit, independent check and documentation are final. Source .bin/GLB
members must exist; reader --out NEWFOLDER can restore a fresh original packet.
The physical manifest is generated last. Never store bytecode in this folder.
"""
from pathlib import Path
import argparse,gzip,hashlib,io,json,tarfile
ap=argparse.ArgumentParser();ap.add_argument('--folder',type=Path,default=Path(__file__).resolve().parent);a=ap.parse_args();O=a.folder
H=lambda b:hashlib.sha256(b).hexdigest()
def pin(p):
 b=p.read_bytes();return {'file':p.name,'bytes':len(b),'sha256':H(b)}
def save(p,d):p.write_text(json.dumps(d,indent=2)+'\n')
binaries=sorted([*O.glob('*.bin'),O/'selected-source.glb'],key=lambda p:p.name)
assert len(binaries)==69 and all(p.is_file() for p in binaries)
metadata=[O/n for n in ['README.md','audit.json','audit_segmental_bronchi.py','check_segmental_bronchi.py','independent-check.json','inventory.json','pack_source.py','read_payload.py']]
assert all(p.is_file() for p in metadata)
logical={'source':'Exact retained HRA segmental-bronchi source packet','files':sorted([pin(p) for p in binaries+metadata],key=lambda f:f['file']),'manifestSelfHashExcluded':True,'policy':'All arrays and source metadata retained without repair or biological/scientific approval.'}
save(O/'logical-manifest.json',logical)
buffer=io.BytesIO()
with tarfile.open(fileobj=buffer,mode='w',format=tarfile.USTAR_FORMAT) as archive:
 for p in binaries:
  b=p.read_bytes();info=tarfile.TarInfo(p.name);info.size=len(b);info.mode=0o644;info.mtime=0;info.uid=info.gid=0;info.uname=info.gname='';archive.addfile(info,io.BytesIO(b))
raw=gzip.compress(buffer.getvalue(),compresslevel=9,mtime=0);parts=[]
for i,start in enumerate(range(0,len(raw),8000000)):
 p=O/f'payload.tar.gz.part{i:03d}';p.write_bytes(raw[start:start+8000000]);parts.append(pin(p))
index={'format':'lossless-gzip-tar-parts-v1','compressedBytes':len(raw),'compressedSHA256':H(raw),'parts':parts,'files':[pin(p) for p in binaries],'logicalManifestSHA256':H((O/'logical-manifest.json').read_bytes())}
save(O/'payload-index.json',index)
for p in binaries:p.unlink()
files=sorted([p for p in O.iterdir() if p.name!='manifest.json'],key=lambda p:p.name);assert all(p.is_file() and p.stat().st_size<8388608 for p in files)
save(O/'manifest.json',{'source':'Exact retained HRA segmental-bronchi source packet','files':[pin(p) for p in files],'manifestSelfHashExcluded':True,'policy':'Every physical member pinned;69 exact original binary members retained in lossless chunks. No scientific or browser approval.'})
print(json.dumps({'physicalFiles':len(files)+1,'physicalBytes':sum(p.stat().st_size for p in O.iterdir()),'manifestSHA256':H((O/'manifest.json').read_bytes()),'logicalMembers':len(logical['files']),'logicalBytes':sum(f['bytes'] for f in logical['files']),'logicalManifestSHA256':index['logicalManifestSHA256'],'compressedBytes':len(raw),'compressedSHA256':H(raw),'parts':parts}))
