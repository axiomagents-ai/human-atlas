# Exact retained lobar-bronchi source packet

Source: Kristen Browne and Heidi Schlehlein (2026), HRA 3D Reference Organ Set for Female, united assembly v1.10. DOI https://doi.org/10.48539/HBM637.DWBM.744 . CC BY4.0, https://creativecommons.org/licenses/by/4.0/ . Assembly created15June2026; metadata graph created9June2026. The complete original374,505,632-byte GLB remains in six lossless gzip chunks under `hra-vagina/archive`. The producer reconstructs it only in memory, verifying compressed, decompressed and source-JSON hashes. Original `glb_file_of_single_organs` values are retained metadata; dedicated lobar-bronchus models and complete organ-specific metadata are not claimed acquired.

Seven exact surfaces retain source coordinates and filtered hierarchy:937tracheobronchial-tree →942bronchi →948left-bronchi/966right-bronchi. Left948 retains949cartilage →950lobar-cartilage, and952lobar-bronchi →953left-superior/954left-inferior. Right966 retains967cartilage →968lobar-cartilage, and970lobar-bronchi →971right-middle/972right-superior/973right-inferior. Main-bronchial943, segmental cartilage951/969 and tertiary955/974 branches are excluded. All seven mesh nodes are leaves. The two cartilage surfaces occupy separate side-branch containers, sibling to the respective lobar-bronchus containers; they are not cartilage children of individual lobar surfaces. No cartilage component is newly assigned to a lobe or bronchus.

| Source node | Exact label | Positions | Ordered triangles | Original material |
| --- | --- | ---: | ---: | --- |
|950|Cartilage of lobar bronchus|42,713|21,358|90 `Default_Material`|
|953|lobar bronchus of left lung upper lobe|230|385|87 `mucosa_mat`|
|954|lobar bronchus of left lung lower lobe|323|558|87 `mucosa_mat`|
|968|Cartilage of lobar bronchus|58,431|29,218|92 `VH_F_R_lobar_bronchial_cartilage`|
|971|Middle lobar bronchus|153|262|87 `mucosa_mat`|
|972|Right superior lobar bronchus|141|224|87 `mucosa_mat`|
|973|Right inferior lobar bronchus|399|692|87 `mucosa_mat`|

Both cartilage labels are exactly “Cartilage of lobar bronchus”; the middle-lobar label also omits side. Inventory laterality is therefore grounded in original source branch948`VH_F_bronchi_L` or966`VH_F_bronchi_R`, alongside the original source node names. The `sideBasis` field records this evidence. No side is inferred from an image, mirrored geometry, generic ontology term or the two identical cartilage labels alone. Display labels remain unchanged.

All seven surfaces retain original float32POSITION/NORMAL and orderedUInt16indices. Only cartilage950/968 has sourceCOLOR_0(VEC4); none is manufactured for the five bronchus surfaces. All23 original arrays are byte-identical. Source material87`mucosa_mat`,90`Default_Material` and92`VH_F_R_lobar_bronchial_cartilage` retain all values, including any emissive fields. Material names do not independently establish histology. Mesh/node extras, hierarchy and labels remain original. Only selected storage references, accessor/view offsets and local node/mesh/material/accessor indices are repointed. Source/ancestor transforms, textures and external GLB dependencies are absent. No rescaling, simplification, reindexing, welding, smoothing, repair, mirroring or new registration.

The selectedGLB has4,401,084bytes, SHA256`bd9f63b56fabda5b601f921a19c27a0d11e8b52acad31a0ac30b00e7a8af8b7c`, preserving102,390positions/normals and52,697ordered triangles. All24binarymembers (23arrays plusGLB) and every other physical member are below8MiB; no lossless chunk conversion is needed. `read_payload.py` exposes `payload()` for exactGLB bytes and `payload(verify_all=True)` for allbinarymembers. CLI `--glb` emits binary, `--verify` checks every manifest member, and `--out NEWFOLDER` reconstructs a fresh complete packet. The manifest excludes itself and bytecode caches. Do not create bytecode in the sealed packet.

`audit_lobar_bronchi.py` independently pins the retained original, copies exact arrays and material/hierarchy metadata and computes numerical topology. `check_lobar_bronchi.py` does not import the producer. It separately parses original and selected GLBs, verifies all23 original array bytes/types/accessors, ordered indices, materials/extras, filtered hierarchy, labels/side evidence, missing colour attributes, absent source/ancestor transforms and independently recomputes indexed/exact-coordinate topology via sparse graph connected components. Its513assertions pass. These are source-integrity and numerical checks, not browser/WebGL or independent scientific acceptance.

| Source node | Indexed boundary / nonmanifold edges / components | Exact-coordinate boundary / nonmanifold edges / components |
| --- | --- | --- |
|950|42,716 /0 /10,676|528 /0 /13|
|953|81 /0 /1|81 /0 /1|
|954|96 /0 /1|96 /0 /1|
|968|58,436 /0 /14,604|844 /0 /14|
|971|46 /0 /1|46 /0 /1|
|972|58 /0 /1|58 /0 /1|
|973|120 /0 /1|120 /0 /1|

No zero-area triangles were found by float32 cross-product evaluation in the selected arrays. The many indexed cartilage components reflect source index partitioning; exact-coordinate topology groups identical positions for analysis only. Shipped geometry is not welded or repaired. Neither component count is a cartilage ring or plate count. Boundaries/nonmanifold edges do not establish biological openings, joins, continuity, completeness, nonintersection, open lumens, patency, airflow or clearance. Triangle intersections were not calculated.

Five labelled lobar-bronchial surfaces and two cartilage objects do not establish a complete bronchial tree, bronchial wall, microscopic layer/cell inventory, glands, muscle, nerves, vessels or functional mechanics. No uniform tissue type or per-lobe plate map is assigned. This is one female-named assembly, not sex-specific/population coverage or registration to older whole-body references. Original source materials/attributes remain distinct from any teaching display colours or separate schematic diagrams. No clinical assessment. Upstream assembly review does not approve Human Atlas; independent scientific, target-browser/device, accessibility and learner acceptance remain open.

Reproduction: run the producer against the retained repository, then the independent checker. Regenerate the sealed manifest only after all files are final. Retain attribution, transformations and qualifications with derivatives and downloads.
