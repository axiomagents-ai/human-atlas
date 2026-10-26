from pathlib import Path
import json, hashlib, csv, re

ROOT = Path(__file__).resolve().parent
REPO = Path('/workspace/sites/human-atlas')
ARCH = ROOT / 'archive'
RAW = ARCH / 'raw'

def dump(path, data):
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n')

def sha(data):
    return hashlib.sha256(data).hexdigest()

def term(name):
    return json.loads((RAW / name).read_text())['_embedded']['terms'][0]

terms = {key: term(name) for key, name in [
    ('UBERON:0007255', 'UBERON-0007255.json'),
    ('FMA:16037', 'FMA-16037.json'),
    ('UBERON:0001092', 'UBERON-0001092.json'),
]}
assert all(t['is_obsolete'] is False for t in terms.values())

extra_paths = [
    'dist/sources/hra-vagina/current/metadata.json',
    'dist/sources/hra-vagina/united-female-v1.10-crosswalk.csv',
    'dist/sources/hra-vagina/source-metadata.json',
    'dist/sources/hra-vagina/download-receipts.json',
]
receipt_path = ARCH / 'local-input-receipts.json'
local_receipts = json.loads(receipt_path.read_text())
for rel in extra_paths:
    source = REPO / rel
    data = source.read_bytes()
    target = ARCH / 'retained' / rel.replace('/', '__')
    target.write_bytes(data)
    local_receipts = [r for r in local_receipts if r['path'] != str(source)]
    local_receipts.append({'path': str(source), 'snapshot': 'retained/' + target.name, 'bytes': len(data), 'sha256': sha(data)})
dump(receipt_path, local_receipts)

source_path = REPO / 'docs/source-archive/hra-vagina/archive/source-glb-json.bin'
source_bytes = source_path.read_bytes()
source = json.loads(source_bytes)
source_names = [n['name'] for n in source['nodes'] if re.fullmatch(r'VH_F_lumbar_vertebra_[1-6]', n.get('name', ''))]
assert len(source_names) == 6
crosswalk_path = REPO / extra_paths[1]
with crosswalk_path.open(newline='') as f:
    rows = list(csv.reader(f))
selected_names = [source['nodes'][i]['name'] for i in [1037, 1091, 1097, 1098]]
crosswalk_checks = [{'sourceName': name, 'exactRows': [row for row in rows if row and row[0] == name]} for name in selected_names]
assert crosswalk_checks[0]['exactRows'] == [] and crosswalk_checks[1]['exactRows'] == []
assert crosswalk_checks[3]['exactRows'][0][1] == 'UBERON:0007255'

ontology_check = {
    'date': '2026-10-26',
    'sourceInput': {'path': str(source_path), 'bytes': len(source_bytes), 'sha256': sha(source_bytes)},
    'lumbarBoneObjectCountByExactSourceName': 6,
    'lumbarBoneSourceNames': sorted(source_names),
    'missingIdentityBone': {'nodeIndex': 1037, 'meshIndex': 850, 'sourceName': source['nodes'][1037]['name'], 'sourceExtras': source['nodes'][1037]['extras'], 'qualification': 'Source-name-only candidate. No replacement identifier or anatomical diagnosis supplied.'},
    'missingIdentityNucleus': {'nodeIndex': 1091, 'meshIndex': 897, 'sourceName': source['nodes'][1091]['name'], 'sourceExtras': source['nodes'][1091]['extras'], 'qualification': 'Source label and name retained; ontology identity unavailable.'},
    'underspecificDiscIdentity': {'nodeIndex': 1098, 'meshIndex': 903, 'sourceName': source['nodes'][1098]['name'], 'sourceExtras': source['nodes'][1098]['extras'], 'qualification': 'Ordinal source name/label is more specific than generic ontology term. This does not resolve or independently contradict the supplied sixth-level numbering.'},
    'exactCrosswalkNameChecks': crosswalk_checks,
    'terms': [{'requestedSourceIdentifier': k, 'resolvedIRI': t['iri'], 'label': t['label'], 'is_obsolete': t['is_obsolete'], 'sourceDescription': t['description'], 'sourceSynonyms': t['synonyms'], 'sourceAnnotation': t.get('annotation'), 'rawFile': name} for (k, t), name in zip(terms.items(), ['raw/UBERON-0007255.json','raw/FMA-16037.json','raw/UBERON-0001092.json'])],
    'canonicalFMAQualification': 'Source FMA:16037 and supplied purl.obolibrary representation_of are preserved. The OLS FMA record was resolved using its canonical FMA IRI http://purl.org/sig/ont/fma/fma16037; this is a lookup normalization, not a source-field replacement.',
    'medicalApproval': False,
    'anatomicalDiagnosis': None,
    'geometryInspected': False,
}
dump(ARCH / 'identity-check.json', ontology_check)

