# Representative bone → tissue pathway — research edition 0.8.0

This implements a bounded Phase 3 draft requirement. No phase is accepted.

## Experience and scope

`bone.html` connects three original schematic maps and a published-evidence
step. There are four shaft compartments, six secondary-osteon features and
five osteocyte/space targets. The diagram targets have stable IDs, two
explanation levels, sources and explicit draft status. A lacuna is a matrix
space; it is not conflated with the cell body, and a canaliculus is distinct
from the cell process it accommodates. No universal lamella/cell counts,
measured thickness, donor orientation or animation is asserted.

Entry links exist on the male whole-body femur, male individual femur and
separate female lower-body femur pages, on both sides. The pathway carries a
whitelisted origin token and returns to the same reference and laterality.
It does not link absent female whole-body femur geometry or imply that the
BMFToolkit mirrored left side is an unmodified observation. No meshes change.
The sidebar, Learning paths and Sources & coverage also expose the new route.

The three drawing stages load no anatomy/molecular engine or image assets.
Only the evidence stage requests the selected figure. Images initially fit the
viewport, retain their original file bytes, can be enlarged and scrolled, and
have direct original-file links. Enlargement is viewport-relative, not a
physical magnification measurement. Bookmarks are stored only in the browser.

## Primary imagery, specimen context and rights

1. Genthial et al., Scientific Reports 7, 3419 (2017), Figure 8 and Methods
   (human samples). DOI: https://doi.org/10.1038/s41598-017-03548-5 .
   Prepared anterior femoral midshaft cortex from one 92-year-old female
   donor; laterality unspecified. Ethanol fixed/dehydrated and PMMA embedded.
   THG mosaic/detail and author segmentation, with an SHG comparison. It is
   extensively remodelled tissue, not a universal healthy adult template.
2. Yu, Pacureanu, Olivier, Cloetens and Peyrin, Scientific Reports 10, 4567
   (2020), Figure 4 and Methods/Results.
   DOI: https://doi.org/10.1038/s41598-020-61269-8 .
   Published renderings of segmented porosity from sample #1 in a seven-female
   left-femur study, ages 56–95. Lateral diaphyseal samples were ethanol
   dehydrated before synchrotron X-ray phase nano-CT at ESRF ID16A. The panels
   compare 120 nm and 30 nm voxel spacing; these are not guaranteed feature
   resolutions. Donor disease/medication histories were unavailable. Colour
   identifies segmented spaces; it is not a live-cell membrane reconstruction.

Both articles publish these figures under CC BY 4.0; no separate third-party
credit restriction was found on the selected figures. Full original files,
author attribution, DOI and licence links are included. The two files total
1,970,622 bytes; hashes, dimensions, URLs and unchanged-file status are in
`data/bone-tissue-assets.json`. No source figure is retouched or cropped.
The generic diagrams are original Human Atlas SVG assets, CC BY 4.0, with
source-linked factual references; no textbook or third-party diagram pixels
or prose are copied. OpenStax, University of Leeds and Histology Guide are
factual cross-checks only, not reused artwork or blanket asset licences.

The 2017 Figure 8 caption assigns 200 µm to a–c but separately 50 µm to b.
Its d panel lacks an independent assignment. `BT01` records that overlapping
wording. Preserve all source bars and describe the issue; do not repair it by
inventing a calibration. The 2020 figure displays original 10 µm bars in both
panels. No browser measurement tool or calibration derived from voxel spacing
is supplied.

## Evidence and reproduction

`data/bone-tissue-evidence.json` records specimen transitions, preparation,
representation, exact source locations, caption issues and open review.
`bone-tissue-data.js` is the 15-record claim map; each record has null expert
identity/date and draft status. Sources are in the shared `sources.json`.
`scripts/fetch-bone-tissue.py` restores missing original images only when their
bytes match the tracked size and SHA-256; it rejects changed upstream bytes.

`scripts/check-bone-tissue.mjs` validates all 15 IDs/source references, SVG
target membership/XML, canonical routes including malformed/cross-stage
selection, six existing femur return targets, image bytes and dimensions,
local links and JavaScript syntax. Main checks run it with every earlier
module. `scripts/render-bone-tissue.mjs` produces offline SVG rasters for
internal inspection. It is not a browser or final medical rendering review.

## Remaining acceptance and next work

Independent histology/medical-illustration approval, actual browser/keyboard/
touch/screen-reader testing and Mac/iPad performance remain open (`G14`).
The actual final app presentation still requires expert review; the source
papers do not approve this atlas. Complete female overview coverage and
selected-joint interpretation remain blocked as previously documented.

Next independently runnable Phase 4 task: audit a source-backed shoulder and
upper-arm muscle study, expanding anatomical coverage beyond the lower limb
while preserving source coordinates and existing visibility/navigation rules.
Do not invent missing nerves, infer attachment footprints or waive earlier
acceptance gates.

