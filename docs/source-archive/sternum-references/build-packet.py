#!/usr/bin/env python3
"""Seal retained primary-source evidence; never edits the project repository."""
import datetime
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
STAMP = '2026-10-26'

def read(name):
    return json.loads((ROOT / name).read_text())

def write(name, value):
    (ROOT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def term(name):
    return read('raw/' + name)['_embedded']['terms'][0]

def ols(ident):
    return 'https://www.ebi.ac.uk/ols4/ontologies/uberon/classes?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FUBERON_' + ident

cards = [
    {
        'id': 'sternum-human-parts',
        'title': 'The Thoracic Cage — Anatomy and Physiology 2e, section 7.4',
        'publisher': 'OpenStax, Rice University',
        'url': 'https://openstax.org/books/anatomy-and-physiology-2e/pages/7-4-the-thoracic-cage',
        'kind': 'primary teaching textbook',
        'verifiedOn': STAMP,
        'verification': 'HTTP 200 raw HTML retained; relevant section also readable through web retrieval.',
        'evidenceFiles': ['raw/openstax-thoracic-cage.html'],
        'originalSummary': 'The human sternum has three named portions: superior manubrium, central body, and inferior xiphoid process.',
        'supports': ['Human part names and relative positions'],
        'doesNotEstablish': ['Any mesh completeness, specimen identity, female specificity, or project review approval'],
        'reuse': 'Original factual paraphrase and link only. No illustrations or source passages copied into teaching content. Current page footer reports CC BY-NC-SA; do not assume an older blanket CC BY license.'
    },
    {
        'id': 'sternum-source-ontology',
        'title': 'UBERON:0000975 — sternum',
        'publisher': 'Uberon via EMBL-EBI Ontology Lookup Service',
        'url': ols('0000975'),
        'apiUrl': 'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?obo_id=UBERON%3A0000975',
        'kind': 'primary ontology record',
        'verifiedOn': STAMP,
        'verification': 'HTTP 200 JSON retained; nonobsolete term, FMA:7485 cross-reference.',
        'evidenceFiles': ['raw/UBERON-0000975.json'],
        'originalSummary': 'The supplied sternum identifier resolves to a broad, cross-species anatomical concept with a human FMA cross-reference. It describes a concept rather than certifying a particular mesh.',
        'supports': ['Source identifier resolves to sternum', 'FMA:7485 contextual alignment'],
        'doesNotEstablish': ['Whether source node 1004 contains every human sternal portion']
    },
    {
        'id': 'manubrium-source-conflict',
        'title': 'UBERON:2001553 — manubrium (supplied source identifier)',
        'publisher': 'Uberon via EMBL-EBI Ontology Lookup Service',
        'url': ols('2001553'),
        'apiUrl': 'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?obo_id=UBERON%3A2001553',
        'kind': 'primary ontology record and graph',
        'verifiedOn': STAMP,
        'verification': 'HTTP 200 term and graph JSON retained; nonobsolete, empty definition list, teleost_anatomy provenance, ZFA:0001601 cross-reference.',
        'evidenceFiles': ['raw/UBERON-2001553.json', 'raw/UBERON-2001553-graph.json'],
        'originalSummary': 'This record has a teleost provenance note. Its graph places it under Weberian ossicle and endochondral bone, and part of intercalarium. That context conflicts with interpreting this supplied identifier as human sternal manubrium.',
        'supports': ['Explicit source ontology conflict requiring qualification'],
        'doesNotEstablish': ['The actual anatomy of node 1005', 'A corrected source identifier'],
        'handling': 'Preserve UBERON:2001553 as supplied; set identity uncertainty and an ontology-conflict note. Never silently remap it to UBERON:0002205.'
    },
    {
        'id': 'sternum-contextual-part-terms',
        'title': 'Contextual sternal part terms and FMA identifiers',
        'publisher': 'Uberon and Foundational Model of Anatomy via EMBL-EBI OLS',
        'url': ols('0002205'),
        'additionalUrls': [ols('0006820'), 'https://www.ebi.ac.uk/ols4/ontologies/fma/classes?iri=http%3A%2F%2Fpurl.org%2Fsig%2Font%2Ffma%2Ffma7488'],
        'kind': 'primary ontology records and graph',
        'verifiedOn': STAMP,
        'verification': 'HTTP 200 raw JSON retained for both Uberon terms and FMA 7485–7488; all checked terms nonobsolete.',
        'evidenceFiles': ['raw/UBERON-0002205.json', 'raw/UBERON-0002205-graph.json', 'raw/UBERON-0006820.json', 'raw/FMA-7485-iri.json', 'raw/FMA-7486-iri.json', 'raw/FMA-7487-iri.json', 'raw/FMA-7488-iri.json'],
        'originalSummary': 'UBERON:0002205 names manubrium of sternum and cross-references FMA:7486. UBERON:0006820 names body of sternum and cross-references FMA:7487. FMA:7488 names xiphoid process. These clarify terminology without changing any mesh identity.',
        'supports': ['Distinction between whole sternum and named portions', 'Context for existing male FMA part records'],
        'doesNotEstablish': ['A replacement identifier for either female source mesh']
    },
    {
        'id': 'uberon-label-scope',
        'title': 'Unification of multi-species vertebrate anatomy ontologies for comparative biology in Uberon',
        'authors': 'Haendel MA et al.',
        'publisher': 'Journal of Biomedical Semantics / Springer Nature',
        'published': '2014-05-19',
        'doi': '10.1186/2041-1480-5-21',
        'url': 'https://link.springer.com/article/10.1186/2041-1480-5-21',
        'kind': 'primary ontology authors research article',
        'verifiedOn': STAMP,
        'verification': 'Publisher full article retrieved successfully through web retrieval and raw HTTP 200 HTML, including Challenges / Class labels. The raw publisher response redirected to a cookie-not-supported URL but contains the article. The separate PMC raw attempt was a challenge page.',
        'evidenceFiles': ['web-verification.json', 'publisher-receipt.json', 'raw/uberon-label-collisions-publisher.html'],
        'originalSummary': 'The ontology authors describe label collisions when ontologies are merged. Their manubrium example distinguishes an amphibian cranial structure from sternal manubrium. This explains why names alone cannot establish anatomical equivalence.',
        'supports': ['General need to inspect identifiers and relations as well as labels'],
        'doesNotEstablish': ['The specific UBERON:2001553 conflict, which is supported by the current OLS record and graph', 'Any geometry assessment']
    }
]
write('sourcecards.json', {'schemaVersion': 1, 'scope': 'Phase 1 sternum source scope / completeness audit', 'sources': cards})

paragraphs = [
    {
        'id': 'whole-and-portions', 'title': 'One sternum, named portions',
        'text': 'The sternum is described through three named portions: manubrium above, body centrally, and xiphoid process below. A separately selectable portion should be presented as a part of the sternum. Counting the whole and its component again would count the same anatomical scope twice.',
        'sourceIds': ['sternum-human-parts', 'sternum-contextual-part-terms'],
        'qualification': 'The counting rule is this audit’s application of the anatomical part–whole distinction.'
    },
    {
        'id': 'label-and-completeness', 'title': 'A label does not certify coverage',
        'text': 'A source-labelled sternum object may carry a whole-structure term while its reconstructed geometry covers only a portion. Retain the supplied label and identifier, then assess visible extent and component overlap separately. A term match alone does not establish complete human sternum coverage.',
        'sourceIds': ['sternum-source-ontology', 'sternum-human-parts'],
        'qualification': 'This is an audit rule; no claim about node 1004 completeness follows from these references.'
    },
    {
        'id': 'identifier-conflict', 'title': 'Preserve the source conflict',
        'text': 'The source label is manubrium, but its supplied UBERON:2001553 belongs to a Weberian-ossicle/intercalarium context. This conflicts with human sternal manubrium terminology; source identity remains unresolved for this app. The separate UBERON:0002205 manubrium of sternum term is contextual reference only, not a replacement mesh identity.',
        'sourceIds': ['manubrium-source-conflict', 'sternum-contextual-part-terms', 'uberon-label-scope'],
        'qualification': 'The conflict concerns the supplied ontology identity; it does not demonstrate what the mesh depicts.'
    },
    {
        'id': 'source-specific-coverage', 'title': 'Keep specimen coverage explicit',
        'text': 'Each source object records one source reconstruction and its metadata. Separate meshes or complementary extents do not by themselves prove independent bones, duplicate anatomy, or complete coverage. A geometry comparison can document source overlap; anatomical approval and whole-body counting require an explicit review decision.',
        'sourceIds': ['sternum-human-parts', 'sternum-source-ontology', 'manubrium-source-conflict'],
        'qualification': 'Project audit guidance. No clinical advice, sex-wide shape generalization, or anatomical mesh validation is supplied.'
    }
]
write('original-teaching.json', {'schemaVersion': 1, 'authorship': 'Original explanatory text prepared for Human Atlas source audit', 'paragraphs': paragraphs})

term_names = ['UBERON-0000975.json', 'UBERON-2001553.json', 'UBERON-0002205.json', 'UBERON-0006820.json', 'FMA-7485-iri.json', 'FMA-7486-iri.json', 'FMA-7487-iri.json', 'FMA-7488-iri.json']
term_index = []
for filename in term_names:
    t = term(filename)
    term_index.append({'rawFile': 'raw/' + filename, 'iri': t['iri'], 'id': t.get('obo_id'), 'label': t['label'], 'isObsolete': t['is_obsolete'], 'crossReferences': t.get('annotation', {}).get('database_cross_reference', [])})
write('verified-terms.json', term_index)

web = {
    'verifiedOn': STAMP,
    'article': {
        'url': cards[-1]['url'],
        'status': 'Publisher full text successfully retrieved through web retrieval and independently as retained HTTP 200 HTML',
        'toolReference': 'turn279view0',
        'section': 'Challenges / Class labels',
        'publicationDate': '2014-05-19',
        'verifiedClaim': 'The paper distinguishes AAO:0000680 cranial manubrium (renamed manubrium of hyale, UBERON:3000680) from manubrium of sternum, UBERON:0002205.',
        'limitation': 'The web retrieval tool reports crawl date today but no HTTP status or downloadable byte digest; the separate raw-fetch receipt supplies its own status, timestamp, redirect URL, and digest.'
    },
    'otherWebChecks': [
        {'url': cards[0]['url'], 'status': 'Readable full text through web retrieval as well as independently retained HTTP 200 raw HTML.'},
        {'url': 'https://humanatlas.io/3d-reference-library?organ=All+Organs&version=10', 'status': 'Search retrieval listed source terms; retained raw HTTP 200 HTML is only a JavaScript shell, not complete catalogue evidence.'},
        {'url': 'https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?obo_id=UBERON%3A2001553', 'status': 'Web retrieval did not open API; independent raw HTTP 200 JSON succeeded and is retained.'}
    ]
}
write('web-verification.json', web)

all_receipts = []
for name in ['ontology-receipts.json', 'relationship-receipts.json', 'sternal-part-receipts.json', 'extra-receipts.json']:
    for receipt in read(name):
        copied = dict(receipt)
        copied.pop('terms', None)
        copied['originalReceiptFile'] = name
        if 'file' in copied:
            content = (ROOT / copied['file']).read_bytes()
            assert len(content) == copied['bytes'], copied['file']
            assert hashlib.sha256(content).hexdigest() == copied['sha256'], copied['file']
            copied['retainedBytesVerified'] = True
        all_receipts.append(copied)
if (ROOT / 'publisher-receipt.json').exists():
    copied = read('publisher-receipt.json')
    if 'file' in copied:
        content = (ROOT / copied['file']).read_bytes()
        assert hashlib.sha256(content).hexdigest() == copied['sha256']
        copied['retainedBytesVerified'] = True
    all_receipts.append(copied)
write('evidence-receipts.json', {'schemaVersion': 1, 'date': STAMP, 'rawFetches': all_receipts, 'webRetrieval': web, 'limitations': ['Initial FMA obo_id requests returned 404; subsequent full-IRI requests returned 200. Both outcomes are preserved.', 'HTTP success does not guarantee usable content: PMC 203 is a challenge and HRA 200 is a JavaScript shell.', 'Current API record verification is not an assertion about the ontology release embedded in the original HRA asset.', 'No copied images, no anatomical mesh validation, no geometry completeness claim, no clinical advice.']})

audit = '''# Sternum reference audit — Phase 1

Verified 2026-10-26. This packet supports source terminology and scope decisions. It does not approve geometry or increase whole-body coverage.

## Finding

The supplied `UBERON:2001553` resolves to **manubrium** but carries teleost-anatomy provenance. The retained graph makes it a subclass of **Weberian ossicle** (`UBERON:2000461`) and **endochondral bone** (`UBERON:0002513`), and **part of intercalarium** (`UBERON:2000525`). This is an ontology-context conflict with human sternal manubrium. Preserve the supplied source identifier and show identity uncertainty. Do not silently remap the mesh.

The distinct `UBERON:0002205` record is **manubrium of sternum**, cross-referenced to `FMA:7486`. Its retained graph includes a `BFO:0000050` part-of edge to `UBERON:0000975` **sternum**. It is contextual terminology, not a correction to source node 1005.

## Verified terminology

| Scope | Verified identifier | Context |
|---|---|---|
| Whole sternum | UBERON:0000975 / FMA:7485 | Nonobsolete, cross-species Uberon concept with human FMA cross-reference |
| Sternal manubrium | UBERON:0002205 / FMA:7486 | Nonobsolete; explicit part-of sternum graph edge |
| Body of sternum | UBERON:0006820 / FMA:7487 | Nonobsolete; distinct middle portion |
| Xiphoid process | FMA:7488 | Nonobsolete FMA record |
| Source-supplied manubrium | UBERON:2001553 | Nonobsolete but incompatible teleost/Weberian/intercalarium context |

The existing male records use FMA:7486, FMA:7487 and FMA:7488 as named sternal portions. Those terms must not be counted as three extra independent bones in addition to the overview sternum. This counting policy follows the whole/part distinction; it is not a mesh result.

## Completeness and overlap rule

A source label and ontology term describe intended concept scope. They do not prove that a mesh includes every relevant anatomical portion. Inspect source metadata and geometry separately, document any overlap, and leave completeness unresolved when evidence is insufficient. Complementary spatial extents alone cannot establish full sternum coverage. No claim that source node 1004 is a complete sternum, only a body, or a duplicate is made by this packet. No replacement mapping for node 1005 is authorized by these references.

## Source handling

`sourcecards.json` contains five primary reference cards; `original-teaching.json` contains four short original paragraphs. `verified-terms.json` records the inspected identifiers and `evidence-receipts.json` records exact fetch URLs, outcomes, timestamps and retained-byte hashes. Raw files are evidence archives; none are proposed as copied artwork or deployable teaching pages.

OpenStax provides human anatomical context: the manubrium, body and xiphoid are named sternal portions. The source is paraphrased briefly; no images or source passages are reused. Its current page footer reports CC BY-NC-SA, so this packet does not assume a prior CC BY license.

Haendel et al. (2014), DOI 10.1186/2041-1480-5-21, explains general label collisions, including an amphibian cranial manubrium versus sternal manubrium. It does not itself establish the particular UBERON:2001553 conflict; the fresh OLS term and graph do. Publisher full text was verified through web retrieval. Separate raw fetch outcomes are retained honestly.

## Receipt limitations

Initial `obo_id=FMA:7485`–`7488` API requests returned 404. Full FMA IRI queries succeeded with HTTP 200. The PMC raw request returned a 203 challenge page, not article text. HRA raw HTML returned 200 but only a JavaScript shell; it is not full catalogue evidence. The OLS API could not be opened by web retrieval, while independent raw JSON requests succeeded. Graph edges, not the broad term collection returned by the `/part_of` endpoint, support exact relation claims.

The ontology fetches verify current returned records, not the release encoded by the original HRA asset. No reviewer status, specimen identity, sex-wide anatomical generalization, clinical conclusion, shape correctness or anatomical validation is inferred.
'''
(ROOT / 'reference-audit.md').write_text(audit)

manifest = {'schemaVersion': 1, 'packet': 'sternum-references', 'scope': 'bounded primary-source terminology audit; no repository edits', 'createdDate': STAMP, 'status': 'sealed', 'files': []}
for file in sorted(ROOT.rglob('*')):
    if file.is_file() and file.name != 'delivery-manifest.json':
        content = file.read_bytes()
        manifest['files'].append({'path': str(file.relative_to(ROOT)), 'bytes': len(content), 'sha256': hashlib.sha256(content).hexdigest(), 'role': 'raw evidence archive' if file.parent.name == 'raw' else 'packet document / receipt / reproducible script'})
write('delivery-manifest.json', manifest)
print(json.dumps({'status': 'sealed', 'sources': len(cards), 'originalParagraphs': len(paragraphs), 'retainedFetches': len(all_receipts), 'manifestFiles': len(manifest['files']), 'manifestSha256': hashlib.sha256((ROOT / 'delivery-manifest.json').read_bytes()).hexdigest()}))