cards = {
    'schemaVersion': 1,
    'scope': 'Bounded female skeletal inventory: unresolved lumbar6 identity and terminology context',
    'verifiedOn': '2026-10-26',
    'medicalApproval': False,
    'sources': [
        {
            'id': 'female-source-lumbar-identity',
            'title': 'HRA united-female v1.10 — supplied lumbar source records',
            'publisher': 'HuBMAP / Human Reference Atlas',
            'url': 'https://lod.humanatlas.io/ref-organ/united-female/v1.10',
            'kind': 'primary source metadata; retained GLB JSON and official crosswalk',
            'verification': 'Retained source JSON SHA256 452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08; current crosswalk checked by exact source name. Existing HTTP receipts retained; no new full-GLB download performed for this bounded audit.',
            'originalSummary': 'The assembly contains six bone objects named lumbar vertebra 1–6. Node 1037/mesh 850 has no supplied label or ontology identity; node 1091/mesh 897 has a sixth-disc nucleus label but no ontology identity. The crosswalk supplies neither missing identity. Node 1098/mesh 903 retains a sixth-disc name and label with a generic lumbar-disc identifier. These observations count source objects and leave numbering unresolved.',
            'supports': ['Source-name-only qualification for lumbar6', 'Preserving missing values and supplied identifiers', 'Source-specific count of six bone objects'],
            'doesNotEstablish': ['A usual female lumbar count, donor-level diagnosis, segmentation correctness, or project expert approval'],
            'evidenceFiles': ['archive/current-source-selected-nodes.json', 'archive/identity-check.json', 'archive/local-input-receipts.json']
        },
        {
            'id': 'lumbar-disc-and-c1-ontology-scope',
            'title': 'UBERON:0007255, FMA:16037 and UBERON:0001092 — current OLS records',
            'publisher': 'Uberon and Foundational Model of Anatomy via EMBL-EBI OLS',
            'url': 'https://www.ebi.ac.uk/ols4/ontologies/uberon/classes?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FUBERON_0007255',
            'additionalUrls': ['https://www.ebi.ac.uk/ols4/ontologies/fma/classes?iri=http%3A%2F%2Fpurl.org%2Fsig%2Font%2Ffma%2Ffma16037', 'https://www.ebi.ac.uk/ols4/ontologies/uberon/classes?iri=http%3A%2F%2Fpurl.obolibrary.org%2Fobo%2FUBERON_0001092'],
            'kind': 'primary ontology records and relation graphs',
            'verification': 'HTTP 200 term and graph JSON retained for all three records; is_obsolete is false for each.',
            'originalSummary': 'UBERON:0007255 names a generic lumbar intervertebral disc, cross-references FMA:13894 and is related by part of to the lumbar region. It specifies no sixth level. Adjacent source node 1097 uses FMA:16037, whose record identifies the fifth lumbar disc and lists L5-S1 as a synonym. Thus node 1098 has an ordinal-specificity mismatch, not proof of a wrong anatomical region. UBERON:0001092 has the label vertebral bone 1 and includes atlas, C1 and first cervical vertebra synonyms with FMA:12519; the source C1 label difference alone is not an identity conflict.',
            'handling': 'Preserve every supplied identifier and label. Do not use the generic disc identifier to assign an identity to lumbar6, renumber adjacent nodes, or diagnose a variation. Human teaching synonyms do not certify mesh anatomy.',
            'evidenceFiles': ['archive/raw/UBERON-0007255.json', 'archive/raw/UBERON-0007255-graph.json', 'archive/raw/FMA-16037.json', 'archive/raw/FMA-16037-graph.json', 'archive/raw/UBERON-0001092.json', 'archive/raw/UBERON-0001092-graph.json']
        },
        {
            'id': 'usual-human-lumbar-reference',
            'title': 'The Vertebral Column — Anatomy and Physiology 2e, section 7.3',
            'publisher': 'OpenStax, Rice University',
            'url': 'https://openstax.org/books/anatomy-and-physiology-2e/pages/7-3-the-vertebral-column',
            'kind': 'primary teaching textbook',
            'verification': 'HTTP 200 raw HTML retained; relevant vertebral regions and C1/atlas passage verified.',
            'originalSummary': 'The standard human teaching sequence describes lumbar levels L1–L5. It identifies the first cervical vertebra as the atlas. This supplies a usual reference pattern and human terminology, while the HRA six-object observation remains a separate source-specific question.',
            'doesNotEstablish': ['Which HRA source labels are correct, a donor variation, or expert acceptance of any derivative'],
            'reuse': 'Original factual paraphrase and link only. No illustration or source passage included in runtime content. Current page reports CC BY-NC-SA; no blanket older CC BY assumption.',
            'evidenceFiles': ['archive/raw/openstax-vertebral-column.html']
        },
        {
            'id': 'human-count-variation-primary-study',
            'title': 'Pelvic Incidence in Spines With 4 and 6 Lumbar Vertebrae',
            'authors': 'Abola MV; Teplensky JR; Cooperman DR; Bauer JM; Liu RW',
            'publisher': 'Global Spine Journal / SAGE',
            'published': '2019-03-03',
            'doi': '10.1177/2192568219833029',
            'url': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6745636/',
            'kind': 'primary cadaveric anatomical research study',
            'verification': 'Article readable through web retrieval. Raw PMC request returned HTTP 203 challenge, not article HTML; challenge retained honestly. Official Europe PMC fullTextXML returned HTTP 200 and contains the article title and text.',
            'originalSummary': 'The investigators screened an osteological collection and compared spines with four, five and six lumbar vertebrae. Their direct observations support the existence of variation in lumbar counts. They concern a separate collection and do not identify the HRA donor, validate the model numbering, or justify a diagnosis from object names.',
            'doesNotEstablish': ['HRA-specific lumbarization, sacralization, a numbering correction, or a sex-wide six-lumbar claim'],
            'reuse': 'Original factual summary and reference only; no article figures or passages included in runtime content. Article reports CC BY-NC-ND 4.0.',
            'evidenceFiles': ['archive/raw/abola-2019-europepmc.xml', 'archive/raw/abola-2019-pmc.html', 'archive/web-abola-verification.json', 'archive/download-receipts.json']
        }
    ]
}
dump(ROOT / 'deploy/sourcecards.json', cards)
assert (ROOT / 'deploy/sourcecards.json').stat().st_size <= 8192

