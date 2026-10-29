"""Retain previously acquired exact primary responses, then one ordinary UAMS request. No bypass/retry."""
from pathlib import Path
import json,hashlib,datetime,urllib.request,urllib.error
O=Path(__file__).resolve().parent;P=O.parent/'main-bronchi-references';H=lambda b:hashlib.sha256(b).hexdigest()
old=json.loads((P/'retrieval-receipts.json').read_text());rows=[]
for old_id,new_id in [('mb-hg-lung','lb-hg-lung'),('mb-columbia','lb-columbia'),('mb-columbia-slides','lb-columbia-slides'),('mb-leeds','lb-leeds')]:
 r=next(r for r in old if r['id']==old_id);b=(P/r['file']).read_bytes();assert len(b)==r['bytes']and H(b)==r['sha256'];file='raw/'+new_id+'-retained-response.html';(O/file).write_bytes(b);rows.append(dict(r,id=new_id,file=file,retainedFrom='../main-bronchi-references/retrieval-receipts.json:'+old_id,repeatedDirectAttempt=False))
# Never repeat a completed new request during reproduction.
existing=json.loads((O/'retrieval-receipts.json').read_text())if(O/'retrieval-receipts.json').exists()else[]
prior=next((r for r in existing if r['id']=='lb-uams-thorax'),None)
if prior:rows.append(prior)
else:
 url='https://medicine.uams.edu/neuroscience/education/medical-school-courses/human-structure-module/anatomy-tables/viscera-tables/visceral-structures-of-the-thorax/'
 row={'id':'lb-uams-thorax','url':url,'attemptedAtUTC':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  try:r=urllib.request.urlopen(url,timeout=40)
  except urllib.error.HTTPError as response:r=response
  raw=r.read();file='raw/lb-uams-thorax-response.html';(O/file).write_bytes(raw);challenge=any(x in raw.lower()for x in[b'checking your browser',b'recaptcha',b'checking if the site connection is secure']);content=r.status==200 and not challenge and all(x in raw.lower()for x in[b'bronchus, secondary',b'lobar bronchi',b'upper, middle, lower']);row.update(status=r.status,finalURL=r.url,contentType=r.headers.get('content-type'),bytes=len(raw),sha256=H(raw),file=file,sourceContent=content,challenge=challenge,contentCheck='Bounded secondary/lobar name strings present'if content else'Response does not establish intended content')
 except Exception as e:row.update(error=str(e),sourceContent=False)
 rows.append(row)
(O/'retrieval-receipts.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
