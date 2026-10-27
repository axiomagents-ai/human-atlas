# Exact HRA tongue source audit · 0.42.0

27 October 2026. Source engineering evidence only; no scientific, source completeness, tissue interpretation or device acceptance. Main repository remained read-only.

Source: Browne, Kristen, and Heidi Schlehlein (2026). *3D Reference Organ Set for Female, v1.10*. https://doi.org/10.48539/HBM637.DWBM.744 . Assembly creation15June2026; graph metadata9June2026. OriginalURL: https://cdn.humanatlas.io/digital-objects/ref-organ/united-female/v1.10/assets/3d-vh-f-united.glb . MetadataURL: https://cdn.humanatlas.io/digital-objects/ref-organ/united-female/v1.10/metadata.json . CC BY4.0: https://creativecommons.org/licenses/by/4.0/ . Upstream authors/reviewers apply to assembly, not Human Atlas or a dedicated mouth model. No dedicated mouth date/DOI/reviewer/version has been invented.

Full original374505632bytes SHA25695f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422. Exact JSONSHA452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08. Ordered6gzipchunks already retained under repository docs/source-archive/hra-vagina/archive. CompressedSHA03a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7. Reassembled full original matches its pin. Raw/transient copies in scratch archive/ are excluded from manifest and need not be copied into repository; use immutable prior archive chunks for replay.

Pinned HRA trees lack dedicated tongue/oral/mouth paths; this is not absence of geometry. Current retained united-female assembly has mouth hierarchy493–524 and tongue parent512. Original glb_file_of_single_organs names3d-vh-f-mouth; no separate dedicated file was downloaded or inferred. Current retained crosswalk matches all5selected names/ontology/labels.

Selection: nodes513–517,555960Float32positions/normals and276246orderedtriangles. All local/ancestor transforms absent (0→488→493→512). Every POSITION/NORMAL/index byte preserved. Source attributes POSITION/NORMAL only, noCOLOR_0. One triangle primitive each, material69.513–515UInt32indices;516–517UInt16. No geometry reduction, quantization, repair, welding, reindexing, mirroring, joining or normal recomputation.

selected-source.glb retains originalmaterial69 remapped0 and all original geometry byte values/types. Container accessor/node indices change only for compact selection; original primitive/accessor/material/node fields stay in auditJSON. SelectedGLB16646736bytes SHA33d747da33bd2c647b268e554e4489b6cea20ae702a428488ecc766a7ff54de4. Exact arrayfiles are under hra-tongue/.

| Node | Source label / ontology | Positions | Triangles | Indexed boundary edges | Coordinate boundary edges | Coordinate components |
|---|---|---:|---:|---:|---:|---:|
|513|Posterior part of tongue / UBERON:0010033|224016|111000|224016|778|1|
|514|Superior surface of tongue / UBERON:0007371|221300|110286|221300|2484|2|
|515|Inferior surface of tongue / UBERON:0007373|105068|52172|105068|1476|1|
|516|Fungiform papilla / UBERON:0002448|2328|1164|2328|718|42|
|517|Vallate papilla / UBERON:0000396|3248|1624|3248|476|13|

Source-index geometry is highly seam-split. Exact numeric Float32 coordinate equivalence is analysis only, without changing source/runtime arrays. Papilla componentcounts42/13are computational source patchcounts, not biological papilla norms or complete microscopic anatomy. Source-named papillae do not identify taste buds, receptor cells, nerves, muscle fibre histology or function.

No exact shared-position triangle duplicates between any selected pair, either winding. Shared positions:513/514=277;513/515=480;514/515=990;514/516=718;514/517=476; allothers0. Papilla/dorsal sharedpositions equal papilla boundaryedges. This supports source-adjacent patch context without verified joins, nonintersection, tissue continuity, closed volume or anatomical completeness. Triangle intersections were not calculated; no mutually-exclusive-surface requirement is inferred from names alone.

Replay: python audit_hra_tongue.py --repo <repo> --out <outside-repo>. Requires numpy. Reassembles6retainedgzipchunks, checks compressed/full-original pins, extracts exactarrays, audits source-index/coordinate topology and pair identity, and regenerates selectedGLB. Optional --source <full-original> reuses decompressed bytes after full pinverification. Original retained chunks stay immutable.

Full-quality HRA source was selected over BP3D fallback. The one in-progress official IS-A99baseline download was cancelled before completion; not verified or used. Official downloadpage lists IS-A99 and PART-OF99, with no higher-fidelity BP3D availability asserted. Keep entire source selection for future offline edition; use clearly labelled faithful source projections for hostedpreview rather than simplification to fit its cap.

Files: hra-tongue-audit.json (records/pins/arrays/topology); source-mouth-hierarchy.json (original493–524plus0/488); source-glb-json.bin (originalJSONchunk); hra-tongue/ (full selected GLB and exact binary arrays); retained-assembly-provenance/ (unchanged prior assembly metadata/receipts/pins); bp3d-candidate-acquisition.json (cancelled candidate). manifest.json excludes transient archive/. All app reviewers/date fields remain null/open.
