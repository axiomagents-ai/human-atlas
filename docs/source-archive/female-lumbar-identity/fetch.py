from pathlib import Path
import urllib.request, urllib.error, json, hashlib, datetime, concurrent.futures
ROOT=Path(__file__).resolve().parent
RAW=ROOT/'archive'/'raw'
URLS={
'UBERON-0007255.json':'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?obo_id=UBERON%3A0007255',
'FMA-16037.json':'https://www.ebi.ac.uk/ols4/api/ontologies/fma/terms?iri=http%3A%2F%2Fpurl.org%2Fsig%2Font%2Ffma%2Ffma16037',
'UBERON-0001092.json':'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?obo_id=UBERON%3A0001092',
'openstax-vertebral-column.html':'https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column',
'abola-2019-pmc.html':'https://pmc.ncbi.nlm.nih.gov/articles/PMC6745636/',
'abola-2019-europepmc.xml':'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6745636/fullTextXML'
}
def get(item):
 name,url=item
 receipt={'requestedUrl':url,'requestedAt':datetime.datetime.now(datetime.timezone.utc).isoformat()}
 try:
  request=urllib.request.Request(url,headers={'User-Agent':'HumanAtlasSourceAudit/0.39 research; metadata verification'})
  try: r=urllib.request.urlopen(request,timeout=55)
  except urllib.error.HTTPError as e: r=e
  b=r.read();(RAW/name).write_bytes(b)
  receipt.update(httpStatus=r.status,finalUrl=r.url,headers=dict(r.headers),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),savedAs='raw/'+name)
 except Exception as e: receipt['error']=repr(e)
 return name,receipt
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex: receipts=dict(ex.map(get,URLS.items()))
for name in ['UBERON-0007255.json','FMA-16037.json','UBERON-0001092.json']:
 try:
  d=json.loads((RAW/name).read_bytes()); term=d['_embedded']['terms'][0]
  link=term.get('_links',{}).get('graph',{}).get('href')
  if link:
   graphname=name.replace('.json','-graph.json');gn,rr=get((graphname,link.replace('http://','https://',1)));receipts[gn]=rr
 except Exception as e: receipts[name]['parseError']=repr(e)
(ROOT/'archive'/'download-receipts.json').write_text(json.dumps(receipts,indent=2)+'\n')
for n,r in receipts.items(): print(n,r.get('httpStatus'),r.get('bytes'),r.get('error',r.get('parseError','')))