audit = '''# Female lumbar identity reference audit

Audited 2026-10-26. Scope: source metadata and bounded terminology verification only. No geometry changed or clinically interpreted; no expert approval is claimed.

The retained HRA united-female v1.10 JSON has six bone objects whose exact names are `VH_F_lumbar_vertebra_1` through `_6`. Node 1037/mesh 850 has the source name `VH_F_lumbar_vertebra_6`, while `label`, `ontologyid` and `representation_of` are each the literal `-`. It remains a source-name-only candidate. Node 1091/mesh 897 retains its full sixth-lumbar-disc nucleus name and meaningful label, but both identity fields are `-`. Do not shorten its source name, overwrite these fields, or infer a missing identifier.

Node 1098/mesh 903 has a sixth-lumbar-disc name and label but UBERON:0007255. The current OLS term is nonobsolete and generic to lumbar intervertebral discs; its graph includes part of lumbar region and its FMA cross-reference is 13894. It does not encode a sixth level. This is an ordinal-specificity mismatch and leaves the source numbering unresolved; the generic term alone does not demonstrate a wrong region. Adjacent node 1097/mesh 902 supplies FMA:16037; the current FMA record labels the fifth lumbar disc and annotates L5-S1. Its canonical OLS IRI differs from the source's supplied obolibrary representation URI; the source URI is preserved without replacement.

The retained current crosswalk contains the sixth-disc row with the same generic identifier. Exact-name searches find no row for the lumbar6 bone or sixth-disc nucleus. These are bounded observations of the retained v1.10 crosswalk, not a claim that no external corrected mapping can exist.

The optional C1 terminology check found no label-only conflict: current nonobsolete UBERON:0001092 is labelled vertebral bone 1 and includes atlas/C1/first-cervical synonyms plus FMA:12519. This supports human naming context, not mesh validation. No broad ontology sweep was performed: three terms and their current graphs were fetched.

OpenStax provides the usual human L1–L5 teaching sequence. Abola and colleagues' primary anatomical study demonstrates that other lumbar counts occur in a separate osteological collection. Neither reference establishes the HRA donor's anatomy. Do not derive lumbarization, sacralization, segmentation error, a renumbering, or a claim that women ordinarily have six lumbar vertebrae. Spinal cord segment names are a separate inventory and do not resolve bone numbering.

Retained older overview evidence is source-specific: `scripts/prepare-assets.py` constructs six female lumbar mesh names, assigns a five-vertebra teaching summary and explicitly leaves numbering pending review; `dist/data/structures.json` retains that mapping/note and draft review state. `dist/data/provenance.json` pins the older release-v1.3 GLB URL at ccf-releases commit b036a91aaf7234f462b1249d4a5f4fb0e982f412 (ZIP SHA256 2e74c82af5120f588c562c8bf003fb7e357ce75aa848fa16f5a0084fe930f9e2), while `dist/sources/3d-vh-f-united.md` is dated 2022-12-15. `docs/phase-0.md` and `docs/female-sternum-next-candidates.json` retain the unresolved note. No older original GLB JSON was found by repository/workspace filename search; therefore no old per-node extras equality or original-geometry comparison is asserted. The current v1.10 records still do not fill lumbar6 identity.

Four compact primary-source cards are in `deploy/sourcecards.json`; only that compact file is intended for possible deployment. Raw ontology/graph responses, HTML/XML, local source snapshots and receipts stay in `archive/`. HTTP 200 was observed for three OLS term records, three graphs, OpenStax HTML and Europe PMC XML. The direct PMC HTTP 203 response is a challenge page and is not represented as successful full-article HTTP retrieval. The web-retrieved article text is separately retained. Raw source node/extras fields and OLS fields remain unchanged in archived evidence.

The manifest inventories every delivered file except itself and its detached SHA256 seal. Verify the seal, then each member's size and SHA256. Source-input hash verification and exact-value assertions are recorded in `archive/identity-check.json`. No source or application repository files were edited by this audit.
'''
(ROOT / 'reference-audit.md').write_text(audit)

