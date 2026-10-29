# Exact retained segmental-bronchi source packet

Source: Kristen Browne and Heidi Schlehlein (2026), HRA 3D Reference Organ Set for Female, united assembly v1.10. DOI https://doi.org/10.48539/HBM637.DWBM.744 . CC BY4.0, https://creativecommons.org/licenses/by/4.0/ . Assembly created15June2026; metadata graph created9June2026. The complete original374,505,632-byte GLB remains in six lossless gzip chunks under `hra-vagina/archive`. The producer reconstructs it only in memory and verifies compressed, decompressed and original JSON hashes. Source `glb_file_of_single_organs` strings remain metadata; dedicated segmental-bronchus models and complete organ-specific metadata are not claimed acquired.

Twenty-two exact source mesh nodes retain original coordinates and filtered hierarchy:937tracheobronchial-tree →942bronchi →948left/966right. Left948 retains949cartilage →951segmental-cartilage, and955tertiary-bronchi →956–965; right966 retains967cartilage →969segmental-cartilage, and974tertiary-bronchi →975–984. All22mesh nodes are leaves. The two cartilage objects occupy separate side containers, sibling to the respective airway containers, with no newly assigned cartilage components or lobe/airway/territory membership. Other branches are excluded from this selection, not deleted from retained sources.

Twenty airway labels plus two cartilage objects are a retained source inventory, not twenty universal human segments or a diagnosis of this source specimen's branching variant. Exact HRA labels are not merged, renamed or renumbered to fit other nomenclature. In particular the separate apical958 and posterior963 surfaces remain separate; a literature B1+2 name does not establish geometric equivalence.

|Source node|Exact label|Positions|Ordered triangles|Original material|
|---|---|---:|---:|---|
|951|Cartilage of segmental bronchus|176,693|88,352|91 `VH_F_L_tertiary_bronchial_cartilage`|
|956|Left anterior basal segmental bronchus|215|395|87 `mucosa_mat`|
|957|Superior lingular bronchus|558|1,052|87 `mucosa_mat`|
|958|Left apical segmental bronchus|152|270|87 `mucosa_mat`|
|959|Left posterior basal segmental bronchus|404|750|87 `mucosa_mat`|
|960|Left medial basal segmental bronchus|206|377|87 `mucosa_mat`|
|961|Left superior segmental bronchus|329|610|87 `mucosa_mat`|
|962|Left anterior segmental bronchus|289|530|87 `mucosa_mat`|
|963|Left posterior segmental bronchus|356|666|87 `mucosa_mat`|
|964|Left lateral basal segmental bronchus|274|510|87 `mucosa_mat`|
|965|Inferior lingular bronchus|580|1,055|87 `mucosa_mat`|
|969|Cartilage of segmental bronchus|211,565|105,786|93 `VH_F_R_tertiary_bronchial_cartilage`|
|975|Right anterior segmental bronchus|629|1,197|87 `mucosa_mat`|
|976|Right lateral basal segmental bronchus|204|376|87 `mucosa_mat`|
|977|Lateral segmental bronchus|251|458|87 `mucosa_mat`|
|978|Medial segmental bronchus|327|612|87 `mucosa_mat`|
|979|Right medial basal segmental bronchus|259|474|87 `mucosa_mat`|
|980|Right posterior basal segmental bronchus|279|522|87 `mucosa_mat`|
|981|Right posterior segmental bronchus|442|832|87 `mucosa_mat`|
|982|Right superior segmental bronchus|377|708|87 `mucosa_mat`|
|983|Right apical segmental bronchus|677|1,270|87 `mucosa_mat`|
|984|Right anterior basal segmental bronchus|441|834|87 `mucosa_mat`|

Both cartilage labels are exactly “Cartilage of segmental bronchus”; lingular957/965 and right lateral977/medial978 labels also omit side. `sideBasis` grounds laterality in exact original branch948`VH_F_bronchi_L` or966`VH_F_bronchi_R` plus original source node names. No side is inferred from image appearance, mirrored geometry or generic ontology alone. Display labels remain unchanged.

All22surfaces retain original float32POSITION/NORMAL. Only cartilage951/969 has original float32COLOR_0(VEC4); no colour attribute is manufactured for the20airway surfaces. Cartilage indices remain UInt32(5125), airway indices UInt16(5123), all in original order. All68array byte strings are exact. Materials87`mucosa_mat`,91`VH_F_L_tertiary_bronchial_cartilage` and93`VH_F_R_tertiary_bronchial_cartilage` retain every original field, including91/93emissiveFactor[0.5,0.5,0.5]. Material names do not independently establish microscopic layers or histology. Mesh/node extras, hierarchy and labels remain original. Only selected storage references, accessor/view offsets and local node/mesh/material/accessor indices are repointed. Source/ancestor transforms, textures and external GLB dependencies are absent. No rescaling, simplification, reindexing, down-conversion, welding, smoothing, repair, mirroring or new registration.

