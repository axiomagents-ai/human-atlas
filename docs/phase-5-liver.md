# Phase 5 bounded liver study — 0.16.0

Private source-linked draft. This adds one liver study, not a completed digestive
system. All acceptedPhases remain empty; G26 and every previous gate stay open.
No independent reviewer, medical approval or device acceptance is invented.

## Pinned sources and exact geometry

HuBMAP CCF 3D Reference Object Library, repository hubmapconsortium/ccf-releases
at b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container. The two originals
are v1.3/models/VH_F_Liver.glb and VH_M_Liver.glb, with corresponding
v1.3/markdown/ref-organs/liver-female.md and liver-male.md. Metadata says organ
v1.1, dated 6 May 2022, CC BY 4.0. Browne and Schlehlein are credited as creators;
original citation, upstream-reviewer and other fields remain intact. Those
contributors are not Human Atlas reviewers. These are pinned export counts,
not claims about the latest HRA release.

| Reference | Objects | Positions / normals each | Ordered triangles | Runtime bytes |
|---|---:|---:|---:|---:|
| Female | 26 | 48,116 | 93,303 | 2,298,160 |
| Male | 26 | 31,264 | 60,369 | 1,498,260 |

Each has one capsule, eight source-named segment patches, two labelled caudate/
quadrate surfaces, nine region patches and six liver-associated ligaments. All
79,380 positions/normals and 153,672 ordered triangles are preserved. There is
no decimation, normal recomputation, repair, weld, mirroring, registration,
rescaling or source movement. Source UVs/materials are omitted/replaced with
teaching colours; runtime indices are UInt32. Source hierarchy and all original
attributes remain available in the retained originals. Display recentres only
the active scene. All 19 previous GLB hashes are unchanged (21 GLBs total).

Runtime SHA256:

- Female: 63336c70dbb0198c376069314b41fd68e488d4892c92e59b4cf70f61b1ba3be7
- Male: 893a527096ccb07a5ea63921dc6093d5e61da54ca2889f999750dcd88efcd99b

Original SHA256:

- Female: ad9b0be0ff253e7bfe31bfffc00017dafce226d4f3e7804a81cbb4c2e269d598
- Male: e94f18646d1b8f72cc45b92bdd67bbb4eb71d5bf954888bc8b8f8b52b3940b6a

## Identity, source topology and overlapping representations

Eight segment meshes per reference have placeholder label, ontologyid,
anatomical_structure_of and representation_of fields. Preserve their exact
node names with “source name only”; assign no Couinaud numeral, corrected
ontology identity or automatic counterpart. All 16 clear on reference switch.
Female15 is named superomedial but belongs to the left lateral group; female17
repeats a superomedial name with literal segment1 suffix under the medial group.
That suffix is not segment I. Female caudate25 belongs to a right-lobe group;
male caudate12 is directly under the segment container. The hierarchy differs;
it is not evidence of a biological sex difference or a corrected functional scope.

All ten segment/lobe objects per reference have source-index boundary edges.
They are open surface patches, not measured closed functional volumes. Female
capsule8 has 230 source-index boundary edges; male capsule2 has zero. Index
boundaries alone do not establish spatial holes after positional welding,
anatomical validity or histological thickness. Source payloads are not repaired.

Male porta10 (718 triangles) is an exact oriented position/normal triangle subset
of male bare-area1 (2,720 triangles), allowing cyclic triangle-corner order only.
Both payloads remain, with mutually exclusive display enforced by canonical state
normalisation. This does not make their anatomical meanings synonymous. No exact
female deduplication or absence of other spatial overlap is claimed.

Capsule/ligament, named-segment, region-patch and ligament-only presets select
alternate source surfaces. Caudate/quadrate objects remain available through their
own group and list. Selecting one class hides competing surface classes. The
region preset excludes the separate lobe surfaces after offline projection showed
competition. Manual mixed classes carry an explicit overlap note. All objects
retain source positions; focus, isolate, hide/restore and framing do not cut or
move them. Only a unique identified concept/group match transfers between sources.

