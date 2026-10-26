from pathlib import Path
import urllib.request,urllib.parse,json,hashlib,datetime,re
from concurrent.futures import ThreadPoolExecutor
S=Path(__file__).resolve().parent
jobs=[('openstax-thoracic-cage','https://openstax.org/books/anatomy-and-physiology-2e/pages/7-4-the-thoracic-cage','html'),('uberon-label-collisions','https://pmc.ncbi.nlm.nih.gov/articles/PMC4089931/','html'),('hra-reference-listing','https://humanatlas.io/3d-reference-library?organ=All+Organs&version=10','html')]
for file,curie in [('UBERON-0002205-graph','UBERON_0002205'),('UBERON-2001553-graph','UBERON_2001553')]:
 iri='http://purl.obolibrary.org/obo/'+curie;encoded=urllib.parse.quote(urllib.parse.quote(iri,safe=''),safe='');jobs.append((file,'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms/'+encoded+'/graph','json'))
def fetch(job):
 key,url,ext=job;fn='raw/'+key+'.'+ext;now=datetime.datetime.now(datetime.timezone.utc).isoformat()
 try:
  resp=urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (Human Atlas source audit)'}),timeout=30);raw=resp.read();(S/fn).write_bytes(raw);low=re.sub(r'<[^>]+>',' ',raw.decode('utf-8','replace')).lower();return {'id':key,'url':url,'file':fn,'status':resp.status,'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest(),'retrievedAt':now,'selectedTermsPresent':{q:q.lower() in low for q in ['sternum','manubrium','xiphoid','UBERON:0002205','UBERON_2001553','intercalarium','Weberian']}}
 except Exception as e:return {'id':key,'url':url,'retrievedAt':now,'error':str(e)}
rows=list(ThreadPoolExecutor(max_workers=4).map(fetch,jobs));(S/'extra-receipts.json').write_text(json.dumps(rows,indent=2)+'\n');print(json.dumps(rows,indent=2))
