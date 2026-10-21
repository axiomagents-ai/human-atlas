# Pinned pancreas source audit — 21 October 2026

Read-only primary source audit. No checkout/Sites edits or medical approval.
Repository: hubmapconsortium/ccf-releases at
b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container.

Both female and male exports exist. Each contains five source mesh objects:
head, neck, body, tail and uncinate process. There is no sixth whole-pancreas
mesh. The root is a non-mesh group with the five children. The current HRA portal
reports six structures per reference in its newer release; do not substitute that
count for this pinned export or infer missing male coverage.

## Primary originals and licence

- VH_F_Pancreas.glb: 216380 bytes,
  SHA256 7aed6a1c35d5bd8514a8b6c77a8b57f02ffd61ba555e83405d037b8ee4e3d2f3
- VH_M_Pancreas.glb: 265276 bytes,
  SHA256 ff05d94c539ec8f6ea4620d2a0128ce9911a2c3674330c8eafdb0c96b9999ea3
- pancreas-female.md: 1776 bytes,
  SHA256 b6adde0ce3677384964589b3ef0c522557b30a17f7289eccce2e22de55ce3d9c
- pancreas-male.md: 1766 bytes,
  SHA256 00a8c348415bf1edb07792889ba965ce4737f96b6ebde9cb5c65b9c8bfb03ca1

Exact immutable URLs are in inputs.json. Organ metadata: v1.1, 6 May 2022,
Creative Commons Attribution 4.0 International. Creators Kristen Browne and
Heidi Schlehlein. Upstream reviewer Martha Campbell-Thompson is attribution,
not an appointed Human Atlas reviewer or app approval. Female DOI
https://doi.org/10.48539/HBM338.VKSF.574 ; male DOI
https://doi.org/10.48539/HBM992.BMVW.775 . Metadata 3D-data links point to the
v1.2 container while these audited bytes come from the pinned v1.3 container.
Keep both exact source fields and do not silently relabel the organ as v1.3.

## Geometry and identity

| Reference | Meshes | Positions / normals each | Ordered triangles |
|---|---:|---:|---:|
| Female | 5 | 5941 | 11480 |
| Male | 5 | 7305 | 14170 |
| Total | 10 | 13246 | 25650 |

Female nodes: 1 tail, 2 body, 3 uncinate, 4 head, 5 neck.
Male nodes: 1 body, 2 tail, 3 head, 4 neck, 5 uncinate.
Each has one primitive, TRIANGLES mode, UInt16 source indices and Float32
POSITION/NORMAL. Position/normal buffer view byteStride is 12. No sparse or
normalized accessors, transforms, compression, textures, images or extensions.
One source material is used per file. Extras currentUVSet mentions map1 but no
UV accessor is present. Retain exact positions/normals/ordered triangles; do not
recompute normals, weld, close, smooth, rescale, mirror, register or move parts.

All five labels and ontology identities are supplied in both references:
UBERON:0001069 head, FMA:14517 neck, UBERON:0001150 body,
UBERON:0001151 tail, UBERON:0010373 uncinate process. No placeholders were found.
Primary OLS queries resolve all five as non-obsolete with matching labels.
For FMA14517 the canonical lookup IRI is
http://purl.org/sig/ont/fma/fma14517 ; source representation_of retains its
original http://purl.obolibrary.org/obo/FMA_14517 form. Do not overwrite the raw
source field with the lookup namespace. Cached primary responses and hashes
are in ontology/ and ontology-check.json. Terminology resolution does not
independently validate geometry or anatomical placement.

## Topology limits

Every mesh has source-index boundary edges. Counts:

| Reference | Node1 | Node2 | Node3 | Node4 | Node5 |
|---|---:|---:|---:|---:|---:|
| Female boundary edges | 40 | 90 | 58 | 118 | 94 |
| Male boundary edges | 108 | 52 | 112 | 112 | 56 |

Male head node3 also has 12 source-index edges incident to more than two
triangles, with maximum incidence4. All other source-index edge incidences are
at most2. No repeated-index or exact-zero-area triangles, and no repeated
oriented position+normal triangles within any mesh, were detected. No pairwise
exact oriented position+normal triangle overlap exists among the five objects
within either file. These limited tests do not establish absence of spatial
intersection, geometric manifoldness after positional welding, self-intersection,
closed volume or anatomical correctness. Do not repair or conceal the male
head topology. Source surfaces are not measured closed tissue compartments.

## Safe implementation scope

Retain all ten source meshes as distinct region selections in two separate
reference frames. Use original node/mesh identifiers and exact extras. Unique
concept matches may transfer selection, without implying coordinate registration
or biological comparison. All five may display as teaching-coloured adjacent
surface patches; hiding/isolation must not add caps, create a cut surface or
simulate a duct lumen. Preserve every original and source hierarchy.

No pancreatic duct, accessory duct, bile duct, duodenum, vessels, gallbladder,
acini, islets, endocrine/exocrine cells, secretory granules, registered histology,
flow, secretion rate, physiology animation or clinical measurements occur in
these GLBs. The uncinate/head labels are surface identities, not a full
histological or developmental boundary. Organ parts cannot be used as islet
locations or secretion maps. An original cellular teaching diagram must be a
clearly separate representation, supported by its own sources.

The pinned repository separately contains pancreas acinus, intercalated-duct
and islet FTU artwork/metadata. This audit did not download or reuse that art;
its existence does not establish registration to either organ model.

Reproduction: python audit.py decodes both retained originals independently
and rewrites audit.json with hierarchy/extras, accessor metadata, per-object
hashes, bounds, topology diagnostics and exact pairwise overlap results.
python check-ontology.py downloads the five primary OLS responses; retained
responses allow inspection without another network request.
