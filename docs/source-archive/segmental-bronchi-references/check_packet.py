"""Independent all-member integrity and bounded-card check; no network."""
from pathlib import Path
from html import unescape
import hashlib,json,re
O=Path(__file__).resolve().parent
m=json.loads((O/'manifest.json').read_text());checks=0

def ck(x):
 global checks
 assert x
 checks+=1
ck(m['release']=='0.57.0' and m['status']=='draft' and m['expertApproval'] is False)
expected={x['file'] for x in m['files']}|{'manifest.json'}
ck({str(p.relative_to(O)) for p in O.rglob('*') if p.is_file()}==expected)
for item in m['files']:
 b=(O/item['file']).read_bytes();ck(len(b)==item['bytes']);ck(hashlib.sha256(b).hexdigest()==item['sha256']);ck(len(b)<8*1024*1024)
cards=json.loads((O/'segmental-bronchi-sources.json').read_text())
ck([c['id'] for c in cards]==['sg-variation','sg-hg-lung','sg-columbia','sg-ttuhsc'])
for c in cards:ck(c['reviewStatus']=='draft' and c['expertReviewer'] is None and c['expertReviewedAt'] is None)
receipts=json.loads((O/'retrieval-receipts.json').read_text());ck(len(receipts)==6)
for r in receipts:
 b=(O/r['file']).read_bytes();ck(len(b)==r['bytes'] and hashlib.sha256(b).hexdigest()==r['sha256']);ck(r['repeatedDirectAttempt'] is False)
 if r['id']=='sg-leeds-excluded':ck(r['status']==403 and r['sourceContent'] is False and r['activeCard'] is False)
 else:ck(r['status']==200 and r['sourceContent'] is True and r['challenge'] is False)

def text(ident):
 r=next(r for r in receipts if r['id']==ident)
 return ' '.join(unescape(re.sub('<[^>]*>',' ',(O/r['file']).read_text())).split())
for term in ['Nomenclature of pulmonary bronchi','166 patients','apicoposterior','superior ( B 4 )','inferior ( B 5 )']:
 ck(term in text('sg-variation'))
for term in ['segmental (tertiary) bronchus','superior lingular and inferior lingular']:
 ck(term in text('sg-ttuhsc'))
ck('intrapulmonary bronchus' in text('sg-columbia-slides'))
print(json.dumps({'assertions':checks,'members':len(m['files']),'cards':len(cards),'exactReceipts':len(receipts),'allDraft':True,'noMedicalApproval':True,'manifestSHA256':hashlib.sha256((O/'manifest.json').read_bytes()).hexdigest()}))
