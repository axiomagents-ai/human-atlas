# HRA spinal-cord source audit · 23 October 2026

The source packet supports 59 labelled gross segment surfaces: 29 for the female body reference and 30 for the male reference. All source meshes are within the proposed scope. Female coverage is C1–C8, T1–T12, L1–L5 and S1–S4; male coverage adds S5. Neither supplies Co1 or separate gray/white matter, nerve roots/rootlets, ganglia, cauda equina, meninges or vasculature. A complete spinal cord is not established. No tissue or neural pathway should be inferred from these segment surfaces.

## Identity, licence and source version

HRA release-v2.0 metadata identifies Spinal Cord model-v1.0 dated 6 May 2022, by Kristen Browne and Heidi Schlehlein, under CC BY 4.0. Upstream review names Vilas Menon; this is not approval of the app’s selected presentation or educational text. These metadata files explicitly link to older v1.2-container geometry. The container version must not replace the model version. Full originals are pinned to repository commit b036a91aaf7234f462b1249d4a5f4fb0e982f412, which also matches the current main head checked this session. Downloading the metadata-linked official CDN files gives identical bytes. The v1.3-container Git blobs are also unchanged; see byte-identity-check.json and current-availability.json.

Female: 7,656,588 bytes; SHA-256 d9bfc840783a415068e34b8a1a9343fff40ad03d0025fafabf74f9d8664887f8. Male: 489,992 bytes; SHA-256 a7858d88c2237aa7d559c4c1d638923d213d2a9f46c575dea03d6ba67a9975c0. Metadata describes their source bases as Visible Human Female and Male respectively. They have different resolutions and are not a controlled donor/population or sex-difference comparison. Female metadata notes six lumbar vertebrae; the available cord segments remain L1–L5. Do not invent a sixth lumbar cord segment, vertebral level mapping or app-measured spinal-column length.

## Geometry and frames

Female: 147,293 positions and normals; 288,912 ordered triangles. Male: 8,993 positions and normals; 16,358 ordered triangles. Total: 156,286 positions/normals and 305,270 triangles. Every mesh contains one indexed triangle primitive with source POSITION and NORMAL attributes. No source nodes contain matrix, translation, rotation or scale transforms. All positions and normals are finite, every index is in bounds. selected.json retains exact Float32 position/normal SHA-256 and ordered UInt32-equivalent index SHA-256, source node/mesh/parent identity, original extras and bounding boxes. Materials may change separately for teaching.

Female source-index boundary edges total 5,672; male 1,624. Both have zero nonmanifold edges, zero repeated-index/zero-area triangles, zero within-mesh duplicate oriented position-normal triangles and zero between-mesh exact oriented position-normal triangle overlaps. Exact coordinate welding within each mesh changes neither position counts nor boundary/nonmanifold counts. These are open segment surfaces, not validated closed solids. No smoothing, repair, welding, decimation, scaling or registration is warranted by this audit. Source coordinate frames are separate; no registration to the app’s brain, skeleton or body surface is established. The audit does not validate anatomical orientation or physical calibration.

## Ontology and naming

All 59 ontologyid values agree with their representation_of URIs; 30 unique UBERON concepts are nonobsolete according to retained raw OLS4 replies. Current preferred labels use T1/L1/S1-style names where source labels use ordinal words. These are matching identities, not conflicts. Original labels/extras should remain visible. Female node ordering puts T7 and T8 before T6; use semantic segmentLabel ordering while retaining sourceNode. The T8 node name has original spelling eigth; ontology ID and source label identify T8. Source extras also retain a literal &lf; artifact in a filename field.

## Reuse

Raw source GLBs belong in docs/source-archive/hra-spinal in the versioned repository, outside the deployed web payload. Deploy metadata, exact selected catalogues, input pins, ontology replies and audits under dist/sources/hra-spinal. Do not deploy duplicate canonical-*.glb proof downloads. audit.py reads neighbouring raw sources first and then the repository archive fallback, and requires Python NumPy. It regenerates selected.json, source-primitives.json, source-hierarchy.json and audit.json. All content remains draft; no expert, browser/device or clinical acceptance follows from byte integrity.
