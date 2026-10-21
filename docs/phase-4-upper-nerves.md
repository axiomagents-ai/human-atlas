# Separate upper-limb nerve study — research edition 0.11.0

A bounded Phase 4 draft. No phase acceptance, independent medical approval or
actual browser/Mac/iPad acceptance is claimed.

## Scope and source identity

`upper.html` opens a separate original-right Open3DModel upper-limb reference.
It is not registered onto the BodyParts3D shoulder, whole-body models, HRA,
BMFToolkit or the other Open3DModel region. All earlier modules remain available.

| Source selection group | Entries |
| --- | ---: |
| Plexus roots (source-labelled C5, C6, C7, C8, T1) | 5 |
| Superior, middle and inferior trunks | 3 |
| Anterior and posterior division groups | 2 |
| Lateral, medial and posterior cords | 3 |
| Named nerve/root/branch/continuation objects | 18 |
| Clavicle, scapula, humerus, radius and ulna | 5 |
| Muscle/head context | 7 |
| Subclavian, axillary and brachial arteries; axillary vein | 4 |
| **Total** | **47** |

The 31 neural selections are not 31 whole nerves. The 18 nerve/root/branch
objects include five major routes (axillary, musculocutaneous, median, radial,
ulnar), both median-nerve roots, suprascapular, dorsal scapular, long thoracic,
upper/lower subscapular, nerve to subclavius, lateral/medial pectoral, medial
brachial/antebrachial cutaneous and lateral antebrachial cutaneous objects.

Brachial-plexus roots conventionally mean anterior rami, not isolated ventral
motor roots. The exact source labels remain visible. Lateral and medial roots
of the median nerve are distal contributions, separately labelled from plexus
roots. Anterior/posterior divisions are each a grouped surface object; no
individual division is segmented or counted from that surface.

Axillary nerve and a superior lateral cutaneous continuation share one source
mesh and one selection. Musculocutaneous and its lateral antebrachial cutaneous
continuation are two supplied objects, retained without a synthetic join.
The source spelling `Musculocutaneus` is corrected for display while the exact
original names remain in Sources. `Subclavian nerve.r` is displayed as nerve
to subclavius. No ontology identifier is invented from a label match.

Seven muscle/head entries include two biceps heads. Full deltoid and pectoralis
major objects are selected, without separately importing their overlaid parts.
The context is not a complete muscle, vascular, skin or joint inventory.

Distal radial branches, hand/digital networks and skin territories remain
outside this selection. The pinned 532-object catalogue has no separately
named thoracodorsal nerve object; no such geometry is fabricated. Omitted
branches elsewhere in the catalogue are not asserted unavailable in the source.

## Learning behaviour

Plexus close-up hides the clavicle to expose the plexus and uses the 13 plexus
objects for camera framing. Selecting the clavicle or restoring hidden objects
shows its complete mesh. Five major nerves retains those five source routes,
their cords, median roots and bones while hiding other neural entries.

Full nerve extents frames all neural objects. Nerves + vessels adds four
selected vessels. Muscle context restores all selected muscles; Deep arm hides
deltoid, both pectoral muscles and both biceps heads, leaving coracobrachialis
and brachialis. Every source object remains in place. Fit all includes complete
supplied extents, including long cutaneous/forearm continuations. Focus includes
the whole selected object. Camera framing never cuts a mesh.

There are 58 sourced relationship buttons, describing usual origins,
contributions and continuations. Branches can leave at several plexus levels;
the interface does not imply every branch arises from a cord. These are named
educational relationships, not measured source junctions, tracked individual
axons or simulated conduction. The axillary and radial nerves are represented
as separate usual posterior-cord branches.

Search, grouped keyboard list, hide/reveal, focus/isolation, local bookmarks,
source/attribution links and canonical study/selection/visibility URLs follow
the existing regional pattern. Changing study or clearing selection releases
isolation; hiding and camera reset retain the intended visibility state.
Source names and explanatory content remain available if WebGL cannot load.
The sidebar, main Sources & coverage page and prior shoulder/lower-limb pages
link to this explicitly separate reference.

## Publisher, licence and pinned geometry

Primary provider pages retrieved 21 October 2026:

