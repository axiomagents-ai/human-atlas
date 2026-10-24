# Bounded testis source audit · 24 October 2026

Use two BodyParts3D4.0 adult male IS-A99 surfaces: FJ3138/BP8578/FMA7212 Left testis and FJ3142/BP9204/FMA7211 Right testis. Stable app IDs are te-male-l-0 and te-male-r-0, reference male, groups left/right, sourceId bp3d-testis. Left has107 positions/normals and210 triangles; right108/212; totals215/422. These are coarse supplied reduced whole-organ surfaces, not fine anatomy or histology.

## Availability and identity

The complete pinned HRA ccf-releases tree has2,292 paths and no testis/testes/testicle/epididymis/seminiferous match; fresh current Git head is still b036a91aaf7234f462b1249d4a5f4fb0e982f412. The institutional HRA current ref-organ catalogue enumerates88 entries and contains no matching organ name. These are bounded inventory results, not universal absence of testis data. HRA portal/raw institutional catalogue and receipts are retained. No HRA geometry or HRA donor provenance is invented.

The official BodyParts3D IS-A tables and exact source headers identify the two side-specific elements consistently. Generic FMA7210/BP8579 maps to those same two elements and is not a third unique organ. Exact raw OLS replies verify Testis, Right testis and Left testis as nonobsolete identities. Three terms are identity evidence; only the two specific surfaces are imported. PART-OF tables do not contain the selected testis concepts; retain that taxonomy coverage difference rather than inventing a correspondence.

Fresh LATEST isa_element_parts.txt is1,142,159bytes /29,549rows / SHA256a3de74423f943b0d724ae8f59b3a817f87c423a544f8db98113b1980817cbeaf. It differs globally from the previous retained packet's1,081,344bytes /28,132rows / ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761. The four relevant generic/left/right testis mapping rows are identical. Both observations are documented in table-change.json; older module packets remain unchanged. Current raw tables are pinned independently in this audit.

## Original archive and geometry

The official142,903,898byte isa_BP3D_4.0_obj_99.zip was fully downloaded and SHA256 verified as40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e. All2,234 OBJ members pass ZIP CRC checking. The two source OBJs were also independently obtained by valid HTTP206 ZIP-member range extraction and CRC checking; full archive members equal those range-extracted bytes exactly. Full ZIP is scratch-only and is explicitly excluded from delivery/repository storage; receipts, selected raw OBJs, table snapshots and audit code provide offline replay.

FJ3138.obj is11,909bytes, SHA256bb9e548f7059fb21370b8c9612ce10fe70aa9b96945c1faea33d7cc9ed113639. FJ3142.obj is12,153bytes, SHA2561dc84c4d16139902662f08c97bc2581cb698cf8411855bcca5474e154f4ad86e. Original header comments, concept/representation IDs, build-up logic, bounds and volumes are retained literally. Header bounds/volumes are source metadata, not app measurements or validated physiological values.

Positions are parsed as source Float64, then (x,z,-y)*0.001 and Float32. Normals use(nx,nz,-ny), then Float32 without recomputation or renormalization. Ordered triangle values remain unchanged as UInt32. This is a rigid axis/unit conversion with positive determinant; source winding is retained. Source Float64 and converted Float32 payload hashes are explicit in selected.json. No node transforms exist in OBJ; no app registration, rescaling to another reference, repair, welding, smoothing, further reduction or mirroring is applied. Source reduction is inherited from the supplied IS-A99 release.

Both source-index and exact-coordinate-welded topology analyses find one closed connected component per surface, Euler characteristic2, zero boundaries/nonmanifold/inconsistent-winding edges. Original Float64 and converted Float32 triangles have zero zero-area or repeated-index faces. Position-only duplicate/shared triangle tests ignore normal and winding differences; both within-object duplicates and cross-object overlaps are zero. Oriented and unoriented position+normal duplicates/overlaps are also zero. These checks establish computational integrity only, without proving anatomical accuracy, absence of noncoincident spatial intersection, functional volume, or patent/connected duct lumens.

## Provenance, rights and teaching limits

Publisher: The Database Center for Life Science. The official description identifies an adult male anatomical reference, constructed from an MRI-based TARO framework with further anatomical illustration and editing, as described by Mitsuhashi et al., doi:10.1093/nar/gkn613. It is not presented as a raw unedited scan or an independent donor/patient comparison. The earlier paper establishes construction context, not current mesh counts. No source age, puberty stage, fertility, sperm output, hormone level or population normal is assigned.

The publisher's current licence page, dated27February2025 and checked24October2026, specifies CC BY4.0 and attribution to BodyParts3D/The Database Center for Life Science. Original OBJ headers carry historical CC BY-SA2.1Japan wording; preserve that text and distinguish it from the current publisher statement. Source publication/review is not Human Atlas derivative/content approval.

Only the two gross surfaces are selected. Capsule, lobules, seminiferous tubules, rete, epididymis, duct joins, vessel trees and cell populations are not segmented by these objects. Other available metadata/header matches, including epididymides, are discovery evidence only and are not imported or counted here. Separate teaching diagrams must stay generic and unregistered, without inferred source cell distributions, sperm counts, stage series, cycle calendars, age/puberty assignments, fertility or endocrine measurements.

## Reproduction and packaging

Run python audit.py from the packet or dist/sources/bp3d-testis. It uses literal selected-OBJ and current-table pins, parses original OBJ records, reconstructs original/converted payloads, audits source-index/source-coordinate/converted-coordinate topology, exact face duplicates/overlaps, aggregate exclusion and raw OLS labels without network. Large tables/tree and exact raw originals can be found through the versioned docs/source-archive/bp3d-testis fallback. See delivery-manifest.json for the exact split; do not deploy or retain the entire upstream ZIP. Root owns import, runtime source checks, app implementation and publication. This audit made no repository edits.

Primary sources: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html ; https://dbarchive.biosciencedbc.jp/en/bodyparts3d/desc.html ; https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html ; https://doi.org/10.1093/nar/gkn613 ; https://www.ebi.ac.uk/ols4/ ; https://humanatlas.io/3d-reference-library ; https://humanatlas.bihealth.org/mirror/ref-organ .
