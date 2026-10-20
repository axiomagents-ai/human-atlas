"""Restore the two published source images without accepting changed bytes.

Uses only the pinned URLs, size and SHA-256 from the tracked asset manifest.
No image processing, corpus mirroring or medical acceptance is performed.
"""
from pathlib import Path
import hashlib
import json
import urllib.request

root = Path(__file__).resolve().parents[1] / 'dist'
for asset in json.loads((root / 'data/bone-tissue-assets.json').read_text()):
    target = root / asset['file']
    data = target.read_bytes() if target.exists() else urllib.request.urlopen(asset['url'], timeout=60).read()
    if len(data) != asset['bytes'] or hashlib.sha256(data).hexdigest() != asset['sha256']:
        raise RuntimeError(f"Source bytes differ from the pinned release: {asset['file']}")
    target.parent.mkdir(parents=True, exist_ok=True)
    if not target.exists():
        target.write_bytes(data)
    print(f"Verified original: {asset['file']}")
