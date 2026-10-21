# Pinned small-intestine asset audit

Pinned upstream: hubmapconsortium/ccf-releases @ b036a91aaf7234f462b1249d4a5f4fb0e982f412, v1.3 container. Exact original GLBs/metadata and hashes are in inputs.json. Both organ metadata records identify v1.1, 6 May 2022; Kristen Browne and Heidi Schlehlein, CC BY4.0. Original metadata retains upstream reviewer Mark Arends; this is not Human Atlas approval.

## Supplied objects

Female: 9 mesh objects / 11 nodes, 22,225 positions and matching normals, 43,752 triangles.
Male: 10 mesh objects / 12 nodes, 16,998 positions and matching normals, 33,524 triangles.
Total: 19 objects, 39,223 positions/normals, 77,276 ordered triangles.

Female node2 superior duodenum,3 duodenal ampulla,4 descending duodenum,5 sphincter of hepatopancreatic ampulla,6 ascending duodenum,7 horizontal duodenum,8 jejunum,9 ileum,10 distal ileum.
Male node1 ileum,2 distal ileum,3 jejunum,5 ascending duodenum,6 descending duodenum,7 horizontal duodenum,8 superior duodenum,9 duodenal ampulla,10 sphincter of hepatopancreatic ampulla,11 duodenal papilla.
Female node1 and male node4 are meshless duodenum grouping nodes, not selectable whole-duodenum meshes. Source parentage retains superior→ampulla and ileum→distal-ileum relationships. Parentage does not establish a shared lumen or seamless union.

## Source caveats

1. Both superior-duodenum objects (female2/male8) have label 'superior part of duodenum' and representation_of FMA_14926 but ontologyid FMA:7206. FMA:7206 is duodenum; FMA:14926 is superior part of duodenum. Preserve raw fields, qualify identity, do not silently repair or equate entire duodenum with this one region. Primary IFAA pages independently establish the distinction:
https://ifaa.unifr.ch/Public/EntryPage/TA98%20Tree/Entity%20TA98%20EN/05.6.02.001%20Entity%20TA98%20EN.htm
https://ifaa.unifr.ch/Public/EntryPage/TA98%20Tree/Entity%20TA98%20EN/05.6.02.002%20Entity%20TA98%20EN.htm
Upstream ASCT+B correction discussion also notes this distinction, but is a different table and does not repair pinned mesh extras: https://github.com/hubmapconsortium/ccf-validation-tools/discussions/209

2. Male11 is named VH_M_papilla_of_santorini but the supplied label and ontology are generic duodenal papilla / UBERON:0004914. Keep generic qualified display; do not infer minor papilla identity or a continuous accessory duct. Female supplies no corresponding mesh. Do not claim sex-specific absence; export coverage differs.

3. Metadata describes a centerline, 1cm/5cm marks and donor-model total lengths (200cm female /285cm male). None of the supplied GLB nodes/meshes is a centerline, measurement mark or jejunoileal-junction marker. Do not invent ruler controls or measured length claims. The metadata-reported lengths are donor-model values, not normal sex-specific bowel length.

4. Source spellings VH_F_jejenum, VH_M_duodenum_horizonal and VH_F_sphincter_of_heptopancreatic_ampulla are retained verbatim as source names; human-readable labels may follow supplied extras without changing raw provenance.

## Geometry integrity

No node matrix/translation/rotation/scale, extensions, images or textures. Attribute accessors use interleaved byteStride; decode accordingly. All objects have one triangle primitive, Float32 positions/normals; UInt16 source indices can be retained in value/order as UInt32 runtime indices. Source frames are independent, not registered to prior pancreatic or whole-body assets.

All female objects and male nodes1,2,3,5,6,7,8,9 have source-index boundary edges. Male10/11 have no source-index boundary edges, but that alone does not validate anatomical wall thickness, lumen continuity, measured volume or an exact manifold in welded-coordinate space. No object has source-index edge incidence above two. No repeated-index/zero-area triangles or exact oriented position+normal duplicate triangles were found. No pairwise exact oriented position+normal triangle overlap was found. These tests do not rule out geometric contact, approximate overlap, nonidentical crossing surfaces or the need for expert interpretation. Preserve the payload without repair.

No microscopic villi, brush-border cells, vessels, lacteals, transporters, bowel-wall layers or dynamic motility are supplied. Teaching diagrams must stay separately identified. No lumen centerline or quantitative nutrient-absorption relationship can be recovered from these external region surfaces alone.

## Ontology evidence

All eleven checked CURIEs resolve to one nonobsolete EBI OLS term. Cached raw API responses, request URLs, response SHA256 and labels are retained in ontology/ and ontology-check.json. FMA uses its canonical legacy lookup IRI; lookup does not replace raw source representation_of fields. Both mismatching superior IDs stay qualified.

## Import recommendation

Use a bounded separate-reference explorer retaining all19 objects. Group duodenal mesh regions, jejunal/ileal regions and small source-labelled outlet landmarks. Default external-overview visibility can hide both small outlet landmarks and reveal them with a named source-landmark control, preserving hierarchy/coordinates. All selected source regions may remain visible if clearer; source surfaces and source landmarks must not be described as internal function measured from this geometry. Test actual framing and picking for the tiny papilla and sphincter before claiming usability. Flag two superior identities and the male-only papilla; cross-reference switching must not substitute a female object for male papilla. No whole-organ transforms except display recentering, no joins/repairs, no anatomy cloning or sex mirroring. Prior23 runtime GLBs should remain hash-identical.
