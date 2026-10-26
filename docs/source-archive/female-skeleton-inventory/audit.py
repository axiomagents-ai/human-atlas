#!/usr/bin/env python3
"""Reproduce a bounded, read-only HRA female skeletal candidate inventory.

Writes metadata only. Does not decode, create, register, or replace geometry.
The original GLB can be streamed from retained gzip chunks for byte verification;
the semantic inventory uses its exact retained JSON chunk.
"""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import shutil
import struct

EXPECTED_JSON_SHA = '452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08'
EXPECTED_GLB_SHA = '95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422'
DATE = '2026-10-26'
MISSING = (None, '', '-')
FIELDS = ['label', 'ontologyid', 'representation_of', 'anatomical_structure_of',
          'source_spatial_entity', 'glb_file_of_single_organs', 'node_type']

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1024 * 1024), b''):
            h.update(b)
    return h.hexdigest()

def write(path, value, compact=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False,
                              separators=(',', ':') if compact else None,
                              indent=None if compact else 2) + '\n')

class ChunkReader(io.RawIOBase):
    def __init__(self, paths):
        self.paths = iter(paths)
        self.current = None
    def readable(self):
        return True
    def readinto(self, buf):
        while True:
            if self.current is None:
                try:
                    self.current = next(self.paths).open('rb')
                except StopIteration:
                    return 0
            n = self.current.readinto(buf)
            if n:
                return n
            self.current.close()
            self.current = None

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', type=Path, default=Path('/workspace/sites/human-atlas'))
    ap.add_argument('--out', type=Path, default=Path(__file__).resolve().parent)
    ap.add_argument('--retained-inputs', type=Path,
                    help='Replay the archived retained-inputs tree for mutable register/script/manifest metadata; source JSON and GLBs still come from --repo.')
    ap.add_argument('--skip-original-stream', action='store_true')
    args = ap.parse_args()
    root, out = args.repo.resolve(), args.out.resolve()
    evidence_root = args.retained_inputs.resolve() if args.retained_inputs else root
    assert out != root and root not in out.parents, 'Write outside audited repository.'
    archive = out / 'archive'
    archive.mkdir(parents=True, exist_ok=True)
    source_rel = 'docs/source-archive/hra-vagina/archive/source-glb-json.bin'
    source_path = root / source_rel
    source_bytes = source_path.read_bytes()
    assert hashlib.sha256(source_bytes).hexdigest() == EXPECTED_JSON_SHA
    j = json.loads(source_bytes)
    nodes, meshes = j['nodes'], j['meshes']
    assert len(nodes) == 1160 and len(meshes) == 956
    structures = json.loads((evidence_root / 'dist/data/structures.json').read_text())
    assert len(structures) == 50
    assert sum(s['available']['female'] for s in structures) == 11
    parents = defaultdict(list)
    for ni, n in enumerate(nodes):
        for child in n.get('children', []):
            parents[child].append(ni)
    assert all(len(p) <= 1 for p in parents.values())
    def ancestors(ni):
        a = []
        while parents[ni]:
            ni = parents[ni][0]
            assert ni not in a
            a.append(ni)
        return a
    def descendants(ni):
        result = {ni}
        for c in nodes[ni].get('children', []):
            result.update(descendants(c))
        return sorted(result)
    core = descendants(1003)
    lower = descendants(1099)
    scoped = set(core + lower)
    assert len(core) == 96 and len(lower) == 61
    def role(ni):
        name = nodes[ni].get('name', '').lower()
        n = nodes[ni]
        if 'mesh' not in n:
            return 'hierarchy_group_no_mesh'
        if ni == 6:
            return 'skin_surface_with_source_transform'
        if ni == 1004:
            return 'sternum_named_object_completeness_unresolved'
        if ni == 1005:
            return 'manubrium_named_part_ontology_conflict'
        if ni == 1007:
            return 'sacrum_named_object'
        if ni == 1008:
            return 'coccyx_named_object_outside_50_rows'
        if 'ilium_compact_bone' in name:
            return 'iliac_compact_bone_tissue_not_hip_bone'
        if 'ilium_spongy_bone' in name:
            return 'iliac_trabecular_tissue_surface_not_hip_bone'
        if 'nucleus_pulposus' in name:
            return 'intervertebral_disk_component_not_bone'
        if 'intervertebral_disk' in name:
            return 'intervertebral_disk_not_bone'
        if re.fullmatch(r'vh_f_(cervical|thoracic|lumbar)_vertebra_\d+', name):
            return 'vertebra_source_name_only' if ni == 1037 else 'vertebra_named_object'
        if ni in [1111, 1141, 1127, 1158, 1128, 1159]:
            return 'regional_knee_long_bone_object_whole_bone_unestablished'
        if ni in [1129, 1157]:
            return 'patella_named_object'
        if 'ligament' in name:
            return 'knee_ligament_not_bone'
        if 'meniscus' in name:
            return 'knee_articular_disk_not_bone'
        if 'cartilage' in name:
            return 'knee_cartilage_surface_not_bone'
        if ni in scoped:
            return 'knee_surface_or_landmark_not_separate_whole_bone'
        return 'outside_skeletal_scope'
    def primitive_info(mi):
        ps = []
        for pi, p in enumerate(meshes[mi]['primitives']):
            a = p.get('attributes', {}).get('POSITION')
            pos = j['accessors'][a] if a is not None else None
            idx = p.get('indices')
            indices = j['accessors'][idx] if idx is not None else None
            count = indices['count'] if indices else (pos['count'] if pos else 0)
            mode = p.get('mode', 4)
            ps.append({'primitive': pi, 'rawPrimitive': p,
                       'positionAccessor': a, 'positionAccessorMetadata': pos,
                       'indexAccessor': idx, 'indexAccessorMetadata': indices,
                       'vertices': pos['count'] if pos else 0,
                       'triangles': count // 3 if mode == 4 else None,
                       'triangleCountMethod': 'index accessor count / 3; default glTF TRIANGLES' if mode == 4 else 'not triangle list'})
        return ps
    def identity(ni):
        e = nodes[ni].get('extras', {})
        return {'missingLabel': e.get('label') in MISSING,
                'missingOntologyID': e.get('ontologyid') in MISSING,
                'identitylessLabelAndOntology': e.get('label') in MISSING and e.get('ontologyid') in MISSING}
    def record(ni, full=False):
        n = nodes[ni]
        e = n.get('extras', {})
        ps = primitive_info(n['mesh']) if 'mesh' in n else []
        r = {'node': ni, 'mesh': n.get('mesh'), 'parent': parents[ni][0] if parents[ni] else None,
             'children': n.get('children', []), 'sourceName': n.get('name'),
             'sourceLabel': e.get('label'), 'sourceOntologyID': e.get('ontologyid'),
             'sourceNodeType': e.get('node_type'), 'role': role(ni),
             'vertices': sum(p['vertices'] for p in ps),
             'triangles': sum(p['triangles'] or 0 for p in ps), **identity(ni)}
        if full:
            r.update({'sourceExtras': e, 'rawSourceNode': n,
                      'rawSourceMesh': meshes[n['mesh']] if 'mesh' in n else None,
                      'sourceFieldPresence': {f: f in e for f in FIELDS},
                      'ancestorChain': ancestors(ni), 'primitives': ps,
                      'sourceSideAsSupplied': {'nameSuffix': re.search(r'_(L|R)$', n.get('name', '')).group(0) if re.search(r'_(L|R)$', n.get('name', '')) else None,
                                               'labelSideWords': re.findall(r'\b(?:Left|Right|left|right)\b', str(e.get('label', '')))},
                      'localTransformAsSupplied': {k: n[k] for k in ['matrix', 'translation', 'rotation', 'scale'] if k in n}})
        return r
    full_catalogue = [record(i, True) for i in range(len(nodes))]
    write(archive / 'full-assembly-catalogue.json', {
        'sourceJSONSHA256': EXPECTED_JSON_SHA, 'sourceGLBSHA256': EXPECTED_GLB_SHA,
        'sourceAsset': j['asset'], 'sourceScene': j.get('scene'), 'sourceScenes': j['scenes'],
        'nodeCount': len(nodes), 'meshCount': len(meshes),
        'method': 'Every source node, raw node/extras/mesh fields, exact accessor metadata, hierarchy; no geometry arrays decoded.',
        'nodes': full_catalogue})
    scoped_records = [full_catalogue[i] for i in sorted(scoped)]
    def scope_summary(ids):
        ms = [i for i in ids if 'mesh' in nodes[i]]
        return {'nodes': len(ids), 'meshNodes': len(ms),
                'uniqueMeshes': len({nodes[i]['mesh'] for i in ms}),
                'groups': len(ids) - len(ms),
                'vertices': sum(full_catalogue[i]['vertices'] for i in ms),
                'triangles': sum(full_catalogue[i]['triangles'] for i in ms),
                'roles': dict(sorted(Counter(role(i) for i in ms).items())),
                'missingLabelMeshNodes': [i for i in ms if identity(i)['missingLabel']],
                'missingOntologyIDMeshNodes': [i for i in ms if identity(i)['missingOntologyID']],
                'identitylessMeshNodes': [i for i in ms if identity(i)['identitylessLabelAndOntology']]}
    subtree = {'1003': scope_summary(core), '1099': scope_summary(lower)}
    write(archive / 'skeletal-subtrees.json', {
        'roots': [1003, 1099], 'summary': subtree, 'nodes': scoped_records,
        'aggregatePolicy': 'Groups have no mesh and are never added to object counts. Mesh-bearing parents and named sub-surfaces are inventoried separately, never assumed disjoint or counted as separate whole bones.'})

    # Global lexical review is deliberately broad; every hit and rejection remains auditable.
    terms = ['frontal', 'occipital', 'sphenoid', 'ethmoid', 'mandible', 'mandibular',
             'hyoid', 'parietal', 'temporal', 'maxilla', 'maxillary', 'zygomatic',
             'nasal', 'skull', 'cranium', 'cranial', 'calvaria', 'jaw', 'sternum', 'manubrium', 'xiphoid',
             'rib', 'ribs', 'costal', 'clavicle', 'clavicular', 'scapula', 'scapular',
             'humerus', 'humeral', 'radius', 'radial', 'ulna', 'ulnar', 'carpal',
             'metacarpal', 'metacarpals', 'carpals', 'phalange', 'phalanges', 'phalanx', 'hand',
             'scaphoid', 'lunate', 'triquetral', 'pisiform', 'trapezium', 'trapezoid', 'capitate', 'hamate',
             'ilium', 'iliac', 'ischium',
             'pubis', 'pubic', 'hip', 'coxal', 'sacrum', 'coccyx', 'vertebra',
             'vertebral', 'vertebrae', 'cervical', 'thoracic', 'lumbar', 'atlas', 'axis', 'femur', 'femoral', 'patella', 'tibia',
             'fibula', 'tarsal', 'metatarsal', 'foot', 'calcaneus', 'talus',
             'navicular', 'cuboid', 'cuneiform', 'sesamoid', 'lacrimal', 'vomer', 'palatine',
             'malleus', 'incus', 'stapes', 'ossicle', 'bone', 'bones']
    regex = re.compile(r'(?<![a-z])(?:' + '|'.join(terms) + r')(?![a-z])', re.I)
    fields = ['name', 'label', 'ontologyid', 'representation_of', 'anatomical_structure_of', 'glb_file_of_single_organs']
    def normalized_id(value):
        return re.sub(r'[^a-z0-9]', '', str(value).lower())
    old_ids = {normalized_id(s['sourceConcept']): s['id'] for s in structures}
    semantic_hits = []
    for i, n in enumerate(nodes):
        e = n.get('extras', {})
        matches = {f: regex.findall(str(n.get(f, '') if f == 'name' else e.get(f, ''))) for f in fields}
        matches = {f: v for f, v in matches.items() if v}
        matched_old_id = old_ids.get(normalized_id(e.get('ontologyid')))
        if not matches and not matched_old_id:
            continue
        if i in scoped:
            decision = 'inventoried_skeletal_or_lower_limb_subtree'
        else:
            text = ' '.join([n.get('name', ''), str(e.get('label', ''))]).lower()
            if 'allen_' in text:
                decision = 'rejected_brain_region_lexical_overlap'
            elif 'gland' in text or 'tonsil' in text:
                decision = 'rejected_gland_or_tonsil_lexical_overlap'
            elif 'spinal_cord' in text or 'spinal cord' in text:
                decision = 'rejected_spinal_cord_segment_not_vertebra'
            elif 'cervical_os' in text or 'cervical os' in text:
                decision = 'rejected_uterine_cervical_os_not_vertebra'
            elif 'gingiva' in text or 'ginviva' in text or 'teeth' in text:
                decision = 'rejected_teeth_or_gingiva_not_target_jaw_bone'
            elif any(x in text for x in ['arter', 'vein', 'vascul', 'nerve', 'muscle', 'ligament']):
                decision = 'rejected_non_bone_named_structure'
            else:
                decision = 'outside_scope_reviewed_not_named_target_bone'
        semantic_hits.append({'node': i, 'mesh': n.get('mesh'), 'sourceName': n.get('name'),
                              'sourceLabel': e.get('label'), 'sourceOntologyID': e.get('ontologyid'),
                              'fieldMatches': matches, 'olderConceptIDMatch': matched_old_id, 'decision': decision})
    outside_hits = [h for h in semantic_hits if h['node'] not in scoped]
    write(archive / 'semantic-search.json', {
        'allNodesExamined': len(nodes), 'allMeshesExamined': len(meshes),
        'fields': fields, 'boundaryRegex': regex.pattern, 'terms': terms,
        'identifierCheck': 'Normalized source ontologyid additionally compared with all50 sourceConcept IDs in the older register; punctuation only removed, no new ontology equivalence inferred.',
        'hits': semantic_hits, 'outsideSubtreesHitCount': len(outside_hits),
        'outsideSubtreesAcceptedWholeBoneCandidates': [],
        'conclusion': 'No additional semantically named skull/rib/shoulder/upper-limb/hand/foot bone object was identified in this full assembly metadata scan. This is a bounded named-object result, not a universal absence or geometric completeness claim.'})

    byname = {n.get('name'): i for i, n in enumerate(nodes)}
    mapids = {'skin': [6], 'atlas': [1030], 'axis': [1031],
              'cervical': list(range(1032, 1037)), 'thoracic': list(range(1018, 1030)),
              'lumbar': list(range(1042, 1036, -1)), 'sacrum': [1007],
              'sternum': [1004, 1005], 'left-patella': [1157], 'right-patella': [1129],
              'left-femur': [1141], 'right-femur': [1111],
              'left-tibia': [1158], 'right-tibia': [1127],
              'left-fibula': [1159], 'right-fibula': [1128]}
    related = {'left-hip': [1012, 1014], 'right-hip': [1011, 1015]}
    rows = []
    oldrows = []
    for s in structures:
        sid = s['id']
        old = s['available']['female']
        candidates = [record(i) for i in mapids.get(sid, [])]
        status = 'existing_scene' if old else 'qualified_candidate' if candidates else 'no_named_candidate'
        notes = []
        if status == 'no_named_candidate':
            notes.append('No named target-bone candidate identified in the full assembly metadata scan; unlabelled geometry was not anatomically classified.')
        if old:
            notes.append('Pinned older overview availability retained; current name/identifier correspondence does not establish source-to-source geometry equality.')
        if sid.endswith('-hip'):
            notes.append('Current named iliac compact/trabecular tissue meshes are related evidence only; no complete hip-bone candidate or named current ischium/pubis bone object is established.')
        if sid == 'sternum':
            notes.append('Node1004 is source-labelled sternum; whole-bone completeness unresolved. Node1005 is source-labelled manubrium but UBERON:2001553 has retained teleost-ontology conflict. Existing standalone sternum audit is linked; neither changes the overview.')
        if sid == 'lumbar':
            notes.append('Six source-named lumbar objects; node1037 has label and ontologyid "-". Keep named L6 as identity-unresolved, with no renumbering or inference of a normal six-vertebra human pattern.')
        if sid in ['left-femur', 'right-femur', 'left-tibia', 'right-tibia', 'left-fibula', 'right-fibula']:
            notes.append('Knee-regional source object; source whole-bone label is retained verbatim, but it is not accepted as complete long-bone coverage or an overview import candidate.')
        if sid == 'skin':
            notes.append('Current source node6 contains translation/rotation/scale. Metadata correspondence is not an accepted replacement; no transform is applied by this audit.')
        current_kind = 'none' if not candidates else 'knee_regional_object' if sid in ['left-femur', 'right-femur', 'left-tibia', 'right-tibia', 'left-fibula', 'right-fibula'] else 'sternal_objects_with_unresolved_scope' if sid == 'sternum' else 'named_source_object_or_group'
        row = {'id': sid, 'name': s['name'], 'region': s['region'], 'status': status,
               'olderOverviewAvailable': old, 'currentNamedCandidate': bool(candidates),
               'currentCandidateKind': current_kind, 'candidates': candidates,
               'relatedExcludedNodes': related.get(sid, []),
               'wholeBoneImportAccepted': False, 'notes': notes}
        rows.append(row)
        old_names = s.get('femaleSourceMeshes', ['VH_F_skin'] if sid == 'skin' else [])
        retained = [{'name': name, 'currentNode': byname.get(name),
                     'currentNamePresent': name in byname} for name in old_names]
        oldrows.append({'id': sid, 'olderOverviewAvailable': old,
                        'olderMappedSourceNames': old_names,
                        'currentExactNameComparison': retained,
                        'olderFemaleNote': s.get('femaleNote'),
                        'geometryEqualityEstablished': False})
    status_counts = dict(Counter(r['status'] for r in rows))
    assert status_counts == {'existing_scene': 11, 'no_named_candidate': 32, 'qualified_candidate': 7}
    summary = {'rows': 50, 'olderOverviewAvailable': 11,
               'statusCounts': status_counts,
               'currentNamedCandidateRows': sum(r['currentNamedCandidate'] for r in rows),
               'currentCandidateObjects': sum(len(r['candidates']) for r in rows),
               'newQualifiedRows': [r['id'] for r in rows if r['status'] == 'qualified_candidate'],
               'newWholeBoneImportsAccepted': 0,
               'wholeBodyFemaleCoverageUnchanged': '11/50', 'runtimeGLBsUnchanged': 51}
    deploy = {'schemaVersion': '1.0', 'version': '0.39.0', 'date': DATE,
              'title': 'Female skeleton: bounded current-assembly candidate inventory',
              'source': {'assembly': 'HRA united-female v1.10',
                         'kind': 'current_full_assembly_metadata',
                         'originalGLBSHA256': EXPECTED_GLB_SHA,
                         'sourceJSONSHA256': EXPECTED_JSON_SHA,
                         'sourceNodes': 1160, 'sourceMeshes': 956,
                         'url': 'https://cdn.humanatlas.io/digital-objects/ref-organ/united-female/v1.10/assets/3d-vh-f-united.glb'},
              'scope': 'Full-assembly metadata and skeletal/lower-limb hierarchy review against all50 pinned rows; no new geometry, registration, completeness acceptance, or coverage change.',
              'olderComparison': 'Older overview availability and names come from the retained register/script/manifests and older runtime JSON. No older full-original assembly GLB/source arrays are retained in these audited inputs; source-to-source geometry equality is not established.',
              'statusDefinitions': {
                  'existing_scene': 'Already available in the pinned older overview; independent of current candidates.',
                  'qualified_candidate': 'Unavailable in the older overview; current semantically named related object requires qualification. This includes regional fragments and is not import acceptance.',
                  'no_named_candidate': 'No named candidate identified in the bounded full-assembly metadata search; this does not prove universal anatomical absence.'},
              'sourceFieldPolicy': 'Source labels and CURIEs are verbatim, including "-"; null means absent in source. Side is only stated in source names/labels; none is inferred from geometry. Full exact raw extras and field-presence flags are archived.',
              'summary': summary, 'subtrees': subtree,
              'relatedTissues': [record(i) for i in [1011, 1012, 1014, 1015]],
              'sternumPriorAudit': 'sources/hra-sternum/audit.json',
              'rows': rows}
    def deploy_candidate(r):
        return {'node': r['node'], 'mesh': r['mesh'], 'name': r['sourceName'],
                'label': r['sourceLabel'], 'concept': r['sourceOntologyID'], 'role': r['role']}
    deploy['rows'] = [
        {'id': r['id'], 'name': r['name'], 'region': r['region'],
         'oldAvailable': r['olderOverviewAvailable'],
         'oldSourceNames': oldrows[i]['olderMappedSourceNames'], 'status': r['status'],
         'currentCandidates': [deploy_candidate(c) for c in r['candidates']],
         'relatedExcluded': [deploy_candidate(record(ni)) for ni in r['relatedExcludedNodes']],
         'reason': ' '.join(r['notes']),
         'searchTerms': ' '.join([r['id'], r['name'], r['region'], r['status']] +
                                [str(c.get(k) or '') for c in r['candidates'] for k in ['sourceName', 'sourceLabel', 'sourceOntologyID', 'role']])}
        for i, r in enumerate(rows)]
    deploy.pop('relatedTissues')
    write(out / 'inventory.json', deploy, True)
    write(archive / 'expanded-50-row-mapping.json', rows)
    assert (out / 'inventory.json').stat().st_size <= 50_000
    write(archive / 'older-source-audit.json', {
        'comparisonScope': 'Retained structures.json, assets/provenance/optimization metadata, prepare-assets.py mappings, and parsed older runtime GLB JSON. No older full-original assembly GLB or source arrays exist among these retained repository inputs; the archived full-original GLB is the current v1.10 source. No source-to-source geometry equality is asserted.',
        'olderSourceContainerRelease': 'v1.3',
        'olderPinnedCommit': json.loads((evidence_root / 'dist/data/provenance.json').read_text())['upstreamCommit'],
        'olderArchiveDownload': next(d for d in json.loads((evidence_root / 'dist/data/provenance.json').read_text())['downloads'] if d['url'].endswith('/3d-vh-f-united.glb.zip')),
        'availability': '11/50', 'rows': oldrows,
        'importantDifference': 'Older hip entries used named ilium+ischium+pubis compact-bone components per side. The current full assembly has only named ilium compact/trabecular tissue components in this subtree; those do not reconstruct a complete hip bone.'})

    # Preserve review inputs without copying original geometry or large assembly data.
    input_rels = [source_rel, 'dist/data/structures.json', 'dist/data/assets.json',
                  'dist/data/provenance.json', 'dist/data/optimization.json',
                  'scripts/prepare-assets.py', 'dist/sources/hra-vagina/archive-manifest.json',
                  'dist/sources/hra-vagina/source-metadata.json',
                  'dist/sources/hra-sternum/audit.json', 'dist/sources/hra-sternum/records.json',
                  'dist/sources/hra-sternum/prior-source.json',
                  'dist/sources/hra-sternum/ontology-receipts.json',
                  'docs/source-archive/hra-sternum/archive/ontology/UBERON-2001553.json',
                  'docs/source-archive/hra-sternum/archive/ontology/UBERON-2001553-part_of.json']
    inputs = []
    for rel in input_rels:
        p = (root if rel == source_rel else evidence_root) / rel
        if p.exists():
            inputs.append({'file': rel, 'bytes': p.stat().st_size, 'sha256': sha(p)})
            if rel != source_rel:
                dest = archive / 'retained-inputs' / rel
                dest.parent.mkdir(parents=True, exist_ok=True)
                if p.resolve() != dest.resolve():
                    shutil.copyfile(p, dest)
    runtime_assets = []
    for p in sorted((root / 'dist/assets').glob('*.glb')):
        runtime_assets.append({'file': str(p.relative_to(root / 'dist')),
                               'bytes': p.stat().st_size, 'sha256': sha(p)})
    assert len(runtime_assets) == 51
    declared_assets = json.loads((evidence_root / 'dist/data/assets.json').read_text())
    declared = {a['file']: a for a in declared_assets}
    assert all(a['sha256'] == declared[a['file']]['sha256'] for a in runtime_assets)
    write(archive / 'runtime-glb-baseline.json', runtime_assets)
    old_runtime = {}
    for filename in ['female-skin.glb', 'female-skeleton.glb']:
        p = root / 'dist/assets' / filename
        with p.open('rb') as f:
            header = f.read(20)
            magic, version, glb_len, chunk_len, chunk_type = struct.unpack('<4s4I', header)
            assert magic == b'glTF' and version == 2 and chunk_type == 0x4e4f534a
            oldj = json.loads(f.read(chunk_len))
        old_runtime[filename] = {'sha256': sha(p), 'bytes': p.stat().st_size,
                                 'headerLength': glb_len, 'json': oldj}
    write(archive / 'older-runtime-json.json', old_runtime)

    manifest = json.loads((evidence_root / 'dist/sources/hra-vagina/archive-manifest.json').read_text())
    assert manifest['originalSHA256'] == EXPECTED_GLB_SHA
    original_verification = {'mode': 'retained_manifest_only' if args.skip_original_stream else 'streamed_all_retained_gzip_chunks',
                             'originalSHA256': EXPECTED_GLB_SHA,
                             'originalBytes': manifest['originalBytes'],
                             'sourceJSONMatchesOriginalChunk': None}
    if not args.skip_original_stream:
        aroot = root / 'docs/source-archive/hra-vagina'
        paths = [aroot / part['file'] for part in manifest['parts']]
        for p, info in zip(paths, manifest['parts']):
            assert p.stat().st_size == info['bytes'] and sha(p) == info['sha256']
        compressed = hashlib.sha256()
        for p in paths:
            with p.open('rb') as f:
                for b in iter(lambda: f.read(1024 * 1024), b''):
                    compressed.update(b)
        assert compressed.hexdigest() == manifest['compressedSHA256']
        h = hashlib.sha256()
        total = 0
        with gzip.GzipFile(fileobj=io.BufferedReader(ChunkReader(paths)), mode='rb') as f:
            header = f.read(20)
            magic, version, length, chunklen, chunktype = struct.unpack('<4s4I', header)
            assert magic == b'glTF' and version == 2 and chunktype == 0x4e4f534a
            exact_json = f.read(chunklen)
            assert exact_json == source_bytes
            h.update(header)
            h.update(exact_json)
            total += len(header) + len(exact_json)
            for b in iter(lambda: f.read(1024 * 1024), b''):
                h.update(b)
                total += len(b)
        assert total == manifest['originalBytes'] == length
        assert h.hexdigest() == EXPECTED_GLB_SHA
        original_verification.update({'sourceJSONMatchesOriginalChunk': True,
                                      'compressedSHA256': compressed.hexdigest(),
                                      'verifiedOriginalSHA256': h.hexdigest(),
                                      'verifiedOriginalBytes': total})
    receipt = {'date': DATE, 'kind': 'bounded_metadata_source_audit',
               'sourceInput': {'file': source_rel, 'bytes': len(source_bytes), 'sha256': EXPECTED_JSON_SHA},
               'originalVerification': original_verification,
               'inputFiles': inputs, 'summary': summary,
               'subtreeSummary': subtree,
               'fullAssemblyMeshNodes': sum('mesh' in n for n in nodes),
               'fullAssemblyUniqueMeshesReferenced': len({n['mesh'] for n in nodes if 'mesh' in n}),
               'fullAssemblyIdentitylessMeshNodes': [i for i, n in enumerate(nodes) if 'mesh' in n and identity(i)['identitylessLabelAndOntology']],
               'all50RowsExplicit': True, 'noGeometryWritten': True,
               'runtimeGLBHashesMatchDeclaredManifest': True,
               'repositoryFilesWritten': [],
               'limitations': ['Metadata scan does not identify unlabeled anatomy or establish whole-bone completeness.',
                               'Source primitive counts are accessor metadata counts, not decoded topology/overlap checks.',
                               'Current-vs-older correspondence is name/mapping evidence only; no source-to-source equality, registration, or replacement is established.',
                               'The retained standalone sternum audit supplies the ontology conflict; this audit does not change the source CURIE or reperform ontology retrieval.']}
    write(archive / 'receipt.json', receipt)
    summary_text = f'''# Female skeletal candidate inventory\n\nAudit date: {DATE}. Current source: HRA united-female v1.10. Original GLB SHA256 `{EXPECTED_GLB_SHA}`. Exact retained JSON-chunk SHA256 `{EXPECTED_JSON_SHA}`.\n\nAll 1,160 source nodes and 956 meshes were scanned by source name/label/identifier fields. Full raw source fields, hierarchy and accessor-derived primitive counts are in `archive/full-assembly-catalogue.json`. All 133 mesh-bearing nodes under skeletal root1003 and lower-limb root1099 are separately inventoried in `archive/skeletal-subtrees.json`. Groups have no meshes and do not add whole bones.\n\nThe 50-row mapping has **11 existing scenes, 7 qualified candidate rows, 32 rows with no named candidate**. Qualified rows are sternum and bilateral femur/tibia/fibula: the latter are knee-regional evidence, never accepted as complete long bones. Current candidates do not alter the pinned **11/50 female overview** or its geometry. All 51 runtime GLBs matched their declared baseline SHA256s.\n\nCurrent iliac compact/trabecular tissues are excluded related evidence for hip rows. They are not complete hip bones; named current ischium/pubis objects were not established. The older retained mappings used ilium+ischium+pubis components. This metadata comparison does not establish old/new geometry equality.\n\nCurrent source has 25 source-named vertebrae: seven cervical, twelve thoracic, six lumbar. Node1037 (named lumbar6) has source label and ontologyid `-`; its identity and numbering remain unresolved. The 24 intervertebral disks and 24 nucleus-pulposus components are not vertebrae. The coccyx is a named object outside these 50 rows.\n\nSternum node1004 retains unresolved whole-bone completeness. Manubrium node1005 retains `UBERON:2001553` and the existing teleost-ontology conflict from `dist/sources/hra-sternum`. Separate aggregate/part objects and knee surfaces are never summed as independent whole bones.\n\nThe full metadata search identified no additional semantically named skull, rib, shoulder, upper-limb, hand or foot bone object elsewhere in this assembly. This bounded result makes no universal absence claim and does not classify identityless geometry. Source side is only repeated as supplied in names/labels, with no geometric inference.\n\nReproduce: `python audit.py --repo /absolute/path/to/human-atlas --out /absolute/path/outside/repository`. The default verifies every gzip part and streams the full original GLB hash plus exact JSON-chunk correspondence; it writes metadata only. `--skip-original-stream` is explicit and recorded in the receipt.\n'''
    summary_text += '\nFor replay after the project release/provenance changes, add `--retained-inputs /absolute/path/to/archive/retained-inputs`. This pins the older register/script/manifest inputs while reading the unchanged current source JSON and runtime GLBs from `--repo`. No older full-original assembly GLB or source arrays are retained in the audited inputs; the old/new comparison is metadata only.\n'
    (out / 'README.md').write_text(summary_text)
    delivery = []
    for p in sorted(out.rglob('*')):
        if p.is_file() and p.name != 'delivery-manifest.json' and '__pycache__' not in p.parts:
            delivery.append({'file': str(p.relative_to(out)), 'bytes': p.stat().st_size, 'sha256': sha(p)})
    write(out / 'delivery-manifest.json', {'date': DATE, 'files': delivery})
    print(json.dumps({'summary': summary, 'deployBytes': (out / 'inventory.json').stat().st_size,
                      'subtrees': subtree, 'fullAssemblyIdentitylessMeshNodes': len(receipt['fullAssemblyIdentitylessMeshNodes']),
                      'originalVerified': original_verification}, indent=2))

if __name__ == '__main__':
    main()
