"""Ordinary exact-URL acquisition, no access bypass; prior Leeds403 is retained, not retried."""
from pathlib import Path
import urllib.request,urllib.error,json,hashlib,datetime
O=Path(__file__).resolve().parent; prior=O.parent/'trachea-references'
urls={
 'mb-digital-main':'https://digitalhistology.org/organs-systems/respiratory/extrapulmonary-passages/trachea-and-primary-bronchus/trachea-3a/',
 'mb-hg-lung':'https://histologyguide.org/slideview/MH-139-lung/17-slide-1.html',
 'mb-columbia':'https://histologylab.ctl.columbia.edu/lab11/',
 'mb-columbia-slides':'https://histologylab.ctl.columbia.edu/lab11/respiratory-system-slides/'
}
checks={'mb-digital-main':[b'cartilage rings',b'cartilage plates',b'University of Michigan'],'mb-hg-lung':[b'MH 139',b'Club Cells',b'Smooth Muscle'],'mb-columbia':[b'No cartilage',b'no glands',b'Bronchioles'],'mb-columbia-slides':[b'intrapulmonary bronchus',b'cartilage plates']}
rows=json.loads((O/'retrieval-receipts.json').read_text())if(O/'retrieval-receipts.json').exists()else[]
seen={r['id']for r in rows}
if 'mb-leeds'not in seen:
 r=next(x for x in json.loads((prior/'retrieval-receipts.json').read_text())if x['id']=='tr-leeds');r=dict(r,id='mb-leeds',file='raw/mb-leeds-retained-403.html',retainedFrom='../trachea-references/retrieval-receipts.json:tr-leeds',repeatedDirectAttempt=False);(O/r['file']).write_bytes((prior/'raw/tr-leeds-response.html').read_bytes());rows.append(r)
for id,url in urls.items():
 if id in seen:continue
 row={'id':id,'url':url,'attemptedAtUTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  try:r=urllib.request.urlopen(url,timeout=40)
  except urllib.error.HTTPError as response:r=response
  raw=r.read();file='raw/'+id+'-response.html';(O/file).write_bytes(raw);challenge=any(x in raw.lower()for x in[b'checking your browser',b'recaptcha',b'checking if the site connection is secure']);content=r.status==200 and not challenge and all(x.lower()in raw.lower()for x in checks[id]);row.update(status=r.status,finalURL=r.url,contentType=r.headers.get('content-type'),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),file=file,sourceContent=content,challenge=challenge,contentCheck='Claim-specific expected strings present'if content else'Response does not establish intended source content')
 except Exception as e:row.update(error=str(e),sourceContent=False)
 rows.append(row)
(O/'retrieval-receipts.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
