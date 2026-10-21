# Bounded gallbladder/biliary audit — 21 October 2026

The pinned/current checked HRA tree b036a91aaf7234f462b1249d4a5f4fb0e982f412
has no gallbladder/bile/biliary/cystic paths. Reuse established BodyParts3D4.0
male IS-A99 archive (SHA40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e)
and exact retained source element/concept table (SHAff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761).

Five unique elements: gallbladder FMA7202/FJ2817; cystic duct FMA14539/FJ3080;
common hepatic duct FMA14668/FJ3079; right hepatic duct FMA14669/FJ3123;
left hepatic duct FMA14670/FJ3096. Generic bile duct FMA9706 and extrahepatic
bile duct FMA14678 aggregate the same four named duct elements. Do not import
them again as extra geometry. No separately named common bile duct row exists
in this retained mapping; do not silently rename the common hepatic source.

Total2585 positions/source normals and5112 triangles. Source normal indices equal
position indices. Preserve (x,z,-y)/1000 positions and (nx,nz,-ny) normals, Float32,
with every ordered triangle index. No repair, reordering or further decimation.
Boundary edges: gallbladder6,cystic46,common hepatic0,right hepatic0,left hepatic8.
No nonmanifold source-index edges, zero-area/repeated-index triangles, internal
oriented duplicates or exact pairwise oriented position+normal triangle overlap.
Zero-boundary meshes do not establish anatomical lumen patency, manifold tissue,
functional joins or measured volumes. Pairwise exact-triangle testing does not
establish absence of spatial intersections. Keep labels/extents source-qualified.

Only male geometry is supplied. No female substitute or mirroring. No wall,
mucosal cell, intrahepatic full tree, sphincter, measured flow, concentration,
contraction, physiological valve or guaranteed duodenal connection is supplied.
Original OBJ headers include historical CC BY-SA2.1Japan text. Current publisher
licence is CC BY4.0; preserve both records and correct DBCLS attribution. Upstream
publication does not approve Human Atlas. All scientific/device gates remain open.

Primary licence: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html
Download: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/download.html
