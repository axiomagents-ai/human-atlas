"""Capture exact primary publisher HTML; no artwork or passages are deployed."""
from pathlib import Path
import urllib.request,urllib.error,json,hashlib,concurrent.futures
R=Path(__file__).resolve().parent
sources=[('dt-leeds','https://histology.leeds.ac.uk/home/oral/mouth/'),('dt-mcgill','https://audilab.bme.mcgill.ca/HA/html/oc_27_E.html'),('dt-uzh','https://e-learn.anatomy.uzh.ch/anatomie/Histologie/histo_HTML/histo_S_Verdauung/verdauung_14.html'),('dt-nlm-periodontium','https://www.ncbi.nlm.nih.gov/mesh/D010519')]
def fetch(pair):
 id,url=pair;receipt={'id':id,'url':url,'accessed':'2026-10-28'}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'HumanAtlas-reference-audit/0.47 (educational source verification)'}),timeout=25) as response:
   data=response.read();receipt.update(status=response.status,finalUrl=response.url,contentType=response.headers.get('Content-Type',''),retrieval='exact publisher response')
 except urllib.error.HTTPError as e:
  data=e.read();receipt.update(status=e.code,finalUrl=e.url,contentType=e.headers.get('Content-Type',''),retrieval='publisher error response; not source content')
 except Exception as e:
  data=str(e).encode();receipt.update(status=None,retrieval='transport error; not source content',error=str(e))
 file='raw/'+id+('-error' if receipt.get('status')!=200 else '')+('.html' if b'<' in data[:1000] else '.txt');(R/file).write_bytes(data);receipt.update(file=file,bytes=len(data),sha256=hashlib.sha256(data).hexdigest());return receipt
receipts=list(concurrent.futures.ThreadPoolExecutor(max_workers=4).map(fetch,sources));(R/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n');print(json.dumps(receipts,indent=2))
