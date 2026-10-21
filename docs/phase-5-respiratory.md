# Phase 5 bounded respiratory study — 0.15.0

A private source-linked draft. Cardiovascular/respiratory completion and every
independent acceptance gate remain open. G25 adds respiratory source/teaching
review; no reviewer, medical approval or accepted phase is invented.

## Source and selected geometry

Pinned repository: `hubmapconsortium/ccf-releases` commit
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, `v1.3/models/VH_F_Lung.glb` and
`VH_M_Lung.glb`, with matching `v1.3/markdown/ref-organs/lung-female.md` and
`lung-male.md`. Original metadata: organ v1.2, 6 May 2022, CC BY 4.0. All originals
remain under `dist/sources/hra-lungs/`; exact creator/reviewer/citation fields,
DOIs and original hashes are retained. Source contributors are not app reviewers.

| Reference | Original mesh objects | Retained | Selected positions / normals | Selected triangles | Runtime bytes |
|---|---:|---:|---:|---:|---:|
| Female | 65 | 63 | 189,274 each | 373,765 | 9,086,824 |
| Male | 67 | 65 | 148,028 each | 285,678 | 7,041,288 |

Each reference retains 20 source-named segment surfaces under five lobe groups,
five regional hilar patches and ten cartilage objects. The female has 28 airway
surfaces; the male has 30. Five lobes are hierarchy scopes, without extra lobe
meshes. This source-specific segment count is not a universal anatomy rule or a
validated airway-to-segment relationship.

Two whole hilar aggregate meshes (nodes 3 and 19) per reference are withheld to
avoid overlapping display with regional patches. Independent comparison verifies
that male aggregates equal the regional union in every oriented triangle corner's
position and normal, allowing cyclic corner order only. Female aggregate counts
match regional sums but their payloads are not byte-exact. No tolerance-based
female deduplication, geometry repair or exact equality is claimed. Every withheld
object stays in the original GLBs and source catalogue.

Runtime SHA-256:

- Female: `b291f039540b44625e110d2352980c3cf2c5f5c460f79b8691c0f36e31577567`
- Male: `efd3d823ad3689fcff9380e81e4e8dd6df44a2d81cc05878a6a5fec95ba11761`

All 337,302 selected positions/normals and 659,443 ordered triangles are preserved.
The importer respects byteStride, including the large female bronchial-cartilage
mesh's UInt32 indices. Runtime indices are UInt32; source UVs/colours/materials
are omitted/replaced with teaching colours. Original attributes remain in source
GLBs. There is no decimation, normal recomputation, smoothing, mirroring, weld,
registration, source movement or rescaling. Only the active scene is recentered
for display. All 17 earlier runtime GLBs retain their hashes; there are now 19.

## Unresolved source identities

- Male node 16 is named/parented as a left posterior basal segment surface, but
  label/concept FMA:7508 identifies a bronchus; FMA:7380 is the segment term.
- Male node 84 says right apical in its name, but FMA:7416/superior in its label.
  A separate node 83 has the superior identity. FMA:7398 is the apical term.
- Male node 85 says right anterior basal in its name, but FMA:7399/posterior in
  its label. A separate node 82 has that identity. FMA:7418 is anterior basal.
- Male nodes 37 (source trachea) and 63 (source lingular bronchus) have placeholder
  identity fields; node 37 also has a placeholder source_spatial_entity. Its file
  coordinates/hierarchy remain, without an external registration claim.
- Male node 86 is only generically labelled bronchus; no exact branch is assigned.
- Female embedded anatomical reference is v1.1 while metadata is v1.2; male is
  unversioned. Exact original fields are shown rather than silently reconciled.

All six male caveats have qualified names and cannot transfer selection between
references. FMA checks confirm terminology differences, not correct mesh placement.
No repaired identity is supplied. Other reference transfers require exactly one
unambiguous concept/group/lobe match and imply no pointwise correspondence.

## Organ controls and microscopic concepts

`lungs.html` loads only the active reference and disposes the scene on leaving
anatomy. Source group toggles, lobe/side scopes, airway/cartilage/all presets,
search, hide/restore, focus/isolation, visible/full framing, canonical state URLs
and local bookmarks preserve source identity. Selecting an internal object hides
segment surfaces; selecting airways also hides cartilage. Lobe scopes contain
only source-assigned segment/hilum children, without inventing airway assignment.
Explicit empty visibility fields survive restored URLs.

The original 11-target alveolar section separates airspace, type I epithelium,
type II cell, surfactant film, extracellular basement-membrane region, capillary
endothelium/blood and an airspace macrophage. Ventilation, gas diffusion and
perfusion are independent arrows. Type II cells and macrophages are not extra
continuous barrier layers. Widths, cell shapes/counts and arrows are illustrative;
no dimensions, pressures, transit times, gas-transfer rates or V/Q ratio.

Sources: NHLBI respiratory/gas-exchange pages, NLM MeSH blood–air barrier,
lamellar-body and alveolar-macrophage records, plus Travaglini et al. Nature 2020,
DOI `10.1038/s41586-020-2922-4`, for primary human AT1/AT2/immune context. All text
and drawing are original concise explanations. No source art/video/prose is
copied. No microscopy figure was selected: the accessible cell-atlas manuscript
had no explicit CC BY figure-reuse basis. The schematic is never presented as
registered tissue or an experimental image.

The new guided respiratory tour adds five steps and four draft questions. Current
learning totals are six tours, 29 steps and 20 self-checks, with version-invalidated
local progress. Review exports cover 943 contexts across 18 modules, including
128 respiratory source objects and 11 concepts. No packet is submitted or assigned.

## Verification

- Independent source comparison: every selected position/normal/ordered triangle,
  all 132 source catalogue entries, hierarchy, four withheld aggregates, original
  metadata hashes, male exact/female unequal aggregate tests and 17 earlier GLBs.
- Actual Three.js CPU: 66,712 routes, 64 restored-visibility states, 128 reference
  switches/selections, 88 internal reveals, 16,384 mesh-visibility cases, 256
  visible/hidden triangle picks and 640 framing cases.
- Six offline source projections and the original alveolar SVG raster inspected.
- Chrome local preview: 11 schematic pointer targets, keyboard selection,
  detailed explanations, search, qualified/unambiguous reference switching,
  lobe scope counts, local bookmark/reload restoration and clipboard URL. Small
  arrow/film targets and inherited SVG text strokes were corrected from actual
  browser inspection. Related heart map's 14 targets/style were smoke-checked.
- The cloud browser cannot start WebGL. This is text/SVG/fallback inspection,
  not successful 3D rendering, Mac/iPad/Safari performance, screen-reader/learner
  acceptance or medical review. See `data/lungs-browser-check.json` for scope.
- Learning/review checks: 992 known study links, 1,160 routes, 80 answer-option
  evaluations and 943 local correction contexts. Deterministic key/schema checks
  do not validate scientific/educational approval.

Reproduce source/data checks from retained files:

```
python scripts/prepare-lungs.py dist/sources/hra-lungs
python scripts/check-lungs-source.py
node scripts/check-lungs.mjs
python scripts/prepare-learning.py
node scripts/prepare-review.mjs
node scripts/check-learning-review.mjs
python scripts/render-lungs.py
node scripts/render-lungs.mjs
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
```

The next bounded runnable Phase 5 milestone is a digestive-organ source audit,
starting with liver and any actually supplied subregions/vessels. It must not
invent connections, lobule/cell registration, bile flow or complete-system scope.
