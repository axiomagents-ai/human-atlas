"""Default: exact GLB on stdout. --verify: all logical payload hashes. --out: full original packet."""
import argparse,json,sys,shutil
from pathlib import Path
from dental_payload import payload,O
ap=argparse.ArgumentParser();ap.add_argument('--verify',action='store_true');ap.add_argument('--out',type=Path);a=ap.parse_args()
if a.verify or a.out:
 data=payload(verify_all=True)
 if a.out:
  a.out.mkdir(parents=True,exist_ok=False);logical=json.loads((O/'logical-manifest.json').read_text())
  for f in logical['files']:
   b=data[f['file']] if f['file'] in data else (O/f['file']).read_bytes();(a.out/f['file']).write_bytes(b)
  (a.out/'manifest.json').write_bytes((O/'logical-manifest.json').read_bytes())
 print(json.dumps({'status':'passed','logicalPayloadFiles':len(data),'logicalBytes':sum(map(len,data.values())),'materialized':str(a.out) if a.out else None}))
else:sys.stdout.buffer.write(payload('selected-source.glb'))
