from pathlib import Path
from html.parser import HTMLParser
import re,json,hashlib,struct,collections,datetime
R=Path('/workspace/sites/human-atlas');D=R/'dist';O=Path(__file__).resolve().parent
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
resources=[];anchors=[]
class Parser(HTMLParser):
 def __init__(self,file):super().__init__();self.file=file
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if tag=='a' and a.get('href','').startswith(('http://','https://')):anchors.append({'file':self.file,'url':a['href']})
  key='src' if tag in ['script','img','iframe','source','video','audio'] else 'href' if tag=='link' and any(x in a.get('rel','') for x in ['stylesheet','icon','preload','modulepreload']) else None
  if key and key in a:resources.append({'file':self.file,'tag':tag,'url':a[key]})
for p in sorted(D.glob('*.html')):Parser(p.name).feed(p.read_text())
css=[]
for p in sorted(D.glob('*.css')):
 for u in re.findall(r'url\([\"\']?([^\)\"\']+)',p.read_text()):css.append({'file':p.name,'url':u})
loads=[];imports=[]
for p in sorted(D.glob('*.js')):
 s=p.read_text()
 for m in re.finditer(r'(?:fetch|loadStructureFromUrl|loadAsync|new\s+Worker|new\s+WebSocket)\s*\(([^;\n]{0,180})',s):loads.append({'file':p.name,'line':s[:m.start()].count('\n')+1,'expression':m.group(0)[:200]})
 for m in re.finditer(r'(?:from\s*|import\s*\()([\"\'])([^\"\']+)\1',s):imports.append({'file':p.name,'specifier':m.group(2)})
glb=[]
for a in json.loads((D/'data/assets.json').read_text()):
 p=D/a['file']
 with p.open('rb') as f:
  header=f.read(20);size,kind=struct.unpack_from('<II',header,12);assert kind==0x4e4f534a;doc=json.loads(f.read(size))
 uris=[x['uri'] for group in ['buffers','images'] for x in doc.get(group,[]) if 'uri'in x]
 glb.append({'file':a['file'],'externalUris':[u for u in uris if not u.startswith('data:')],'extensionsRequired':doc.get('extensionsRequired',[])})
licences=[{'file':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':H(p)} for p in sorted(D.rglob('*')) if p.is_file() and ('credit' in p.name.lower() or 'license' in p.name.lower())]
ms=(D/'vendor/molstar/molstar.js').read_text();vendorUrls=sorted(set(re.findall(r'https?://[^\s\"\'<>`\\]+',ms)))
result={'auditedAt':'2026-10-27','scope':'Static audit of retained Human Atlas runtime; no browser or external network execution','root':str(R),'appOwnedHTMLCount':len(list(D.glob('*.html'))),'appOwnedJSCount':len(list(D.glob('*.js'))),'automaticLiteralHTMLResources':resources,'remoteLiteralHTMLResources':[r for r in resources if r['url'].startswith(('http://','https://'))],'literalHTMLRemoteAnchors':anchors,'cssUrlReferences':css,'remoteCSSReferences':[r for r in css if r['url'].startswith(('http://','https://'))],'appOwnedNetworkLoadExpressions':loads,'literalRemoteAppLoadExpressions':[r for r in loads if re.search(r"\((?:[\"\']|`)(?:https?:)?//",r['expression'])],'appOwnedImportSpecifiers':imports,'runtimeGLBReferences':glb,'licenceAndCreditFiles':licences,'molstarVendorURLStrings':vendorUrls,'molecularEntryFiles':[x['asset']['file'] for x in json.loads((D/'data/molecular-catalogue.json').read_text())], 'findings':[
 {'id':'local-core','status':'static-supported','claim':'App-owned automatic loaders use local data, GLB, SVG, microscopy and mmCIF assets; literal HTML/CSS automatic-resource references contain no remote URLs.'},
 {'id':'molecular-defaults','status':'browser-unverified','claim':'Molecule wrappers disable extensions and volume streaming and load local mmCIF files. Vendored Molstar still contains remote endpoints/defaults, so static inspection alone cannot prove zero attempted requests or offline WebGL success.'},
 {'id':'local-server','status':'required','claim':'ES modules/fetch/import maps need a loopback HTTP origin. Opening index.html via file:// is not a supported offline launch.'},
 {'id':'outbound-links','status':'intentional-online-extras','claim':'Academic citation/DOI/licence/official original-source/wwPDB validation-report anchors can require internet if clicked. Remote URLs in evidence/source JSON are provenance, not automatically fetched by the app loaders examined.'},
 {'id':'browser-state','status':'origin-bound','claim':'Saved views/progress remain browser-local and origin-specific. Stable loopback hostname/port matters; cloud browser progress is not automatically transferred.'},
 {'id':'full-tongue','status':'separate-retained-source','claim':'The exact full tongue selection is archived outside dist. Copy it plus attribution into the offline package; dist oral.html alone provides only projections.'}
 ],'limitations':['No browser traffic capture, rendering, worker execution, clipboard, storage, nativeMac/iPad or accessibility verification.','Vendored libraries include dormant remote capabilities and many unused modules; URL-string occurrence is not proof of runtime access.','Literal-resource scanning does not resolve every dynamic JS template; source/API expressions and relevant runtime manifests were separately inspected.']}
(O/'findings.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'html':result['appOwnedHTMLCount'],'js':result['appOwnedJSCount'],'remoteHTMLResources':len(result['remoteLiteralHTMLResources']),'remoteCSSResources':len(result['remoteCSSReferences']),'literalRemoteAppLoadExpressions':len(result['literalRemoteAppLoadExpressions']),'literalHTMLRemoteAnchors':len(anchors),'GLBs':len(glb),'GLBsWithExternalUris':sum(bool(x['externalUris'])for x in glb),'licenceCreditFiles':len(licences),'vendorUrlStrings':len(vendorUrls)},indent=2))