All 18 supplied concepts resolve through primary OLS terminology. Source FMA OBO
URI aliases and the successful canonical legacy lookup IRIs are kept distinct in
ontology-check.json; a failed alias lookup is not a repaired source identity.
Term resolution does not independently approve mesh placement.

## Original blood, bile and cell teaching diagram

Thirteen selectable targets form a portal-to-central relationship strip and a
separate enlarged cell-interface inset. Portal venous and hepatic arterial
branches feed sinusoids; blood drains centrally. Bile originates at hepatocytes
and travels through canaliculi toward portal ductules. It does not emerge from
the central vein. Canaliculi lie between hepatocyte symbols, separate from
sinusoidal blood and the space of Disse. Endothelium, blood-facing Kupffer cells
and stellate cells in Disse are distinct. Gaps and cell symbols are exaggerated.

The drawing is original SVG, not copied histology, a measured lobule, a rigid
hexagon, a complete acinus, functional zonation, registered cellular geometry or
flow simulation. It supplies no rates, pressure, dimensions or cell proportions.
No hepatic/portal vessel, duct, gallbladder or other digestive-organ mesh exists
in these two source GLBs.

Institutional references: NIH NIDDK digestive-system page; University of Basel
human liver histology; Columbia liver laboratory; University of Leeds hepatocyte
function; AASLD normal-liver histology; NLM MeSH Kupffer and stellate cell records.
Optional MacParland et al. 2018 human liver study is link-only research context.
No third-party artwork, micrograph, video or passage is reproduced. Exact URLs,
license boundaries and original source audit are retained in hra-liver.

## Learning, inspection and checks

A five-step liver route and four draft questions bring totals to seven tours,
34 steps and 24 self-checks. Review exports offer 1,012 whitelisted contexts
across 19 modules, all local, unsubmitted and unassigned. Content-version change
clears old local learning progress.

- Independent struct-based original decoder compares all selected position,
  normal and ordered triangle values; hierarchy, placeholder fields, source
  index boundaries, exact male subset, originals and 19 earlier assets checked.
- Actual Three.js CPU: 7,024 routes, eight restored-visibility states, 52 reference
  switches and surface reveals, 1,664 mesh-visibility cases, 104 visible/hidden
  triangle picks and 180 framing cases.
- Eight offline source projections inspected; these are not WebGL proof.
- Chrome preview: all 13 SVG pointer targets, Enter selection, list End/ArrowUp,
  source-qualified and identified switching, male overlap guard both ways,
  search, detail text, bookmark/reload, clipboard and guided/correction links.
  A related misspelled lung-list length expression was fixed; actual End and
  ArrowUp now focus perfusion and diffusion. No report was submitted.
- Cloud Chrome cannot initialize WebGL. Focus/isolate remain disabled in fallback.
  Successful text/SVG inspection does not accept actual 3D, resource disposal,
  performance, Safari, Mac/iPad, touch, screen-reader, learner or medical content.
  See data/liver-browser-check.json and docs/qa/liver-concept-browser.jpg.
- Learning checks: 1,070 known links, 1,632 routes, 96 answer-option evaluations
  and 1,012 correction contexts. These are data/grading/schema checks.

Reproduce from retained inputs:

```
python scripts/prepare-liver.py dist/sources/hra-liver
python scripts/check-liver-source.py
node scripts/check-liver.mjs
python scripts/prepare-learning.py
node scripts/prepare-review.mjs
node scripts/check-learning-review.mjs
python scripts/render-liver.py
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
```

Next bounded Phase 5 work: pancreas/digestive source audit. Preserve supplied sex
coverage and exact subregions; keep exocrine/endocrine concepts distinct. No duct/
vessel joins, registered islets or measured secretion may be inferred. Broader
organ coverage and every independent acceptance gate remain open.