The exact selectedGLB has18,140,704bytes, SHA256`f5415376f251cdef7805752a665bf4cc0f9217b75d6f0bb8b3ff881329f461f6`, preserving395,507positions/normals and207,636ordered triangles. It exceeds the per-member Git limit, so69binary members (68arrays plusGLB),36,255,644bytes in total, are retained in lossless deterministic gzip/tar chunks of at most8,000,000bytes. There is no loose selectedGLB. `payload-index.json` pins compressed bytes, chunks, logical manifest and all virtual binaries. `manifest.json` pins every physical member except itself. `logical-manifest.json` pins the complete original77-member packet. This changes storage only; all selected geometry and bytes are recoverable. No quality reduction.

`read_payload.py` exposes `payload()` for the exactGLB and `payload(name)` for any named array; `payload(verify_all=True)` verifies all69virtual binaries plus all logical nonbinary members. CLI `--glb` emitsGLB bytes, `--verify` checks the sealed packet and `--out NEWFOLDER` reconstructs a fresh complete original packet. Folder contents must exactly match the physical manifest; do not create bytecode caches. Callers must set `sys.dont_write_bytecode=True` before importing the reader. `pack_source.py` reproducibly packs fresh loose members and seals the physical manifest last.

`audit_segmental_bronchi.py` pins the retained original, copies exact arrays/material/hierarchy metadata and computes numerical topology. `check_segmental_bronchi.py` does not import the producer. It separately parses original and selectedGLBs, verifies all68original array bytes/types/accessors/source-buffer-view metadata, ordered indices, source labels, missing colour attributes, materials/extras, filtered hierarchy, original branch laterality, absent source/ancestor transforms and independently recomputes indexed/exact-coordinate topology with sparse graph connected components. Its1,843assertions pass. These are source-integrity and numerical checks, not browser/WebGL or independent scientific acceptance.

|Source node|Indexed boundary / nonmanifold edges / components|Exact-coordinate boundary / nonmanifold edges / components|
|---|---|---|
|951|176704 / 0 / 44165|266 / 38 / 126|
|956|39 / 0 / 1|39 / 0 / 1|
|957|72 / 0 / 1|72 / 0 / 1|
|958|36 / 0 / 1|36 / 0 / 1|
|959|70 / 0 / 1|70 / 0 / 1|
|960|39 / 0 / 1|39 / 0 / 1|
|961|60 / 0 / 1|60 / 0 / 1|
|962|54 / 0 / 1|54 / 0 / 1|
|963|56 / 0 / 1|56 / 0 / 1|
|964|44 / 0 / 1|44 / 0 / 1|
|965|117 / 0 / 2|89 / 0 / 1|
|969|211572 / 0 / 52886|494 / 19 / 140|
|975|71 / 0 / 1|71 / 0 / 1|
|976|36 / 0 / 1|36 / 0 / 1|
|977|52 / 0 / 1|52 / 0 / 1|
|978|50 / 0 / 1|50 / 0 / 1|
|979|52 / 0 / 1|52 / 0 / 1|
|980|40 / 0 / 1|40 / 0 / 1|
|981|62 / 0 / 1|62 / 0 / 1|
|982|56 / 0 / 1|56 / 0 / 1|
|983|104 / 0 / 1|104 / 0 / 1|
|984|60 / 0 / 1|60 / 0 / 1|

No zero-area triangles were found by float32 cross-product evaluation. The many indexed cartilage components reflect source index partitioning. Exact-coordinate topology groups identical positions for analysis only; runtime geometry is neither welded nor repaired. Neither component count is a cartilage ring or plate count. Boundaries/nonmanifold edges do not establish biological openings, joins, continuity, completeness, nonintersection, open lumens, patency, airflow or clearance. Triangle intersections were not calculated. Inferior lingular965 has two indexed components and one exact-coordinate component; these numerical results do not establish a biological disconnection or new join.

Airway surfaces do not provide receiving lung-region boundaries or volumes, a complete bronchial wall, microscopic layers/cells, glands, muscles, vessels, nerves or functional mechanics. No uniform tissue type or per-airway plate map is assigned. This is one female-named assembly, not sex-specific/population coverage or registration to older whole-body references. Original source materials/attributes remain distinct from teaching colours and separate schematic diagrams. No clinical assessment. Upstream assembly review does not approve Human Atlas; independent scientific, target-browser/device, accessibility and learner acceptance remain open.

Reproduction: run the producer against the retained repository into a new output folder, copy the current independent checker/reader/packer/documentation there, run the independent verifier, and run the packer after all metadata is final. Retain attribution, transformation notes and qualifications with derivatives and downloads.
