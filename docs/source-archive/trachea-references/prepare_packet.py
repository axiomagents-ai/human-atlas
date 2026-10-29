"""Prepare bounded factual paraphrases and pin every acquisition member."""
from pathlib import Path
import hashlib, json
O = Path(__file__).resolve().parent
def write(name, data):
 (O/name).write_text(json.dumps(data, indent=2)+'\n')
base = {'accessed':'2026-10-29', 'reviewStatus':'draft', 'expertReviewer':None, 'expertReviewedAt':None}
records = [
 {'id':'tr-hg-human', 'title':'Brelje & Sorenson Histology Guide · human trachea MH136', 'url':'https://histologyguide.org/slideview/MH-136-trachea/17-slide-1.html',
  'use':'Human teaching context distinguishes pseudostratified ciliated/goblet lining, basement membrane and lamina propria from hyaline cartilage and smooth trachealis muscle.',
  'specimen':'MH136 human trachea, H&E; University of Minnesota specimen source identified by the original authors.',
  'limitations':'The teaching tree groups glands under lamina propria. Do not treat that navigation tree as a complete wall-layer map; use Leeds for the explicit submucosal gland distinction. Not registered to HRA surfaces.',
  'retrieval':'Exact ordinary direct-response HTML and successful web-open verified separately; see receipts.',
  'license':'Brelje/Sorenson copyright. No artwork reuse asserted; independent factual paraphrases only, no slide imagery or prose passages deployed.'},
 {'id':'tr-leeds', 'title':'University of Leeds · tracheal mucosa and submucosa', 'url':'https://histology.leeds.ac.uk/home/respiratory/conducting/',
  'use':'The tracheal mucosa comprises epithelium and lamina propria; mixed seromucous glands are identified in the submucosa. Hyaline cartilage and smooth trachealis muscle are different tissue contexts.',
  'specimen':'University histology teaching page; no donor identity or specimen species asserted here.',
  'limitations':'Use the tracheal tissue distinctions only. No numerical ring count, function simulation or complete HRA wall segmentation inferred.',
  'retrieval':'Successful normalized web-open primary content; direct response qualification retained in receipts. No access-control bypass.',
  'license':'University of Leeds copyright. No publisher artwork or prose passages deployed; independent factual paraphrases only.'},
 {'id':'tr-columbia', 'title':'Columbia University · human tracheal lining cell context', 'url':'https://histologylab.ctl.columbia.edu/lab11/respiratory-system-micrographs/',
  'use':'The human trachea paragraph distinguishes ciliated and goblet cells reaching the lumen from basal cells restricted to the basal region.',
  'specimen':'Human paragraph cites Ross and Pawlina, Histology, fifth edition, 2006. The separately labelled tracheal-lining electron micrograph is bat.',
  'limitations':'Do not present the bat micrograph as human or copy textbook artwork. The three named cell types are a bounded teaching comparison, not a complete cell inventory or an HRA cellular segmentation.',
  'retrieval':'Exact ordinary direct-response HTML and successful web-open verified separately; see receipts.',
  'license':'University/textbook teaching copyright; no artwork reuse asserted. Facts paraphrased only; no micrographs or prose passages deployed.'},
 {'id':'tr-nci-carina', 'title':'National Cancer Institute · carina of trachea', 'url':'https://www.cancer.gov/publications/dictionaries/cancer-terms/def/carina-of-trachea',
  'use':'Terminology identifies the ridge at the tracheal division separating the openings of the two main bronchi.',
  'specimen':'Dictionary definition, not a specimen or registered section.',
  'limitations':'A carina-labelled source surface does not establish bronchial lumen patency, airflow, mucociliary clearance, wall layers or a clinical assessment.',
  'retrieval':'Exact definition verified through normalized web-open. A direct HTTP200 application shell is non-source if it lacks the definition; receipts distinguish status from content.',
  'license':'No publisher artwork or prose passages deployed; independent factual paraphrase only.'}
]
records = [{**row, **base} for row in records]
write('trachea-sources.json', records)
write('claims.json', [
 {'id':'lining-context', 'sources':['tr-hg-human'], 'claim':'Selected lining and support tissues are distinct teaching contexts; source surfaces alone do not segment them.'},
 {'id':'gland-layer', 'sources':['tr-leeds','tr-hg-human'], 'claim':'Use the explicit Leeds submucosal placement for mixed seromucous glands, rather than treating the Histology Guide teaching navigation as a complete layer map.'},
 {'id':'basal-comparison', 'sources':['tr-columbia'], 'claim':'The human paragraph supports the lumen-reaching versus basal-restricted comparison; the separate bat image is excluded from human specimen claims.'},
 {'id':'carina-terminology', 'sources':['tr-nci-carina'], 'claim':'Carina terminology concerns a ridge at the bronchial division; it does not validate source completeness or function.'}
])
write('web-method-retrieval.json', {
 'accessed':'2026-10-29', 'method':'Primary public-page web-open plus one ordinary direct HTTP attempt per exact URL. No browser automation, challenge bypass or image acquisition.',
 'observations':[
  {'id':'tr-hg-human','url':records[0]['url'],'sourceRef':'turn345view0','webOpen':'Successful primary content; human H&E specimen metadata and selected tracheal tissues checked.'},
  {'id':'tr-leeds','url':records[1]['url'],'sourceRef':'turn346view0','webOpen':'Successful full primary content; tracheal mucosa and explicit submucosal gland placement checked.'},
  {'id':'tr-columbia','url':records[2]['url'],'sourceRef':'turn345view2','webOpen':'Successful primary teaching content; human paragraph and separately labelled bat image distinguished.'},
  {'id':'tr-nci-carina','url':records[3]['url'],'sourceRef':'turn345view3','webOpen':'Successful exact definition. Dictionary terminology only, not a specimen.'}
 ], 'artworkDeployed':False, 'scientificApproval':False
})
(O/'REPORT.md').write_text('''# Trachea primary-reference packet

Four draft references support a bounded tissue comparison and carina terminology. Source identities and independent tissue references remain separate; none registers histology to the HRA geometry or establishes complete wall layers, airflow, clearance or clinical findings.

Direct HTTP receipts distinguish status from source content. A successful normalized web retrieval does not turn a blocked direct response or application shell into exact primary HTML. No repeated access attempts, challenge bypass or publisher artwork acquisition occurred.

The layer-navigation and species qualifications are retained in the source cards. All cards have null reviewers and no expert approval. Independent scientific and learner acceptance remain open.
''')
files = []
for path in sorted(O.rglob('*')):
 if not path.is_file() or path.name == 'manifest.json' or '__pycache__' in path.parts: continue
 raw = path.read_bytes()
 assert len(raw) <= 8*1024*1024
 files.append({'file':str(path.relative_to(O)), 'bytes':len(raw), 'sha256':hashlib.sha256(raw).hexdigest()})
write('manifest.json', {'release':'0.54.0','createdOn':'2026-10-29','status':'draft','files':files,'manifestSelfHashExcluded':True,'copiedArtworkDeployed':False,'expertApproval':False})
print(json.dumps({'members':len(files),'bytes':sum(row['bytes'] for row in files),'manifestSHA256':hashlib.sha256((O/'manifest.json').read_bytes()).hexdigest()}))
