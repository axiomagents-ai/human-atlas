# Exact retained main-bronchi source packet

Source: Kristen Browne and Heidi Schlehlein (2026), HRA 3D Reference Organ Set for Female, united assembly v1.10. DOI https://doi.org/10.48539/HBM637.DWBM.744 . CC BY4.0, https://creativecommons.org/licenses/by/4.0/ . Assembly created15June2026; metadata graph created9June2026. The complete original374,505,632-byte GLB remains in six lossless gzip chunks under `hra-vagina/archive`; the producer reconstructs it in memory and verifies the compressed, decompressed and JSON hashes. Dedicated main-bronchus model metadata is not claimed acquired; original `glb_file_of_single_organs` values remain source metadata only.

The selection retains four source surfaces in their exact shared coordinates and hierarchy:937tracheobronchial-tree →942bronchi →943main-bronchi →944right-main-bronchus/946left-main-bronchus, with945right-cartilage below944 and947left-cartilage below946. Both bronchus nodes are meshes and parents; preserve their parent-child relation while controlling each rendered surface independently. Unselected937-child938(trachea) and942-children948/966(lobar and segmental branches) are excluded. Four surfaces are not a complete bronchial tree or wall inventory.

| Source node | Exact source label | Positions | Ordered triangles | Original material |
| --- | --- | ---: | ---: | --- |
|944|Right Main Bronchus|210|374|87 `mucosa_mat`|
|945|Cartilage of right main bronchus|35,707|17,854|88 `VH_F_R_main_bronchus_bronchial_cartilage`|
|946|Left Main Bronchus|273|495|87 `mucosa_mat`|
|947|Cartilage of left main bronchus|30,270|15,142|89 `VH_F_L_main_bronchus_bronchial_cartilage`|

All four objects retain original float32POSITION/NORMAL and orderedUInt16index arrays. Only cartilage945/947 has originalCOLOR_0(VEC4); bronchus944/946 has no source vertex-colour attribute, and none is manufactured. All14 original arrays are byte-identical. Original material values—including cartilage emissive values—node/mesh extras and labels remain intact. Only selected storage references, accessor/view offsets and local node/mesh/material/accessor indices are repointed. No textures, external GLB dependencies, source-node transforms or ancestor transforms are present. No rescaling, simplification, reindexing, welding, smoothing, repair, mirroring or new registration.

The selectedGLB is2,859,608bytes, SHA256`647953d1d88d55e9c84a68b9f711fa4288e06deda97e58b48c33e0fb2bcfe809`. It preserves66,460positions/normals and33,865ordered triangles. All15binarymembers (14arrays plusGLB) and every other physical member are below8MiB; no lossless chunk storage is needed. `read_payload.py` exposes `payload()` for the selectedGLB and `payload(verify_all=True)` for allbinarymembers. CLI `--glb` emits binary, `--verify` validates every manifest member, and `--out NEWFOLDER` reconstructs a new complete packet. The manifest excludes itself and bytecode caches. Do not create bytecode in a sealed packet.

`audit_main_bronchi.py` compares retained original pins, copies exact arrays, computes indexed/exact-coordinate numerical topology and records source metadata. `check_main_bronchi.py` does not import the producer. It separately parses bothGLBs and verifies original-array bytes/types/accessors, ordered indices, source materials, filtered hierarchy, labels/laterality, absent source/ancestor transforms and independent topology via sparse graph connected components. Its303assertions pass. These checks are not browser/WebGL or independent scientific acceptance.

| Source node | Indexed boundary / nonmanifold edges / components | Exact-coordinate boundary / nonmanifold edges / components |
| --- | --- | --- |
|944|48 /0 /1|48 /0 /1|
|945|35,708 /0 /8,926|244 /0 /8|
|946|53 /0 /1|53 /0 /1|
|947|30,272 /0 /7,563|160 /7 /7|

No float32zero-area triangles were found in these selected arrays. Indexed cartilage components mostly reflect how original indices are partitioned; exact-coordinate analysis groups identical positions for analysis only. It does not weld or repair shipped geometry. Neither count is a cartilage ring or plate count. No biological holes, joins, completeness, nonintersection, lumen patency, airflow or clearance can be inferred. Triangle intersections were not calculated. Main-bronchus labels/materials do not establish uniform histology, full-wall thickness, microscopic tissue layers, cartilage types, glands, muscle or cell populations.

Laterality is retained only from exact original right/left labels, including the lowercase side words in cartilage labels. This is one female-named source assembly, not sex-specific population coverage or registration to older whole-body references. Original materials/attributes are distinct from any teaching display colours or separate tissue diagrams. No clinical assessment or functional mechanics. Upstream assembly review does not approve Human Atlas; independent scientific, target-browser/device, accessibility and learner acceptance remain open.

Reproduce from retained source: run producer, then independent checker. Regenerate the sealed manifest only after all files are final. Keep source attribution, transformations and qualifications with future derivatives and downloads.
