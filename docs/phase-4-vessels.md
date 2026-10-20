# Selected right-thigh vessels — research edition 0.6.0

A bounded extension of the existing Phase 4 muscle study. All earlier source
scenes and acceptance gates remain. No phase is formally accepted.

## Experience and scope

`thigh.html` has 31 selections: the original 14 muscle/head entries and five
bones plus 12 source vessel objects. Five are classified as arteries and seven
as veins in the exact IS-A table. Vessels, Arteries and Veins presets hide
muscles while retaining bone context. Group controls can restore any muscle
context. Search, hide, focus/isolate, bookmarks and URLs apply to each object.
Old links with four explicit groups keep their previous visibility.

The source objects are not clipped to the thigh. The external iliac pair gives
proximal context; the popliteal pair gives distal context. The great saphenous
object extends below the thigh. Frame thigh uses muscle bounds. Fit all uses
all complete source bounds. Selection focus frames the entire selected object.
No object is moved independently, thickened, joined or completed.

| Exact source name | Concept | Original object |
| --- | --- | --- |
| right external iliac artery | FMA18806 | FJ3567 |
| right femoral artery | FMA70249 | FJ2143 |
| right lateral circumflex femoral artery | FMA20801 | FJ2158 |
| descending branch of right lateral circumflex femoral artery | FMA21422 | FJ2057 |
| right popliteal artery | FMA77380 | FJ2170 |
| right external iliac vein | FMA18885 | FJ3568 |
| right femoral vein | FMA21188 | FJ2144 |
| right deep femoral vein | FMA51042 | FJ2135 |
| right lateral circumflex femoral vein | FMA44920 | FJ2201 |
| right medial circumflex femoral vein | FMA44918 | FJ2202 |
| right great saphenous vein | FMA21379 | FJ2145 |
| right popliteal vein | FMA44328 | FJ2171 |

## Scientific context

Brief original route explanations are checked against OpenStax Anatomy and
Physiology 2e §20.5, Tables 20.10/20.16 and the lower-limb discussions:
https://openstax.org/books/anatomy-and-physiology-2e/pages/20-5-circulatory-pathways

Educational links express selected continuation, drainage and source-defined
branch relationships; they are not a measured connectivity graph. IS-A is
classification, not an arterial branching map. The femoral artery object is
not arbitrarily split into common/superficial/deep segments. The source table
has no separately named deep femoral or medial circumflex femoral artery
object; the atlas does not invent these missing selections or imply absence
from a real person's body. Other source branches are outside this bounded set.

Arterial origin variation is cross-checked in original dissections:

- Chaudhary, Patra and Garg (2024), *Anatomy & Cell Biology* 57(3), 346–352,
  DOI 10.5115/acb.24.047. Abstract: 32 femoral triangles from 16 adult cadavers.
  https://pubmed.ncbi.nlm.nih.gov/39005044/
- de Villiers and Keet (2025), *Surgical and Radiologic Anatomy* 47, 205,
  DOI 10.1007/s00276-025-03702-z. Methods/Results: 60 lower limbs from 30 donors;
  variable arterial origins. Full publisher article retrieved 20 October 2026.
  https://link.springer.com/article/10.1007/s00276-025-03702-z

These studies contextualize variation; they do not validate BodyParts3D or this
app, establish universal branching patterns, or authorize clinical use. No
research illustrations, tables or textbook passages are reproduced. No claim
about surgical technique or patient-specific anatomy is included.

Red arteries and blue veins are teaching colours. The source surfaces do not
resolve lumens, valves, vessel-wall layers, capillary beds or blood flow.
No complete vascular tree or innervation map is claimed.

## Source identity and transformations

BodyParts3D 4.0 `isa_BP3D_4.0_obj_99.zip`, SHA-256
`40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e`,
142,903,898 bytes. The first full transfer was interrupted; remaining byte
ranges were checked against exact Content-Range and response lengths. The
reassembled file matches the pinned full hash and all ZIP members pass CRC.

Official source: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/data-7.html
Licence rechecked 20 October 2026:
https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html

BodyParts3D, © The Database Center for Life Science licensed under CC
Attribution 4.0 International. Original OBJ headers retain the older CC BY-SA
2.1 Japan notice; the current official licence dated 27 February 2025 states
CC BY 4.0. Both observations stay in the evidence packet.

As in the male skeleton and thigh study, `(x,y,z)` millimetres becomes
`(x,z,-y)/1000` metres. Every source vertex and ordered triangle is retained,
with Float32 coordinates, recalculated shading normals and display colours.
Each entry has exact concept/name/single-object mapping and real artery
(FMA50720) or vein (FMA50723) membership. Retained originals are in
`dist/sources/bp3d-thigh/`; `data/thigh-evidence.json` records hashes and limits.
The earlier 19 payloads, names, kinds and source mappings remain unchanged.

## Validation and remaining acceptance

- 80,468 source positions and 144,750 triangles compared with original OBJ data.
- All prior five bone payloads match the existing detailed skeleton.
- 2,048 canonical route/selection combinations, 1,984 actual CPU mesh-visibility
  checks and 62 actual triangle/hidden-picking checks, plus isolation/reset.
- Muscle-only regional framing versus full supplied geometry bounds.
- Retained earlier views, unique IDs, source claims and local asset integrity.

Reproduce with the pinned original archive in a scratch source directory:

```sh
python scripts/prepare-thigh.py /absolute/source-directory
python scripts/check-thigh-source.py /absolute/source-directory
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-thigh-vessels.py
```

CPU geometry projections support internal asset inspection only. No supported
browser/WebGL, Safari, Mac or iPad acceptance is claimed. Independent medical
review is unassigned. Complete female skeleton and selected-joint ligaments
remain earlier blockers. Next runnable bounded task: source-identified major
nerves in this same regional reference, with original extent and no invented
innervation/branch claims.
