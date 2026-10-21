# Shoulder and pectoral-girdle joints — research edition 0.12.0

A bounded Phase 3 draft. Earlier acceptance gates remain open. No independent
medical, illustration or actual browser/Mac/iPad acceptance is claimed.

## Scope and source roles

`joints.html` presents glenohumeral (GH), acromioclavicular (AC) and
sternoclavicular (SC) source objects, plus selected girdle context. It uses the
same pinned Open3DModel upper-limb export as `upper.html`. It is separate from
BodyParts3D, HRA, BMFToolkit and the other Open3DModel regional reference.

| Group | Selections | Interpretation |
| --- | ---: | --- |
| Bones | 5 | Humerus, scapula, clavicle, midline manubrium, right first rib |
| Capsules | 3 | Continuous GH, AC and SC source surfaces |
| Articular-cartilage surfaces | 6 | Paired supplied surfaces for the three joints |
| Costal cartilage | 1 | First-rib context, separately labelled from joint surfaces |
| Labrum | 1 | Glenoid rim; not another articular-cartilage surface |
| Discs | 2 | AC and SC source objects |
| Ligament objects | 7 | Selected continuous bodies and regional supports |
| **Total** | **25** | Source selections, not complete joint coverage |

The ligament group contains coracohumeral, coracoacromial, coracoclavicular,
costoclavicular, interclavicular and superior/inferior transverse scapular
objects. The latter two are girdle context, not GH capsular ligaments.
The coracoacromial arch is likewise distinguished from GH capsular thickenings.
The supplied right-labelled interclavicular portion is retained without
mirroring or claiming a complete bilateral band.

Provider documentation explains that named regions of continuous capsules or
ligaments can be transparent overlays. Nine audited source objects have material
index 6, `Overlays.001`, `alphaMode: BLEND`. They are withheld from runtime,
editable OBJ and selection counts:

| Withheld annotation | Source nodes | Retained parent/context |
| --- | --- | --- |
| Inferior, middle, superior glenohumeral | 19, 22, 23 | GH capsule, node 15 |
| Transverse humeral | 24 | No new parent inferred |
| Acromioclavicular | 438 | AC capsule, node 436 |
| Anterior, posterior sternoclavicular | 439, 446 | SC capsule, node 447 |
| Conoid, trapezoid | 440, 449 | Coracoclavicular ligament, node 442 |

This role audit follows exact source material identities and the provider's
construction explanation. Mesh proximity is not used to infer tissue identity.
The retained capsule and coracoclavicular parent surfaces are unchanged.
Source `Tendon only` or cartilage material names are display metadata, not
histological evidence. Labrum, discs, articular cartilage and costal cartilage
are separately described; tissue layers, fibre architecture, measured thickness
and fluid space are not resolved. Corrected display spellings retain the exact
original names in the source register. No FMA identifier is invented.

## Learning behaviour

Joint layers, Cartilage & discs, Reveal socket/disc, Ligaments and Bones
presets keep source positions intact. GH Reveal hides the complete humerus and
its articular surface and uses an oblique source-frame camera. AC and SC Reveal
hide the clavicle and its corresponding articular surface. The girdle Surfaces
only view hides all five bones. No exploded pose, cut or motion is generated.

Regional framing uses supplied soft-tissue bounds; the Bones view uses bone
bounds. Fit all includes complete source objects for the current joint.
Girdle overview plus Fit all includes all 25 objects, including the complete
humerus and first rib. Focus includes the entire selected source object.

Selecting another joint's entry opens that region and reveals the selection.
Search, keyboard list navigation, tissue checkboxes, individual hiding,
focus/isolation, local bookmarks, source links and canonical URLs are available.
An explicit empty `hidden=` preserves restored visibility when copying a reveal
view. Arbitrary orbit angle and temporary isolation are not encoded in links.
Source names and explanations remain available if WebGL loading fails.

Humerus, scapula and clavicle position/normal/index payloads match `upper.html`
exactly, so reciprocal bone links identify the same pinned reference. The
BodyParts3D shoulder page remains labelled as a different reference. Cartilage
comparison and associated-bone buttons describe source context, not measured
attachments, contact mechanics or a registration across datasets.

## Provenance, preservation and licence