for name, receipt in json.loads((ARCH / 'download-receipts.json').read_text()).items():
    if 'savedAs' in receipt:
        data = (ARCH / receipt['savedAs']).read_bytes()
        assert len(data) == receipt['bytes'] and sha(data) == receipt['sha256']
assert source['nodes'][1037]['extras']['label'] == '-'
assert source['nodes'][1037]['extras']['ontologyid'] == '-'
assert source['nodes'][1037]['extras']['representation_of'] == '-'
assert source['nodes'][1091]['extras']['ontologyid'] == '-'
assert source['nodes'][1091]['extras']['representation_of'] == '-'
assert source['nodes'][1098]['extras']['ontologyid'] == 'UBERON:0007255'

members = []
for p in sorted(ROOT.rglob('*')):
    if p.is_file() and p.name not in ['sealed-manifest.json', 'sealed-manifest.sha256']:
        data = p.read_bytes()
        members.append({'file': str(p.relative_to(ROOT)), 'bytes': len(data), 'sha256': sha(data), 'role': 'deploy-sourcecards' if p.parent.name == 'deploy' else 'archive-or-audit'})
manifest = {'schemaVersion': 1, 'scope': cards['scope'], 'date': '2026-10-26', 'medicalApproval': False, 'repoEdited': False, 'deploymentCardBytes': (ROOT / 'deploy/sourcecards.json').stat().st_size, 'memberCount': len(members), 'members': members}
dump(ROOT / 'sealed-manifest.json', manifest)
(ROOT / 'sealed-manifest.sha256').write_text(sha((ROOT / 'sealed-manifest.json').read_bytes()) + '  sealed-manifest.json\n')
print(json.dumps({'cardBytes': manifest['deploymentCardBytes'], 'manifestMembers': len(members), 'manifestSHA256': sha((ROOT / 'sealed-manifest.json').read_bytes())}))
