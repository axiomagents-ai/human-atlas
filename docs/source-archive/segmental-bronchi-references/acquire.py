"""Acquire at most one ordinary response per new exact URL; retain old receipts.
No challenge bypass or automatic retry. Completed receipts are reused on rerun.
"""
from pathlib import Path
import datetime,hashlib,json,urllib.request,urllib.error
O=Path(__file__).resolve().parent
PRIOR=O.parent/'lobar-bronchi-references'

def write_json(path,obj):path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def acquire():
 existing=json.loads((O/'retrieval-receipts.json').read_text()) if (O/'retrieval-receipts.json').exists() else []
 rows={x['id']:x for x in existing}
 old=json.loads((PRIOR/'retrieval-receipts.json').read_text())
 for prior_id,new_id in [('lb-hg-lung','sg-hg-lung'),('lb-columbia','sg-columbia'),('lb-columbia-slides','sg-columbia-slides'),('lb-leeds','sg-leeds-excluded')]:
  if new_id in rows:continue
  src=next(x for x in old if x['id']==prior_id);b=(PRIOR/src['file']).read_bytes()
  assert len(b)==src['bytes'] and hashlib.sha256(b).hexdigest()==src['sha256']
  dest='raw/'+new_id+'-retained-response.html';(O/dest).write_bytes(b)
  row={**src,'id':new_id,'file':dest,'retainedFrom':'../lobar-bronchi-references/retrieval-receipts.json:'+prior_id,'repeatedDirectAttempt':False}
  if new_id=='sg-leeds-excluded':row.update(activeCard=False,adoptedClaims=False,qualification='Historical denied403 receipt retained only; no current request and no active source card.')
  rows[new_id]=row
 for ident,url in [('sg-variation','https://atm.amegroups.org/article/view/91832/html'),('sg-ttuhsc','https://anatomy.ttuhscep.edu/schemes/lungs_ans.html')]:
  if ident in rows:continue
  stamp=datetime.datetime.now(datetime.timezone.utc).isoformat();body=b'';headers={};status=None;final=url;error=None
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'HumanAtlas source audit (educational research)'}),timeout=25) as response:
    body=response.read();headers=dict(response.headers);status=response.status;final=response.geturl()
  except urllib.error.HTTPError as e:body=e.read();status=e.code;error=str(e);headers=dict(e.headers)
  except Exception as e:error=str(e)
  path='raw/'+ident+'-response.html';(O/path).write_bytes(body)
  lower=body.lower();challenge=any(x in lower for x in (b'recaptcha',b'checking your browser',b'cf-chl-'))
  source_content=status==200 and not challenge and (b'Nomenclature of pulmonary bronchi' in body if ident=='sg-variation' else b'segmental (tertiary) bronchus' in body)
  rows[ident]={'id':ident,'url':url,'attemptedAtUTC':stamp,'status':status,'finalURL':final,'contentType':next((v for k,v in headers.items() if k.lower()=='content-type'),None),'bytes':len(body),'sha256':hashlib.sha256(body).hexdigest(),'file':path,'sourceContent':source_content,'challenge':challenge,'error':error,'repeatedDirectAttempt':False}
  write_json(O/'retrieval-receipts.json',list(rows.values()))
 write_json(O/'retrieval-receipts.json',list(rows.values()))
if __name__=='__main__':acquire()
