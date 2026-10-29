"""Bounded primary-reference acquisition; publisher challenges retained as non-source responses."""
from pathlib import Path
import urllib.request,urllib.error,json,hashlib,datetime
O=Path(__file__).resolve().parent
urls={
'lx-umich':'https://sites.google.com/a/umich.edu/bluelink/curricula/anatomy-403/respiratory-system/respiratory-los',
'lx-umn-epiglottis':'https://cbs-histology02.oit.umn.edu/slideview/MH-038-039-epiglottis/17-slide-1.html',
'lx-umn-larynx':'https://cbs-histology02.oit.umn.edu/slideview/MH-135-larynx/17-slide-1.html',
'lx-sato-2025':'https://pmc.ncbi.nlm.nih.gov/articles/PMC11705496/',
'lx-sato-pubmed':'https://pubmed.ncbi.nlm.nih.gov/39780856/',
'lx-hg-epiglottis':'https://histologyguide.org/slideview/MH-038-039-epiglottis/17-slide-1.html',
'lx-hg-larynx':'https://histologyguide.org/slideview/MH-135-larynx/17-slide-1.html'
}
rows=json.loads((O/'retrieval-receipts.json').read_text()) if (O/'retrieval-receipts.json').exists() else []
seen={row['id'] for row in rows}
for id,url in urls.items():
 if id in seen:continue
 row={'id':id,'url':url,'attemptedAtUTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  try:r=urllib.request.urlopen(url,timeout=40)
  except urllib.error.HTTPError as response:r=response
  raw=r.read();challenge=any(x in raw.lower() for x in [b'checking your browser',b'recaptcha',b'checking if the site connection is secure'])
  file='raw/'+id+('-challenge' if challenge else '-response')+'.html';(O/file).write_bytes(raw);row.update({'status':r.status,'finalURL':r.url,'contentType':r.headers.get('content-type'),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'file':file,'sourceContent':r.status==200 and not challenge,'challenge':challenge})
 except Exception as e:row['error']=str(e)
 rows.append(row)
(O/'retrieval-receipts.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
