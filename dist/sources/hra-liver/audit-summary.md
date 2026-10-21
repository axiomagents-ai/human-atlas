# Pinned HRA liver source audit

Audited 2026-10-21. Read-only primary-source inspection for Human Atlas. No medical, educational, browser or device acceptance is implied.

## Inputs and reproducibility

Repository: `hubmapconsortium/ccf-releases`, commit `b036a91aaf7234f462b1249d4a5f4fb0e982f412`. Paths: `v1.3/models/VH_F_Liver.glb`, `v1.3/models/VH_M_Liver.glb`, `v1.3/markdown/ref-organs/liver-female.md`, `liver-male.md`. All literal raw URLs, lengths and SHA256 values are in `inputs.json`; full GitHub tree response is in `tree.json`.

| Reference | Source bytes | SHA256 | Nodes / meshes / primitives | Position and normal rows | Triangles |
| --- | ---: | --- | --- | ---: | ---: |
| Female | 1,738,032 | ad9b0be0ff253e7bfe31bfffc00017dafce226d4f3e7804a81cbb4c2e269d598 | 33 / 26 / 26 | 48,116 each | 93,303 |
| Male | 1,135,892 | e94f18646d1b8f72cc45b92bdd67bbb4eb71d5bf954888bc8b8f8b52b3940b6a | 33 / 26 / 26 | 31,264 each | 60,369 |

Total: 52 distinct source objects, 79,380 position rows and 79,380 normal rows, 153,672 ordered triangles. Each mesh has one indexed TRIANGLES primitive with Float32 POSITION and NORMAL attributes and UInt16 indices. Two shared bufferViews; position/normal view uses 12-byte stride. No node or ancestor transforms, extensions/compression, textures, UVs, vertex colours, skinning, animations or morph targets. Two source materials. glTF2 source payloads are finite and every index is in range. Original file frames and hierarchy must remain intact. Do not register either source to another atlas or infer transforms from bounds.

`audit.py` independently decodes both binary payloads. `audit.json` contains all 52 node/mesh IDs and names, raw extras, ancestry, children, index types, accessor definitions, exact decoded position/normal and ordered UInt32 index hashes, actual bounds, and source-index edge counts. It records exact and explicitly diagnostic rounded triangle matches. Re-run with `python /workspace/scratch/liver-audit/audit.py`.

## Attribution and license

Both pinned source metadata records describe organ **v1.1**, dated **6 May 2022**, created from the NLM Visible Human Female or Male. Creators: **Kristen Browne; Heidi Schlehlein**. Project lead: Katy Börner. Publisher: HuBMAP; funder NIH, award OT2OD026671. License: **Creative Commons Attribution 4.0 International**. Female DOI `https://doi.org/10.48539/HBM798.JZZM.649`; male `https://doi.org/10.48539/HBM677.HVRF.764`. The female source's recommended individual citation uses 2021; the male uses 2022. Retain this provenance rather than silently harmonizing citation years. Both embedded anatomical_structure_of values use unversioned `#VHFLiver` / `#VHMLiver` except the unnamed segment rows noted below.

The original source lists Anna Maria Masci, Tim Kendall and Ayako Suzuki as upstream reviewers. These are upstream provenance only: they have not reviewed, accepted or been appointed to Human Atlas.

## Proposed bounded anatomy scope

Each source contains 26 meshes, grouped for UI purposes as follows. These UI classes are not extra anatomical meshes.

| Class | Count per reference | Female source nodes | Male source nodes |
| --- | ---: | --- | --- |
| Named segment surface patches with missing concept identity | 8 | 14,15,17,18,21,22,23,24 | 14,15,16,17,20,21,23,24 |
| Labelled caudate and quadrate lobe surface patches | 2 | 19,25 | 12,25 |
| Capsule surface | 1 | 8 | 2 |
| Region patches | 9 | 1,2,3,4,5,6,7,9,10 | 1,3,4,5,6,7,8,9,10 |
| Ligaments | 6 | 27–32 | 27–32 |

The nine region patches comprise gastric, suprarenal, renal, duodenal, esophageal and colic impressions, porta hepatis, bare area and diaphragmatic surface. An impression is a liver surface-region patch, not a model of the neighbouring stomach, kidney, adrenal gland, duodenum, esophagus or colon. The porta hepatis patch is not an opening with measured lumen, nor a portal-vein, artery or bile-duct reconstruction. Six ligaments: coronary, falciform, triangular, ligamentum venosum, round ligament and hepatoduodenal. The triangular object is generic; do not invent separate left/right identities. Source node spelling `hepataduodenal` differs from its valid label `hepatoduodenal`; preserve raw names in evidence.

