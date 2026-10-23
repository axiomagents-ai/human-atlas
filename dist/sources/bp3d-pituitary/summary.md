# Pituitary source audit · 23 October 2026

Use one gross male BodyParts3D4.0 gland surface: **FJ1796 / FMA13889 / BP4630**. Female source unavailable in this bounded packet. Both IS-A and PART-OF mappings name the same single element; do not duplicate it. The PART-OF representation ID BP6711 is a concept representation record, not a second mesh.

Pinned/current HRA ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412 has 2292 paths and no pituitary/hypophysis path. Four BP3D metadata tables each identify the same one gland. Full original IS-A99 scan inspected 2234 OBJ headers and matched only FJ1796. Expanded tissue/stalk naming search retained in expanded-query.json; no source-resolved anterior/posterior or pars-region object is supplied. This is a bounded coverage statement, not universal model absence. Separate hypothalamus metadata exists but is outside the proposed gland import.

609 source positions, 609 normals and 1164 ordered triangles. **46 source-index boundary edges**, zero nonmanifold edges, zero repeated-index/zero-area/duplicate-oriented-PN triangles. One object means no pairwise overlap comparison. Open boundaries require review; do not describe this source as a closed gland or functional volume. No repair, welding, decimation or smoothing recommended.

Keep all source vertices/normals and ordered triangles. Positions: (x,z,-y)/1000 via multiplication [0.001,0.001,-0.001], then Float32. Normals: (nx,nz,-ny), then Float32, no recomputation. Header volume and bounds are raw source metadata, not app measurements. Male constructed reference is not population norms, clinical anatomy or evidence of sex differences.

Current publisher licence is CC BY4.0; original OBJ header retains historic CC BY-SA2.1Japan unchanged. Retain both notices and explicit format/axis/material changes. FMA:13889 OLS reply matches Pituitary gland and is nonobsolete.

Teaching concepts should remain a separate original diagram: no segmented anterior/posterior tissue, stalk, hypothalamic nuclei, axons, portal vessels, cells or microscopic registration imported. No measured hormone dynamics. Scientific, histology/illustration and actual browser/device acceptance remain open.
