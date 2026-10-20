# First detailed-bone module — research edition 0.3

This module adds a separate female lower-body reference: 63 source meshes,
200,046 retained source triangles, and 29 teaching landmarks. It is a partial
engineering deliverable for Phase 3 and a source option investigated while
closing Phase 1 gaps. Neither phase has passed medical or device acceptance.

## Source and processing

Manish Sreenivasa and Daniel Gonzalez-Alvarado, Bone Mesh Female Toolkit,
2017; accompanying author preprint v2, 13 July 2018:
https://arxiv.org/abs/1804.03655v2

Pinned author repository commit:
`e3e781ef166162438273cc1853d6f318482fea67`.
Source file: `data/model_Original.mat`, SHA-256
`11cdc999966d270bb0c13174dc94031d64af3860430b975be1523b1dedfdf2de`.
Source licence is preserved in `dist/sources/BMFToolkit-LICENSE.txt` (zlib).
The authors state that their generated data and code are publicly available.
Underlying CT images are from the NLM Visible Human Female (59-year-old donor).

The authors segmented the right side, repaired/resampled/smoothed geometry,
adjusted pose and impingements, and mirrored it to create bilateral symmetry.
They symmetrized the sacrum from its right half. Their documented corrections
include CT offset, excluded corrupted scans and removal of a first-metatarsal
bony growth. This is not an untouched bilateral donor segmentation, a population
average, or a universal female body. The pose was visually approximated.

Human Atlas reads only numeric MAT data. It does not execute MATLAB, scale the
bones, remove triangles, or align them onto HRA. The source's anterior/left/up
axes become viewer Z/X/Y axes; units remain metres and determinant is +1.
GLB conversion and display materials are the only other transformations.

The source `Sacrum` group includes a coccygeal-tip landmark. The UI uses
“Sacrum · source group” and explains this; 63 is a source-mesh count, not a
whole-body bone count. There are no ligaments, cartilage or muscles here.

## Landmark audit

The source supplies 49 landmark indices. We map 29 for inspection and withhold
20 pending interpretation/review. Pins are exact imported mesh vertices and
remain visible through geometry; they do not outline the extent of a feature.

- `RFbMM` and `LFbMM` say “Fibula Medial Malleolus” in the source. These are
  withheld. The medial malleolus belongs to the tibia; we do not silently rename
  a source point whose anatomical intention is unresolved.
- `RFmLC` and `LFmLC` lack corresponding MAT description entries. The lateral
  condyle name is explicitly supplied in the paper's Table 1; this corroboration
  is recorded at the landmark level.
- `RTLC` and `LTLC` are in MAT metadata but absent from paper Table 1. The
  discrepancy is recorded rather than concealed.
- Custom kinematic points and the coccygeal-tip point are not promoted to
  formal teaching labels. Full metadata stays in the evidence JSON.

Cross-check references: OpenStax Anatomy and Physiology 2e, sections 8.3 and 8.4,
accessed 20 October 2026. No textbook images or passages are reproduced.

## Candidate not imported

Andreassen et al. 2023, University of Denver lower-extremity geometries,
https://digitalcommons.du.edu/visiblehuman/1/ (CC BY 4.0), includes independently
segmented bilateral tissue geometry. It is promising for selected joints and
muscle layers. Official direct downloads and the author-linked SimTK pages
returned HTTP 403 in this environment. No access restriction was bypassed and
no Denver geometry is in this release. Do not conflate it with BMFToolkit or
assert registration between either source and HRA.

## Reproduce and inspect

Download pinned `model_Original.mat`, `LICENSE` and `README.md` from the author
repository into a scratch source directory, then run:

```sh
python scripts/prepare-lower-body.py /absolute/source-directory
node scripts/check.mjs
python scripts/render-lower-body.py
```

The importer verifies the source hash and preserves every source triangle.
The checker validates final GLB hashes, indices, counts, labels, source IDs,
actual landmark vertex coordinates and route/selection consistency.
The renderer produces a CPU asset audit, not a browser screenshot.

Remaining acceptance: independent anatomy/laterality/landmark review, browser
selection/pins/camera review, Safari/iPad interaction and performance, formal
terminology reconciliation and full joint-tissue modules. No expert has been
appointed or signed off.

## Later checkpoint: 0.4.0

The separately loaded male individual-bone inventory is now implemented; see
`phase-3-male-inventory.md`. It does not change this female regional dataset,
its 63 source meshes, constructed symmetry, 29 mapped landmarks or 20 withheld
points. The next runnable Phase 3 module is one source-derived joint with
identifiable cartilage/ligaments and explicit regional bone coverage. Expert
and real-device acceptance remain unfulfilled for both bone references.

## Later checkpoint: 0.4.1

A separate partial HRA left-knee scene is implemented; see `phase-3-knee.md`.
It includes femoral cartilage and grouped menisci, but only annotation patches
for the cruciate entheses, not ligament bodies. Complete ligament geometry and
all qualified acceptance remain open. This does not change BMFToolkit geometry,
landmarks, constructed symmetry or whole-body female coverage.