All **eight segment objects per reference** have `anatomical_structure_of`, `label`, `ontologyid` and `representation_of` equal to `-`. Names and hierarchy alone do not supply missing ontology IDs. They may be exposed in a clearly source-qualified branch, but should be excluded from automatic concept-based reference switching and from any asserted clinical Couinaud-number mapping. Do not assign I–VIII or map subdivisions onto neighbouring vessels. All ten parenchymal/lobe objects are open surface patches; they are not closed functional segment volumes. Avoid the phrase “functional segments reconstructed”.

The female hierarchy has a particularly explicit conflict: node15 `VH_F_left_superomedial_segment` is under left-lateral group node13, while node17 `VH_F_left_superomedial_segment1` is under left-medial group node16. Male21 is named left_posterolateral under its left-lateral group. Do not repair, rename the female15 to posterolateral, equate by position or infer its identity. All 16 unnamed segment objects remain qualified even where the directional name appears plausible.

Source groups are not additional lobe meshes. Female group11→12left +20right; female caudate25 is under right20. Male group11→12caudate +13right +18left. Do not treat different source caudate parentage as a biological reference difference, or equate “right scope” across references. Quadrate is a child of the inferior-medial mesh in both sources (female18→19, male24→25); selecting that parent must not accidentally treat the child as the same object.

## Overlap and topology handling

The capsule, region patches and parenchymal patches describe related external surfaces. Use explicit alternate views or isolate a selected surface; do not present all opaque layers as mutually exclusive tissue compartments. Do not smooth, close, inflate, project or otherwise repair payloads.

**Male porta hepatis node10 (718 triangles) is an exact oriented position+normal triangle subset of male bare-area node1 (2,720 triangles).** Exact matching permits cyclic corner rotation, but preserves orientation and all Float32 position+normal bytes. The two objects must not be co-rendered as independent opaque surfaces. Prefer explicit mutually exclusive region selection, or withhold one from a simultaneous composite while preserving both raw source files and the caveat. This geometric overlap is not evidence that the two anatomical concepts are synonymous. No other exact matching triangle pair was found.

**Female: zero pairwise exact or 1e-7-metre-quantized matching triangles.** This does not establish absence of spatial overlap, full surface independence or exact deduplication. Female capsule has 230 source-index boundary edges, male capsule has zero; every other object is open according to source index edges. No source object has an edge indexed more than twice or a repeated exact position triangle. These checks do not independently establish anatomical validity, manifoldness after positional welding, or absence of self-intersection. Capsule coverage therefore cannot be assumed identical across references.

The rounded 1e-7 diagnostic additionally finds 15 male diaphragmatic triangles with various segment/lobe objects. It is explicitly a rounding diagnostic, not an exact duplicate proof or license to alter/drop geometry.

## Ontology check boundary

`ontology-check.json` and `ontology/` cache primary EMBL-EBI OLS responses. All ten distinct UBERON IDs and eight distinct FMA IDs resolve to non-obsolete terms with labels matching the source concepts. FMA requires its canonical legacy IRI `http://purl.org/sig/ont/fma/fma14487` (similarly for each number): initial OBO-style PURL lookups returned HTTP404, then the correct FMA namespace resolved every term. The failed alias attempts are retained as lookup provenance; they are not evidence of wrong identity or obsolescence. Preserve exact source IDs, labels and raw representation_of strings, and retain any canonical lookup IRI separately. No new identity is assigned to the 16 unlabelled segment objects by this audit.

## What is absent

Neither GLB contains hepatic artery, portal-vein or hepatic-vein meshes, bile ducts/canaliculi, gallbladder, microscopic lobules, sinusoids, hepatocytes, Kupffer cells, other digestive organs or a digestive tract. The source includes no flow, timing, pressure, dimensions of tissue thickness, physiology, clinical segmentation numbering or registered microscopic context. Vessels may exist elsewhere in HRA, but this bounded audit does not download, register, join or validate them.

The same pin includes an independent liver-lobule FTU illustration and ASCT+B table. Their source metadata/table were downloaded for provenance only (`2d-ftu-liver-liver-lobule.md`, `ASCT-B_VH_Liver.csv`). The FTU is an independently authored stylized teaching illustration, not a section registered to either 3D organ. It is Rachel Bajema, 2022, CC BY4.0, DOI `https://doi.org/10.48539/HBM389.SXZQ.599`, illustration v1.1 dated15Dec2022. No illustration artwork was downloaded or copied in this audit. A future original concept map must be independently source-backed and visibly distinguished from actual organ geometry.

## Implementation recommendation

Keep original GLBs and metadata downloadable. Preserve all exact source positions, normals, ordered triangles, hierarchy and extras when preparing runtime geometry. Expose 18 identified objects per reference plus an explicitly qualified eight-object source surface branch if useful; all 16 ambiguous objects clear on reference switch. Use unique matching concepts for the 18 identified counterparts, and record raw node names/source hashes. Keep capsule, parenchymal surfaces and region-patch modes distinct and prevent simultaneous male bare-area/porta rendering. Medical/reviewer/phase acceptance remains false/open.
