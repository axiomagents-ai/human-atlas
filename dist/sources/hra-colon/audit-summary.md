# Pinned large-intestine source audit

Pin: hubmapconsortium/ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container. Organ metadata v1.2, 6 May 2022; CC BY4.0. Creators Kristen Browne/Heidi Schlehlein; original metadata retains upstream reviewer Yiing Lin. These persons have not reviewed Human Atlas.

## Provenance

SBU_F_Intestine_Large.glb and SBU_M_Intestine_Large.glb contain VH_* node names and VH reference extras, but metadata describes SBU data from Arie Kaufman as a base for custom ZBrush modelling. The primary HRA source study says the male model was modified to fit VH male and guided female design. Do not describe the female as an independently segmented female donor. No evidence of population sex differences or cross-module registration follows from the reference names. See provenance-sources.json.

## Exact inventory

|Reference|Objects|Positions / normals|Ordered triangles|
|---|---:|---:|---:|
|female|10|10636|20421|
|male|10|17527|34178|

Total: 20 meshes, 28,163 positions/normals and 54,599 ordered triangles. Preserve all original files and payloads. Prior 25 runtime GLBs should remain byte-identical.

All 20 mesh nodes are children of their source root (node0). No node transform, image, texture or extension is present. Positions/normals Float32; source indices UInt16 with nontrivial byte offsets; UInt32 runtime indices preserve exact index values. Male ileocecal-valve8 also supplies TANGENT/TEXCOORD_0; these may be omitted at runtime if transformations are documented and originals preserved.

All source labels, ontologyid and representation_of agree. Ten distinct UBERON terms resolve to exactly one nonobsolete OLS term; complete cached responses and hashes are in ontology/ and ontology-check.json. Each reference supplies exactly one instance of each term, enabling ten semantic counterparts. No missing/placeholder identity detected.

## Topology and overlap

Every mesh has source-index boundary edges. No measured tissue volume, bowel-wall thickness, lumen patency, watertight join or manifoldness is established. No >2 incidence edge, repeated-index/zero-area triangle or exact oriented position+normal duplicate triangle was detected within any object.

Female has no exact pairwise oriented position+normal triangle overlaps. Male has four partial overlaps:

|Source nodes|Exact common triangles|
|---|---:|
|1 / 3|1025|
|2 / 6|156|
|3 / 7|932|
|6 / 7|588|

Male1 ascending / male3 hepatic flexure:1025; male2 descending / male6 splenic flexure:156; male3 hepatic / male7 transverse:932; male6 splenic / male7 transverse:588. These are partial overlaps, not full duplicate objects or complete unions. Retain every payload; a display guard/conflict graph can prevent simultaneous rendering of conflicting surfaces. Hiding an entire conflicting object also hides its unique triangles, so describe alternate source views, not complete repaired anatomy. No corresponding female deduplication claim.

Conflict graph: 1↔3;2↔6;3↔7;6↔7. Source topology and overlap interpretations require scientific/illustration review. No source repair, remeshing, smoothing, welding, closure, rescaling, mirroring or coordinate registration.

## Coverage limits

Both supplied references include hepatic/splenic flexures, ascending/transverse/descending/sigmoid colon, caecum, vermiform appendix, ileocecal valve and rectum. No separate anal-canal, sphincter, mucosal crypt, epithelial-cell, vessel, lymph, wall-layer or microbiome mesh is supplied. Distinguish ileocecal-valve source surface from dynamic closure, donor function or a connected small-intestinal junction. No measured motility, microbiome composition, absorption/secretory rates or functional continuity is supported.

All provenance, engineering and ontology checks are evidence for import integrity only. No independent anatomy, histology, illustration, browser/WebGL, accessibility, learner or actual-device acceptance is claimed.
