# Right shoulder and upper-arm study — research edition 0.9.0

Historical 0.9.0 checkpoint. The current 0.10.0 vessel extension and combined
verification are documented in [phase-4-shoulder-vessels.md](phase-4-shoulder-vessels.md).

A bounded Phase 4 implementation. No phase is accepted and no independent
medical or device approval is claimed.

## Coverage and learning behaviour

`shoulder.html` provides 21 source selections:

| Teaching group | Source entries |
| --- | ---: |
| Deltoid, separately named clavicular/acromial/spinal parts | 3 |
| Rotator cuff: supraspinatus, infraspinatus, subscapularis, teres minor | 4 |
| Anterior arm: two biceps heads, brachialis, coracobrachialis | 4 |
| Posterior arm/elbow: three triceps heads and anconeus | 4 |
| Teres major, separate from cuff membership | 1 |
| Clavicle, scapula, humerus, radius, ulna | 5 |

The 16 muscle/part/head selections correspond to 11 named muscles. They do
not represent 16 separate muscles or complete regional coverage. The deltoid
parts are source muscle-organ zones (FMA10474), biceps/triceps heads are
muscle-head class FMA85453, whole muscles are FMA5022, and bones are FMA5018.
Sibling links preserve these parent-muscle identities; group colours are
editorial teaching aids, not fascial boundaries or natural tissue colour.

Reveal rotator cuff hides other muscle groups and frames the shoulder using
the cuff muscles, clavicle and scapula. It does not cut off the humerus or
forearm bones. Deep anterior hides both biceps heads; deep posterior hides
the lateral and long triceps heads. Source geometry is never moved. Individual
Hide, group visibility, select-to-reveal, focus/isolation, search, keyboard list
navigation and browser-local bookmarks use the established regional pattern.

URL state includes study, group/individual visibility and selection. It does
not record orbit angle or physical magnification. Reset and ending isolation
retain visibility. Fit all includes complete source extents; study framing is
only a camera choice. Anconeus and full radius/ulna are elbow/forearm context,
not an assertion that the upper arm includes the complete forearm.

The page links from the main sidebar, Sources & coverage, and the five relevant
male overview/individual-bone entries. Those regional bones link back to their
exact detailed skeletal identifiers. No female or cross-dataset registration
is implied. Existing eye, bone, knee, thigh and nerve studies remain intact.

## Primary source, identity and transformations

Pinned BodyParts3D 4.0 `isa_BP3D_4.0_obj_99.zip`, SHA-256
`40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e`.
The retained `isa_element_parts.txt` hash is
`ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761`.
Exact singleton names, concepts, source classes and files are checked. This is
the IS-A distribution; PART-OF containment is not used to infer muscles.

All 36,809 source positions and 55,174 ordered triangles are retained. The
only positional change is (x,y,z) mm → (x,z,-y)/1000 m, matching the existing
male skeleton. GLB format, stable IDs, recalculated shading normals and display
materials change. No additional decimation, per-object pose/scale changes,
mirroring, tendon segmentation or artificial attachment footprints occur.
All five bone position/index payloads match the detailed male skeleton exactly.
The regional GLB is 1,562,396 bytes. Every retained original OBJ is packaged in
`sources/bp3d-shoulder/` and bound to its source checksum.

The construction paper (Mitsuhashi et al., NAR 2009, construction section)
describes an MRI foundation supplemented and edited using anatomical sources.
This is a reduced source reconstruction, not a raw scan or universal healthy
reference. Existing source-frame modelling limits remain explicit.

Current official licence, checked 20 October 2026:
https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html .
It states CC BY 4.0, updated 27 February 2025. Required source attribution is
displayed in the page footer and retained in the evidence record. Original OBJ
headers preserve the older CC BY-SA 2.1 Japan notice rather than hiding it.

## Original teaching notes and supporting references

Only concise factual notes are written; no textbook tables, art or passages
are reproduced. References and exact sections are in `shoulder-sources.json`
and `shoulder-evidence.json`:

- UAMS Human Structure Module, Muscles of the Upper Limb, relevant named rows:
  https://medicine.uams.edu/neuroscience/education/medical-school-courses/human-structure-module/anatomy-tables/muscle-tables/muscles-of-the-upper-limb/
- OpenStax A&P 2e §11.5, humerus/forearm muscle discussions:
  https://openstax.org/books/anatomy-and-physiology-2e/pages/11-5-muscles-of-the-pectoral-girdle-and-upper-limbs
- AAOS OrthoInfo, Rotator Cuff Tears, Anatomy section:
  https://www.orthoinfo.org/diseases--conditions/rotator-cuff-tears/
- StatPearls triceps anatomy, Introduction / Structure and Function:
  https://www.ncbi.nlm.nih.gov/books/NBK536996/

Muscle identity, geometry and teaching group are distinct. Source surfaces do
not establish complete tendon footprints or clinical function. No joint motion,
force, tear, treatment or precise functional isolation is simulated.

## Verification and remaining gates

`prepare-shoulder.py` imports only this new module from the pinned archive.
`check-shoulder-source.py` independently parses original OBJ vertices and
triangles and compares every converted payload with the actual GLB. The report
is bound to the output asset and source-archive hashes.

`check-shoulder.mjs` verifies source identities/classes, 11 named muscle
families, four cuff objects, unique IDs, bone payload equality, source links,
11,264 canonical route cases, all-hidden and cross-scene rejection, 1,344 real
Three.js CPU visibility cases, 42 triangle/hidden-picking cases, 16 framing
cases, finite geometry/normals, syntax and local links. Main checks include
these checks and all earlier modules. `render-shoulder.py` supplies four
offline front/back/deep source-geometry projections for inspection.

These are source/data and CPU geometry checks. They do not run a DOM, browser,
WebGL or actual Mac/iPad. Final anatomical and illustration approval, keyboard/
touch/screen-reader journeys and device performance remain open under G15.
Earlier female coverage and selected-joint interpretation remain unfinished.

The selected shoulder/arm artery and vein milestone is implemented in 0.10.0;
see phase-4-shoulder-vessels.md for current coverage, checks and next work.

