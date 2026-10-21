# Large-intestine source surfaces and colon concepts — 0.19.0

Partial Phase 5 implementation; no medical or whole-phase acceptance.

Pinned HuBMAP CCF b036a91aaf7234f462b1249d4a5f4fb0e982f412 v1.3 contains
SBU_F_Intestine_Large.glb and SBU_M_Intestine_Large.glb, organ v1.2, 6 May 2022,
CC BY4.0. Kristen Browne/Heidi Schlehlein are credited with Arie Kaufman/Stony
Brook base data and custom ZBrush modelling. The source study describes a male
model fitted to the Visible Human male body and guiding female model design.
Internal VH_* names stay raw; these are not independent female/male donor
segmentations or measured sex differences. Original metadata/upstream review is
retained and does not imply Human Atlas approval.

Ten surfaces per reference: ascending, transverse, descending, sigmoid colon;
hepatic/splenic flexures; caecum; appendix; ileocecal valve; rectum. All ten UBERON
identities resolve nonobsolete and agree with source labels/URIs. All 28,163
positions/normals and 54,599 ordered triangles match independent original decoding.
Runtime indices use UInt32; teaching materials replace originals and UVs are omitted.
Original GLBs, metadata, attributes/hierarchy catalogue, audit, cached ontology
responses, provenance sources and credits remain under dist/sources/hra-colon.
All 25 earlier GLBs retain their hashes. No source movement/repair/weld/registration.

Every mesh has source-index boundary edges, with no measured closed volume or
functional lumen. No nonmanifold source-index edges, duplicate or degenerate
triangles were found. Four male partial oriented position/normal triangle overlaps:
1/3=1025; 2/6=156; 3/7=932; 6/7=588. These are not complete duplicates or unions.
Canonical visibility prevents each pair competing: default overview hides male
flexures3/6; selecting a flexure hides its competing adjacent sources. Selecting
transverse hides both flexures. Restore preserves the guard; flexure-only view
shows two objects. Female has no exact pairwise triangle overlap, which is not
an anatomical validity or spatial nonintersection test. No triangle is discarded.

No microscopic crypt/cell, mucus, vessel, wall-layer, anal-canal/sphincter,
functional valve, transport/motility or microbiome geometry is supplied. The original
12-target colon concept distinguishes surface, crypt and lumen; absorptive,
goblet and renewal examples; mucus, lamina propria, sodium/water and bacterial
context. Qualitative absorption crosses the lining toward tissue/blood; mucus
points toward gut lumen. No complete ion model, fixed cell counts, universal
Paneth absence, measured barrier, species composition or clinical claim. Generic
colon teaching is not measured appendiceal, rectal or anal-canal histology.
Six primary university/NIDDK teaching sources are linked; no copied external art,
micrograph or passage. All teaching content remains draft.

Source checks compare original/runtime payloads and four overlaps independently.
CPU checks use actual Three.js: 188 routes, 44 overlap guards, 20 source/reference
transfers, 40 mesh visibility cases, 40 visible/hidden ray picks and 28 frames.
Four offline overview/flexure projections were inspected. Supported Chrome preview
passed twelve pointer targets, list/SVG keyboard, reference transfer, male overlap
controls both ways, presets, search, hide/restore, save/reload, clipboard and lesson/
correction context. Screenshot: docs/qa/colon-concept-browser.jpg. WebGL could not
initialize; this is DOM/SVG/fallback evidence only. Actual 3D, Mac/iPad, Safari,
accessibility, learner and independent scientific acceptance remain open.

Five study steps/four questions bring totals to ten tours, 49 steps, 36 draft
questions and 1109 local correction contexts across 22 modules. G29/A27 are open;
all reviewers remain null and correction packets local/unsubmitted. Next runnable:
bounded stomach/upper-GI source audit with absent sources recorded explicitly.
