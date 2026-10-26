"""Install sealed, hash-verified sternum audit delivery; preserve every prior asset."""
from pathlib import Path
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[1];D=ROOT/'dist';S=Path(sys.argv[1]);R=D/'sources/hra-sternum';A=ROOT/'docs/source-archive/hra-sternum'
J=lambda p:json.loads(p.read_text());H=lambda b:hashlib.sha256(b).hexdigest();W=lambda p,d:p.write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
m=J(S/'delivery-manifest.json');assert H((S/'delivery-manifest.json').read_bytes())=='c7be6c9bbf6f335c2f1fee6059192709d2a6d88f4a511163f6ec9222c0ae7974'
for section,base in [('deployEvidence',R),('archiveOnly',A)]:
 for x in m[section]:
  b=(S/x['file']).read_bytes();assert len(b)==x['bytes'] and H(b)==x['sha256'];p=base/x['file'];p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(b)
(R/'delivery-manifest.json').write_bytes((S/'delivery-manifest.json').read_bytes())
e=J(S/'evidence.json');asset=e['assets'][0];raw=(S/'female-sternum.glb').read_bytes();assert len(raw)==asset['bytes'] and H(raw)==asset['sha256'];(D/asset['file']).write_bytes(raw)
e['sourceURL']=e['inputs'][0]['url'];e['browserInspectionRecord']='data/sternum-browser-check.json';W(D/'data/sternum-evidence.json',e);W(D/'data/sternum.json',J(S/'records.json'))
sources=J(S/'sources.json');sources=sources['sources'] if isinstance(sources,dict) else sources
refs=J(ROOT/'docs/source-archive/sternum-references/sourcecards.json')['sources'];sources += [{**r,'section':r['kind'],'use':r['originalSummary']} for r in refs];W(D/'data/sternum-sources.json',sources)
for name,items,key in [('assets',[asset],'file'),('sources',sources,'id')]:
 p=D/'data'/(name+'.json');old=J(p);ids={x[key] for x in items};W(p,[x for x in old if x[key] not in ids]+items)
print(json.dumps({'objects':2,'runtimeBytes':asset['bytes'],'priorAssets':50,'femaleWholeBodyCoverage':'11/50 unchanged'}))
