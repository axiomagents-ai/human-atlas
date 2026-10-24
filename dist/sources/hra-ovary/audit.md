# HRA ovary source audit — 24 October 2026

The bounded import contains **two whole-ovary surfaces** from the HRA female reference: left and right. All source nodes and primitives were inspected before selection. There are no additional substructure meshes, unidentified nodes or conflicting left/right identities in these two files.

| Surface | Exact source identity | Vertices / triangles | Source file |
| --- | --- | --- | --- |
| Left ovary | FMA:7214 | 214 / 424 | VH_F_Ovary_L.glb |
| Right ovary | FMA:7213 | 207 / 410 | VH_F_Ovary_R.glb |

Total: **2 objects, 421 Float32 position/normal pairs, 834 ordered triangles**. The original GLB index component type is unsigned 16-bit. `indexSHA256` hashes the same ordered values encoded as little-endian UInt32; position/normal hashes use unchanged little-endian Float32 payloads. `selected.json` retains file/node/mesh/primitive identity, attributes, extras, labels, concepts, side, bounds and exact hashes. `source-primitives.json` includes every audited primitive and is identical to the selected set.

## Version, license and provenance

Historical geometry is pinned to `hubmapconsortium/ccf-releases` commit `b036a91aaf7234f462b1249d4a5f4fb0e982f412`, `v1.2/models/`. The retained metadata comes from `v2.0/markdown/ref-organs/`, describes **model v1.1**, dated **6 May 2022**, and grants **CC BY 4.0**. These container and model version labels are distinct and are preserved.

Both source descriptions explicitly state **Visible Human Female**, provided by the National Library of Medicine. Creators are Kristen Browne and Heidi Schlehlein. Alison Pouch and Kathleen O’Neill are attributed as upstream reviewers; this app has no independent expert approval. Left DOI: `10.48539/HBM499.JLMB.357`; right DOI: `10.48539/HBM453.QTZX.449`. No donor attributes beyond these qualified source-reference statements are inferred. Pregnancy, cycle phase, menopausal state, ovarian reserve, fertility and clinical status are not established.

Raw historical GLB SHA256:

- Left: `ed91414a667dec5e4e14aeaa2f8641731f06725dbc914bc0da3dd8b5d77f5062` (8,984 bytes).
- Right: `99cc2b91602feacaee08ec1771b993fc0f8b0e32a08bdd7fd6b990a6736aa53b` (8,744 bytes).

## Current official v1.3 comparison and selection

The official KG explorer route was inspected, followed to its declared CDN metadata endpoint, then to the exact distribution URLs in that metadata. No guessed asset variants were requested. The current accessible v1.3 raw source metadata is dated **15 December 2024**; its derived graph metadata is dated **8 June 2026**. Both retain CC BY 4.0 and the same named creators. These dates describe different stages of the source publication process.

The current left/right GLBs are 9,000/8,756 bytes. Their containers differ from the historical GLBs, but **all Float32 positions, normals and ordered index values are exact matches on both sides**. The only changed top-level glTF keys are `asset` (exporter string) and `nodes` (canonical FMA URI and `node_type: mesh`). Current v1.3 provides no added mesh detail or curvature. **Retain the historical immutable pins**, with current raw GLBs, metadata, crosswalks and identity receipts retained as separate audit evidence. Do not deploy duplicate originals.

Current raw SHA256:

- Left: `defd5cdc4b053b4e92193c5864bab2abae1807864ffde8bde7a7cb57f4736609`.
- Right: `381df741bf3d2511716e68db3ff70d94c0eda770d28a503af2d9fcb7b65113f8`.

Current crosswalks and graphs explicitly map `VH_F_left_ovary` to **UBERON:0002119 (left ovary)** and `VH_F_right_ovary` to **UBERON:0002118 (right ovary)**. Current raw GLBs still contain FMA:7214/FMA:7213. Preserve the literal FMA source concepts; record the upstream UBERON mappings separately. Raw OLS responses verify all four terms as exact, nonobsolete left/right labels. The historical literal FMA representation IRIs use `purl.obolibrary.org/obo/FMA_*`; OLS canonical FMA lookup IRIs and current GLBs use `purl.org/sig/ont/fma/fma*`. This URI distinction is retained, rather than silently rewriting source metadata.

The current `ccf-releases` main HEAD still equals the pinned commit. The historical metadata’s declared official CDN GLBs were freshly fetched and are byte-identical to the pinned originals. Current official CDN v1.3 assets were also fetched successfully. Receipts include exact URLs, hashes and byte sizes. A left v1.3 DOI resolution attempt returned HTTP 404; that does not negate the successfully fetched official digital object metadata and assets. DOI strings are attributed identifiers, not evidence of successful resolution.

## Source frame and laterality

Both GLBs have one root node and one mesh, with no matrix, translation, rotation or scale node transforms. Both extras state `source_spatial_entity: #VHFemaleOrgans`; anatomical structure values distinguish `#VHFLeftOvary` and `#VHFRightOvary`. Source labels, node names, FMA labels and current UBERON crosswalk labels agree on laterality. Raw left x bounds are positive and right x bounds negative; sign alone is not used to assign anatomical identities.

Original glTF coordinates and normals are retained. glTF uses a metre length convention; the current graph separately records dimensions and placements in millimetres. Graph local placements include an x rotation of −90 degrees plus translations and separate global placements. These metadata placements are recorded in `current-placements.json` and **not applied** by this audit. No app registration to other modules, mirroring, calibrated measurement, remeshing, welding or repair is performed.

## Topology and exact face checks

Both source-index and analysis-only exact-position-welded checks find one connected component per surface, Euler characteristic 2, zero boundary edges, zero nonmanifold edges and consistent shared-edge winding. Left has 636 edges; right has 615. There are no repeated-index or zero-area triangles. All vertices/normals are finite.

Within each mesh: zero duplicate position-only triangles (ignoring normal and winding), zero duplicate oriented position+normal triangles, and zero duplicate unoriented position+normal triangles. Between the two meshes: **zero shared position-only faces**, zero shared oriented position+normal faces, and zero shared unoriented position+normal faces. Position-only tests were performed independently because differing normals or winding can hide shared geometry in a position+normal comparison. No source geometry was altered by these analyses.

These are discrete mesh findings. Closed triangulations do not independently establish validated tissue volumes, function or anatomical accuracy.

## Coverage boundary

The two sources provide coarse external whole-ovary surfaces. They contain no separately modelled cortex, medulla, follicles, oocytes, corpus luteum/albicans, ovarian stroma, vessels, ligaments or microscopic cells. No follicle count, ovarian reserve, hormone state, transport, fertility or clinical interpretation can be derived from this packet. Additional educational concepts must remain separately labelled; they cannot be presented as imported source meshes.

## Reproduce

Run `python audit.py` with Python 3 and NumPy. The script makes no network requests. It verifies raw historical/current GLB pins, decodes every node/primitive, reproduces array hashes/topology/face checks and current-array equality, and verifies retained metadata hashes plus four exact nonobsolete OLS labels. It reads originals beside itself or under `../../../docs/source-archive/hra-ovary/` when installed at `dist/sources/hra-ovary/`. Current raw copies belong under the archive’s `current/` directory. Keep raw originals outside the deployed web tree.

`inputs.json`, `provenance.json`, `repository-availability.json`, `canonical-receipts.json`, `current-comparison.json`, `discovery-receipts.json`, raw metadata, crosswalks and OLS replies form the machine-readable evidence packet. `delivery-manifest.json` distinguishes recommended deployment evidence from non-deployed originals and discovery receipts.