- https://anatomytool.org/content/open3dmodel-upper-limb-english-labels
- https://anatomytool.org/open3dmodel-about
- https://anatomytool.org/open3dmodel-create

The item page labels the model July 2025 and retains a to-be-reviewed status.
Contributors include Jan Kooloos, Eungyeol Lee, Denise M.J. Arnold, Marco C.
DeRuiter and colleagues. These are source credits, not appointed Human Atlas
reviewers. It is a remodelled teaching reconstruction, not a raw donor scan,
universal normal anatomy or demonstrated male/female correspondence.

The public publisher `upper-limb-glb.zip` is 6,157,485 bytes, SHA-256
`6e42dce574f044fc7f2c4a608be213f6349d538d31d190db343f314ec7ca5368`.
Every ZIP member passes CRC. Its `upper-limb.glb` is 6,799,076 bytes, SHA-256
`9a8b824935a399aef750c7b78bacdccfb54ae7104c3065147de0f37f69d82dfe`.

Offline DracoPy 2.2.0 decodes the selected primitives. All 90,844 positions,
90,844 normals and 161,312 ordered triangles remain byte-identical to the
decoded source. The runtime GLB is 4,155,796 bytes, SHA-256
`316cc8ce9d0ebd8c29994432a5b3d28cfb9b0836ec7f2f224e098b0e9f617982`.
It has no runtime Draco dependency. glTF metre units and axes are unchanged.
All original parent and mesh nodes have no transforms. The viewer's single
whole-scene recentering preserves relative placement. There is no per-object
movement, reflection, scale, registration, welding, synthetic join or further
decimation. The web export inherits publisher quantization and is not asserted
equivalent to the higher-resolution OBJ export.

Selected original compressed packets, original primitive/node/mesh references,
full source-name catalogue and an editable untextured OBJ are retained under
`sources/open3d-upper/`. The OBJ round-trips exactly to the source positions
and triangles. Source textures, UVs, materials, full textured GLB and upstream
GPL viewer code are omitted. The existing independent Three.js viewer applies
plain teaching colours. Geometry adaptations, packets and editable geometry
carry CC BY-SA 4.0 with attribution and change notices in `CREDIT.md`.

## Scientific references and verification

UAMS *Nerves of the Upper Limb*, named plexus/ramus/branch rows, supports concise
original usual-anatomy notes and navigation. No reference table, artwork or
passage is reproduced. Bozhikova et al., *Variations in the Terminal Branches
of the Brachial Plexus in the Axillary Fossa*, BioMed Research International,
18 January 2025, DOI https://doi.org/10.1155/bmri/5547451, provides primary
dissection evidence for variable branches and communications. No prevalence,
clinical instruction or registration/validation of this separate model is
inferred. Exact evidence scopes and links are in `upper-sources.json` and
`upper-evidence.json`.

`check-upper-source.py` independently compares every decoded original
position, normal and ordered triangle to the runtime GLB, checks all 47
compressed packet/node/mesh identities and verifies the editable OBJ round-trip.
`check-upper.mjs` checks 24,576 canonical state routes, 3,008 actual Three.js
CPU mesh visibility cases, 94 original-triangle visible/hidden ray-picking
cases, 16 regional/full framing cases and all 58 educational link targets.
All 11 earlier published 3D assets retain their exact 0.10.0 byte hashes.
Earlier module regressions remain included in the main check.

Four offline source projections cover plexus visibility, five major source
routes, deep-arm context and all selected neural objects from behind. These
are geometry inspection, not DOM, browser, WebGL or device tests. Final source
interpretation, medical illustration, keyboard/touch/screen-reader journeys
and Mac/iPad performance remain open under G17 and earlier gates.

Reproduction requires numpy and offline DracoPy 2.2.0:

```sh
python scripts/prepare-upper.py /directory-containing-pinned-zip
python scripts/check-upper-source.py /directory-containing-pinned-zip
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-upper.py
```

Next independently runnable source audit: selected shoulder-joint cartilage,
capsule and ligament bodies in this same pinned upper-limb source. Distinguish
whole tissue bodies from named surface overlays; withhold ambiguous overlays.
This does not waive the earlier knee interpretation or expert/device gates.
