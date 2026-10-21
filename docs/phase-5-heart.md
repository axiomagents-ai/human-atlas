# Phase 5 bounded heart study — 0.14.0

This is a source-linked private draft, not complete cardiovascular coverage or
phase acceptance. G24 and all earlier gates remain open. No reviewer is engaged.

## Source and preservation

Both original HRA GLBs and metadata are retained in `dist/sources/hra-heart/`.
The pin is `hubmapconsortium/ccf-releases` commit
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, `v1.3/models/` and
`v1.3/markdown/ref-organs/`. Organ metadata says heart v1.2, 6 May 2022, CC BY 4.0.
Female DOI: `10.48539/HBM384.VWVH.465`; male: `10.48539/HBM373.VSTV.568`.

| Reference | Source objects | Positions / normals | Ordered triangles | Runtime bytes |
|---|---:|---:|---:|---:|
| Female | 14 | 43,560 each | 85,914 | 2,089,736 |
| Male | 14 | 82,066 each | 164,119 | 3,952,232 |

Each has four chamber surfaces, one interventricular septum, four valve objects
and five source papillary muscle/head selections. They are not five independent
whole muscles. FMA:7264 is a muscle-level term with head-level parts, including
FMA:7265. A source chamber surface is not an independently validated blood-pool
volume or layer-resolved wall.

`prepare-heart.py` respects interleaved accessor byteStride, preserving every
Float32 position/normal byte and ordered triangle value. Runtime indices use
UInt32; materials and vertex colours become teaching colours. Original metre
coordinates and axes remain unchanged, with no source/parent transforms. Only
the active whole scene is recentered for display. No registration, mesh repair,
normal recomputation, decimation, mirroring, rescaling, welding or moved anatomy.

Runtime SHA-256:

- Female: `ddd668085759645fc4484a87529d9b34a91f7621520a71f7eacf82483388b392`
- Male: `7ec4e6d59dd87eb59033429b502cac2c593cc6cb1d100b9f04ea57f935b1a290`

Original file/metadata hashes, every source node/mesh/extras field and every
position/normal/index hash are in `heart-evidence.json`, `heart.json` and
`source-primitives.json`. Baseline `baseline-0.13-assets.json` locks all 15 earlier
GLBs. Those earlier assets are unchanged; the atlas now has 17 runtime GLBs.

## Identity and coverage limits

- Both FMA:7264 labels identify a left-ventricular papillary term. FMA via OLS and
  the IFAA/FIPAT crosswalk agree on terminology; they do not validate these meshes'
  placement. Papillary names stay source-qualified and their chamber grouping is
  left unassigned. No right-sided reassignment is inferred from proximity.
- Male FMA:7265 has representation_of ending `fma72655`; male FMA:7261 ends
  `fma72611`. Exact originals remain visible. The URI is not treated as a verified
  alternate identity or silently repaired.
- Female embedded `#VHFHeartV1.1` differs from organ metadata v1.2. The male
  embedded anatomical reference is unversioned. Male metadata's creator field
  names Browne alone while its citation also names Schlehlein. Both records remain.
- There are no separately identified great/coronary vessel meshes, conduction
  tissue, pericardial sac, individual leaflets/chordae or microscopic geometry.
  Unlabelled features embedded in another surface are not given new identities.
- Neither reference supplies motion, measured wall thickness, pressure, flow,
  cardiac-cycle timing, functional sealing or a complete valve apparatus.
- Source contributor/reviewer credit is upstream provenance, not Human Atlas
  appointment or approval. Two references do not establish population sex effects.

## Interaction and concept route

`heart.html` loads only the active reference. Leaving anatomy disposes the 3D
scene/renderer. Four group toggles, chamber/valve-support/septum/all presets,
search, hide/restore, focus/isolation, frame-visible/full fitting, canonical URLs
and browser-local saved views preserve source identity. Selecting an internal
object hides all four chamber surfaces. Explicit empty visibility fields survive
URL restoration. A reference switch transfers only a unique unambiguous chamber,
valve or septum role; every papillary selection clears.

The original adult circulation map is a topology diagram, not an anatomical
projection. Fourteen selectable concepts form one ordered loop: body, caval
return, right atrium, tricuspid, right ventricle, pulmonary valve, pulmonary
arteries, lung exchange, pulmonary veins, left atrium, mitral, left ventricle,
aortic valve and aorta. Eight targets per reference link to actual chamber/valve
objects. Six dashed targets have no mesh counterpart and cannot select a
substitute. Arrows describe order, not simultaneous valve states or measured
motion. Coronary routes, fetal shunts and detailed microcirculation are omitted.

NHLBI and the American Heart Association support the original short explanations.
No source art, videos, tables or passages are copied. Electrical activity is a
separate linked topic, with no fabricated conduction mesh or activation sequence.

Guided learning now includes five tours/24 steps and 16 draft self-checks. The
heart route adds five steps/four questions. Progress version changes invalidate
old browser-local marks/answers under the existing policy. The local correction
register has 800 contexts across 17 modules, including all 28 heart source
objects and 14 route concepts. Nothing is submitted or assigned.

## Verification and reproduction

```
python scripts/prepare-heart.py dist/sources/hra-heart
python scripts/check-heart-source.py
node scripts/check-heart.mjs
python scripts/prepare-learning.py
node scripts/prepare-review.mjs
node scripts/check-learning-review.mjs
python scripts/render-heart.py
node scripts/render-heart.mjs
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
```

The independent source checker compares the two retained originals to the runtime
geometry: 125,626 positions/normals and 250,033 ordered triangles, plus original
metadata/extras and all 15 earlier GLBs. Actual Three.js CPU checks cover 2,040
canonical routes, eight restored-visibility cases, 28 reference switches, 28 source selections and 20
internal-reveal cases, 448 mesh-visibility cases, 56 visible/hidden triangle picks
and 92 framing cases. Six concepts have no selectable geometry counterpart.

Eight offline source projections and the original circulation SVG raster were
inspected. Learning checks pass 840 study links, 768 routes, 64 answer-option
evaluations and 800 correction packets. These validate data/geometry/schema,
not scientific content, grading validity, browser storage/download/clipboard,
WebGL rendering, accessibility, learners or Mac/iPad performance. Supported
browser QA remains unavailable; no alternative browser was used.

Cardiovascular completion and acceptance remain open. The next bounded runnable
Phase 5 audit is respiratory references and any actually supplied airway/region
objects, preserving this heart checkpoint and every earlier module.