Primary provider pages retrieved 21 October 2026:

- https://anatomytool.org/content/open3dmodel-shoulder-and-pectoral-girdle-joints-ligament-parts-hidden-english-labels
- https://anatomytool.org/open3dmodel-about
- https://anatomytool.org/open3dmodel-create

The joint item is version July 2025 and credits George J.R. Maat, Eungyeol Lee
and Daniël Jansma (LUMC), with the wider Open3D project. Source contributors are
not appointed Human Atlas reviewers. This is a remodelled teaching reference,
not a raw donor segmentation, universal anatomy or accepted clinical model.

The public publisher `upper-limb-glb.zip` is 6,157,485 bytes, SHA-256
`6e42dce574f044fc7f2c4a608be213f6349d538d31d190db343f314ec7ca5368`.
Its `upper-limb.glb` is 6,799,076 bytes, SHA-256
`9a8b824935a399aef750c7b78bacdccfb54ae7104c3065147de0f37f69d82dfe`.
All archive members pass CRC. The catalogue contains 532 mesh objects; no
selected mesh or parent node has a transform.

Offline DracoPy 2.2.0 decodes 25 selected packets. All 27,358 Float32 positions,
27,358 normals and 50,718 ordered triangles are preserved in original glTF
metres/axes. Runtime GLB is 1,287,920 bytes, SHA-256
`778e2cf8e72cd7161bfbcf5f4733de46dcebaa34a500c2fbdcf6176475a03bd2`.
There is no runtime Draco dependency. One whole-scene recentering preserves
relative positions. No reflection, rescaling, per-object movement, welding,
invented surface, further decimation or synthetic connection is applied.

Selected original compressed packets, exact node/mesh/material identities,
source-name catalogue, withheld-role audit and editable untextured OBJ are in
`dist/sources/open3d-joints/`. The OBJ round-trips exactly, SHA-256
`332f11ae8a9363ac92e76694a466ec499aa0cb0aa493f68e40ff83cb6c61438d`.
Source textures, UVs, full textured GLB and GPL viewer code are omitted.
Plain teaching colours replace source display materials. Geometry derivatives,
packets and editable geometry carry CC BY-SA 4.0 with attribution and change
notices in `CREDIT.md`. All 12 earlier 3D asset byte hashes remain unchanged.

The publisher's web-export quantization and sparse surface detail remain
limitations. Source seams or contact detail are not patched or interpreted as
clinical defects. Index boundaries can be normal seams; they do not establish
capsule holes, thickness, solidity or watertightness.

## Scientific references and verification

UAMS *Joints and Ligaments of the Upper Limb*, named shoulder/SC and girdle
support rows, supports concise original context. OpenStax *Anatomy and
Physiology 2e* §9.6, Shoulder Joint / Figure 9.17, supports GH surface, labrum
and capsule context. No reference table, art or passage is reproduced.

González-Arnay et al., *The Glenohumeral Ligaments of the Anterior Aspect of
the Shoulder: Anatomical Patterning and Morphometry*, Journal of Functional
Morphology and Kinesiology 11(2):209, 26 May 2026,
https://doi.org/10.3390/jfmk11020209, is primary dissection research in 39
Thiel-embalmed specimens. It supports a brief variation note. No population
frequency, registration, clinical instruction or validation of this model is
inferred. The source-specific links are in `joints-sources.json`.

`check-joints-source.py` independently compares original archive/GLB pins,
all 25 packet/node/mesh/material identities, every position/normal/index byte,
the nine exact withheld overlay roles and the editable OBJ round-trip.
`check-joints.mjs` checks 33,320 canonical routes, 20 restored-visibility states,
25 automatic joint selections, 6,400 actual Three.js CPU mesh-visibility cases,
50 source-triangle visible/hidden picks, 40 regional/full framing cases,
three same-source bone payload matches and all 12 earlier asset hashes.

Six offline projections were visually inspected: GH overview/socket, AC
overview/disc and SC overview/disc. This is source/data and CPU geometry evidence;
no DOM, canvas, browser, WebGL or actual Mac/iPad test ran. Independent tissue,
surface/contact, source-role, terminology and final-device interpretation remain
open in G18/A16. All earlier gates and empty phase-acceptance records remain.
