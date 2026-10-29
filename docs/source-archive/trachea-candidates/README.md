# Exact retained trachea source packet

The source is the retained HRA3DReferenceOrganSet female united assembly v1.10 by Kristen Browne and Heidi Schlehlein (2026), DOI10.48539/HBM637.DWBM.744, CC BY4.0. Assembly creation15June2026; graph creation9June2026. The full original remains in six lossless gzip chunks under `hra-vagina/archive`; it is reconstructed only in memory. The source JSON, compressed assembly and decompressed GLB are hash checked. No dedicated older trachea model or complete organ-specific metadata is claimed acquired.

The selection keeps node939 `VH_F_trachea` (mesh773), node940 `VH_F_tracheal_cartilage` (mesh774) and node941 `VH_F_carina` (mesh775), with hierarchy937tree →938trachea-of-respiratory-system →939trachea →940cartilage/941carina. Node939 is both a mesh and a parent; it must not be flattened or used to hide its children when selecting individual surfaces. Unrelated source937-child942 and its bronchial descendants are excluded. Source names, ontology labels and extras, including `glb_file_of_single_organs` strings, remain original metadata. All three inventory sides are null; no independent laterality is asserted.

The selected runtime GLB has730,252bytes, SHA256`c128753be1bc038613cf22996831117ed7f090e16ecd9a0577882ebed4ab0e2a`, with13,988positions/normals/vertex colours and27,720ordered triangles. Original float32POSITION/NORMAL/COLOR_0(VEC4), UInt16indices, mesh/node/extras and material86`cartilage_mat`/87`mucosa_mat` values remain exact. Only storage references, accessor/view offsets and the selected local hierarchy's node/mesh/material/accessor indices are repointed. Original source and ancestor transforms are absent. Shared coordinates remain unchanged without rescaling, registration, simplification, welding, reindexing, smoothing or repair. No textures or external GLB dependencies are present.

| Source node | Source label | Positions | Ordered triangles | Source material |
| --- | --- | ---: | ---: | --- |
|939|trachea|1,174|2,268|87 mucosa_mat|
|940|trachea cartilage|10,676|21,180|86 cartilage_mat|
|941|carina of trachea|2,138|4,272|86 cartilage_mat|

All13binary payload members (12attribute/index arrays and oneGLB) and every other packet member are below8MiB. They remain raw; no lossless chunk conversion is needed. `read_payload.py` exposes `payload()` for exactGLB bytes and `payload(verify_all=True)` for all binary members. CLI `--glb` emits binary, `--verify` checks every manifest member, and `--out NEWFOLDER` reconstructs a fresh complete packet. The physical manifest excludes itself and bytecode caches; callers should pin its SHA256. Avoid Python bytecode inside the sealed packet.

`audit_trachea.py` reconstructs and hashes the retained original, copies exact arrays and original material/hierarchy metadata, and computes indexed and exact-coordinate numerical topology. `check_trachea.py` is separately coded and does not import the extractor. It independently parses bothGLBs, compares every original attribute and ordered index byte/type, material/mesh/node fields, selected hierarchy, source/ancestor transforms, inventory/labels and both topology descriptions. Its247assertions pass. This source-integrity/numerical report is not a browser/WebGL or scientific review.

| Source node | Indexed boundary / nonmanifold edges / components | Exact-coordinate boundary / nonmanifold edges / components |
| --- | --- | --- |
|939|88 /0 /1|88 /0 /1|
|940|90 /4 /33|5 /33 /18|
|941|0 /0 /1|0 /0 /1|

Node940 has six zero-area triangles under float32 cross-product evaluation. These counts are retained without repair. Exact-coordinate analysis does not weld the shipped model. Component counts are **not cartilage ring counts**. Neither topology nor source material names establish biological holes/joins, tissue continuity, wall or layer completeness, nonintersection, cartilage cell types, an open lumen, patency, airflow, clearance or clinical assessment. Triangle intersections were not calculated.

Three source-named surfaces are not a complete tracheal wall, lining-cell inventory, submucosal glands, trachealis muscle, nerves, vessels or a functional airway model. Neither original colours nor the material names independently establish histological identity. No sex-specific/population coverage, source-registered histology or spatial registration to older whole-body references is inferred. Original and teaching display materials should remain distinguished. Upstream source review does not approve this app; independent scientific, target-browser/device, accessibility and learner acceptance remain open.

Reproduction: run the producer against the retained repository, then the independent checker. Regenerate the sealed manifest only after all packet files are final. Source transformations and qualifications belong with any future deployment/download.
