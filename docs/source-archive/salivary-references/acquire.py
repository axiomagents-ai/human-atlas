"""One-shot publisher response capture; no retry loops or copied deployed art."""
from pathlib import Path
import urllib.request,urllib.error,json,hashlib,concurrent.futures
R=Path(__file__).resolve().parent
sources=[('sg-columbia','https://histologylab.ctl.columbia.edu/lab17/major-salivary-glands/'),('sg-columbia-legacy','https://www.columbia.edu/itc/hs/medical/sbpm_histology_2009/lab/lab14_salivaryglands.html'),('sg-leeds','https://histology.leeds.ac.uk/home/oral/salivary/'),('sg-basel-sublingual','https://tales.nmc.unibas.ch/en/histology-12/drusen-allgemeine-histologie-40/sublingual-gland-233'),('sg-basel-submandibular','https://tales.nmc.unibas.ch/en/histology-12/drusen-allgemeine-histologie-40/submandibular-gland-1-235'),('sg-nidcr','https://www.nidcr.nih.gov/health-info/saliva-salivary-gland-disorders'),('sg-duke','https://histology.oit.duke.edu/MBS/Videos/Histo/2015-Histo-SalivaryGlands/2015-Histo-SalivaryGlands-SLIDES.pdf'),('sg-yamashina','https://www.jstage.jst.go.jp/article/aohc/62/4/62_4_347/_article'),('sg-tandler','https://doi.org/10.4172/2157-7099.1000218')]
def fetch(pair):
 id,url=pair;receipt={'id':id,'url':url,'accessed':'2026-10-27'}
 try:
  with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'HumanAtlas-reference-audit/0.45 (educational source verification)'}),timeout=25) as response:
   data=response.read();receipt.update(status=response.status,finalUrl=response.url,contentType=response.headers.get('Content-Type',''),retrieval='exact publisher response')
 except urllib.error.HTTPError as e:data=e.read();receipt.update(status=e.code,finalUrl=e.url,contentType=e.headers.get('Content-Type',''),retrieval='publisher error response; not source content')
 except Exception as e:data=str(e).encode();receipt.update(status=None,retrieval='transport error; not source content',error=str(e))
 suffix='.pdf' if data.startswith(b'%PDF') else '.html' if b'<' in data[:1000] else '.txt';file='raw/'+id+('-error' if receipt.get('status')!=200 else '')+suffix;(R/file).write_bytes(data);receipt.update(file=file,bytes=len(data),sha256=hashlib.sha256(data).hexdigest());return receipt
receipts=list(concurrent.futures.ThreadPoolExecutor(max_workers=6).map(fetch,sources));(R/'receipts.json').write_text(json.dumps(receipts,indent=2)+'\n');print(json.dumps(receipts,indent=2))
