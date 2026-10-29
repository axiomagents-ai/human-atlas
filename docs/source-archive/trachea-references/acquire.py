"""One ordinary direct attempt per primary URL; retain non-source responses honestly."""
from pathlib import Path
import urllib.request, urllib.error, json, hashlib, datetime
O = Path(__file__).resolve().parent
(O/'raw').mkdir(exist_ok=True)
urls = {
 'tr-hg-human': 'https://histologyguide.org/slideview/MH-136-trachea/17-slide-1.html',
 'tr-leeds': 'https://histology.leeds.ac.uk/home/respiratory/conducting/',
 'tr-columbia': 'https://histologylab.ctl.columbia.edu/lab11/respiratory-system-micrographs/',
 'tr-nci-carina': 'https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carina-of-trachea'
}
checks = {
 'tr-hg-human': [b'MH 136', b'basement membrane', b'Trachealis'],
 'tr-leeds': [b'sub-mucosa', b'sero-mucous'],
 'tr-columbia': [b'Trachea (human)', b'basal cells'],
 'tr-nci-carina': [b'A ridge at the base', b'right and left main bronchi']
}
rows = json.loads((O/'retrieval-receipts.json').read_text()) if (O/'retrieval-receipts.json').exists() else []
seen = {x['id'] for x in rows}
for id, url in urls.items():
 if id in seen: continue
 row = {'id': id, 'url': url, 'attemptedAtUTC': datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  try: r = urllib.request.urlopen(url, timeout=40)
  except urllib.error.HTTPError as response: r = response
  raw = r.read()
  challenge = any(s in raw.lower() for s in [b'checking your browser', b'recaptcha', b'checking if the site connection is secure'])
  file = 'raw/'+id+'-response.html'
  (O/file).write_bytes(raw)
  content = r.status == 200 and not challenge and all(s.lower() in raw.lower() for s in checks[id])
  row.update({'status':r.status, 'finalURL':r.url, 'contentType':r.headers.get('content-type'), 'bytes':len(raw), 'sha256':hashlib.sha256(raw).hexdigest(), 'file':file, 'sourceContent':content, 'challenge':challenge, 'contentCheck':'Expected claim-specific strings present' if content else 'Response does not establish the intended source content'})
 except Exception as error: row.update({'error':str(error), 'sourceContent':False})
 rows.append(row)
(O/'retrieval-receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
