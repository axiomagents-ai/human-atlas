# Shoulder and upper-arm vessels — research edition 0.10.0

This extends the existing right-shoulder study in one unchanged BodyParts3D
male frame. It is a bounded Phase 4 draft, with no accepted phases or medical,
illustration, browser or device approval.

## Coverage and behaviour

The regional explorer now supplies 40 selections: the earlier 16 muscle/part/
head entries (11 named muscles) and five bones, plus 19 selected vessels.

| Arterial selections (11) | Venous selections (8) |
| --- | --- |
| Subclavian, axillary, brachial, deep brachial | Subclavian, axillary, medial brachial |
| Anterior and posterior circumflex humeral | Cephalic, basilic, median cubital |
| Subscapular, circumflex scapular, thoracodorsal | Subscapular, thoracodorsal |
| Suprascapular, thoraco-acromial trunk | |

All are source-named right-sided structures. This is not a complete vascular
tree or a complete upper-limb dissection. The single medial brachial vein does
not represent a complete paired-brachial-vein set. Wider forearm/hand networks,
other arterial/venous branches and the thyrocervical trunk are outside this
selection, rather than asserted absent from the source catalogue.

Vessels, Arteries and Veins presets retain bone context and hide muscles.
Individual and group controls can restore context. The default muscle overview,
earlier muscle views, identifiers and explicit saved visibility links remain
available. Search, focus, isolation, bookmarks and URL state include the new
selections. Red and blue are teaching colours, supported by text type labels.

Regional framing uses the original muscle bounds. No source geometry is cut
or moved. Fit all includes every full source object, and Focus includes the
whole selected vessel. The cephalic and basilic source objects extend beyond
the upper arm; their extent notes are visible with the selection.

Selected route links express usual anatomical continuation, branching or
venous communication/drainage from references. They do not verify mesh joins,
continuous lumens or simulated blood flow. Median-cubital links are communication
links without a flow-direction claim. No direct suprascapular-to-subclavian
branch link skips the omitted thyrocervical trunk. Veins are not presumed to
mirror arterial branching. Both arterial and venous patterns vary.

## Exact identity and complete source payloads

The archive and metadata pins remain those documented in
[the original shoulder study](phase-4-shoulder.md). Every source OBJ is retained
with its original header and checksum in `dist/sources/bp3d-shoulder/`.

Source classes are preserved separately from teaching groups. Axillary and
brachial arteries have source class FMA3711 (segment of artery); the
thoraco-acromial trunk has FMA30313 (arterial trunk). Other selected arteries
have FMA50720 and all selected veins FMA50723. Source class membership is
independently checked against the retained IS-A metadata.

The posterior circumflex humeral artery, FMA22685, contains two distinct original
source packets, FJ2291 and FJ2292. Both have the same exact source concept. They
remain one anatomical selection, with both surfaces and separate OBJ downloads.
Their vertices and ordered triangles are concatenated with index offsets only.
No welding, bridging, duplicate rejection or synthetic connecting surface occurs.
Each record's `sourceFiles` gives checksum, vertex/triangle start and count.

All 72,112 source positions and 124,890 ordered triangles are retained across
41 source packets and 40 selections. The GLB is 3,261,300 bytes, SHA-256
`79e8b0e014183156ce5b32e38cfb3f0bdda5cbd67464d10d3863a56771af8f80`.
The earlier 21 payloads, classes, group/family identities and five skeletal
payload matches remain unchanged. The published 0.9 baseline is retained in
`base-0.9-payloads.json` and checksum-bound in the evidence record.

Only the established (x,y,z) mm → (x,z,-y)/1000 m conversion, Float32 encoding,
GLB packaging, shading normals and teaching materials change. There is no added
decimation, per-object scaling, pose change, mirroring, registration, segmentation
or inferred vessel junction. The source is an upstream reduced reconstruction,
not a raw scan or universal normal anatomy. It does not resolve lumen, valves,
vessel-wall layers, flow, motion or physiology. CC BY 4.0 attribution and original
legacy licence notices remain intact.

## Source-grounded teaching notes

New reference records and exact evidence scopes are in `shoulder-sources.json`
and `shoulder-evidence.json`. Notes are short original factual summaries; no
reference table, artwork or passage is reproduced.

- UAMS, Arteries of the Upper Limb: named artery rows, usual origins and
  continuation boundaries. Links and territory notes use this authoritative
  anatomy table rather than infer relationships from mesh proximity.
- UAMS, Selected Veins of the Upper Limb: named venous routes and connections.
- Original dissection study (2019), *The axillary vein and its tributaries are
  not in the mirror image of the axillary artery and its branches*, PLoS ONE,
  DOI https://doi.org/10.1371/journal.pone.0210464. Supports variation and the
  distinction between venous and arterial patterns; not source registration.
- Original 2025 cadaveric case report, *Axillary Artery Variant: A Cadaveric Case
  Report and Clinical Significance*, DOI https://doi.org/10.7759/cureus.91533.
  Recent evidence for branching variation; one different cadaver is not a
  prevalence estimate or validation of this reconstruction.

## Verification and open gates

`check-shoulder-source.py` independently reads every original OBJ from the
pinned archive and compares its positions and ordered triangles to its exact
runtime GLB range. All 41 packets pass, including each of the two arterial
packets. Local indices stay inside their original packet after offsets. The
21 published baseline payloads and metadata fields match exactly.

`check-shoulder.mjs` passes 115,456 canonical state/selection routes, 10,240
actual Three.js CPU mesh-visibility cases, 82 triangle/hidden-picking cases
(one visible and one hidden case for every original packet), 22 framing cases,
source classes, family links, shared-source references and five bone matches.
Old explicit visibility links retain their groups. Vessel presets hide muscles,
regional views keep muscle bounds and Fit all uses full-source bounds. All
existing module checks also pass. Two sets of offline source projections show
muscle/deep views and arterial/venous/full-extent views.

These checks do not run a DOM, browser, WebGL or actual Mac/iPad. Independent
anatomical/illustration review and supported browser/device journeys remain
open under G15/G16. Earlier female-coverage and joint gates remain open.

Next runnable task: audit a lawful source-backed upper-limb nerve study.
BodyParts3D does not supply limb nerves; any different reference must remain
separately identified, without fabricated nerves, branches or registration.
