# Female skeletal candidate inventory

Audit date: 2026-10-26. Current source: HRA united-female v1.10. Original GLB SHA256 `95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422`. Exact retained JSON-chunk SHA256 `452bfabd8a5b3481b792fc3d3e07f4ab6ab1fd315f5cbb9d2368e8b5c46c3d08`.

All 1,160 source nodes and 956 meshes were scanned by source name/label/identifier fields. Full raw source fields, hierarchy and accessor-derived primitive counts are in `archive/full-assembly-catalogue.json`. All 133 mesh-bearing nodes under skeletal root1003 and lower-limb root1099 are separately inventoried in `archive/skeletal-subtrees.json`. Groups have no meshes and do not add whole bones.

The 50-row mapping has **11 existing scenes, 7 qualified candidate rows, 32 rows with no named candidate**. Qualified rows are sternum and bilateral femur/tibia/fibula: the latter are knee-regional evidence, never accepted as complete long bones. Current candidates do not alter the pinned **11/50 female overview** or its geometry. All 51 runtime GLBs matched their declared baseline SHA256s.

Current iliac compact/trabecular tissues are excluded related evidence for hip rows. They are not complete hip bones; named current ischium/pubis objects were not established. The older retained mappings used ilium+ischium+pubis components. This metadata comparison does not establish old/new geometry equality.

Current source has 25 source-named vertebrae: seven cervical, twelve thoracic, six lumbar. Node1037 (named lumbar6) has source label and ontologyid `-`; its identity and numbering remain unresolved. The 24 intervertebral disks and 24 nucleus-pulposus components are not vertebrae. The coccyx is a named object outside these 50 rows.

Sternum node1004 retains unresolved whole-bone completeness. Manubrium node1005 retains `UBERON:2001553` and the existing teleost-ontology conflict from `dist/sources/hra-sternum`. Separate aggregate/part objects and knee surfaces are never summed as independent whole bones.

The full metadata search identified no additional semantically named skull, rib, shoulder, upper-limb, hand or foot bone object elsewhere in this assembly. This bounded result makes no universal absence claim and does not classify identityless geometry. Source side is only repeated as supplied in names/labels, with no geometric inference.

Reproduce: `python audit.py --repo /absolute/path/to/human-atlas --out /absolute/path/outside/repository`. The default verifies every gzip part and streams the full original GLB hash plus exact JSON-chunk correspondence; it writes metadata only. `--skip-original-stream` is explicit and recorded in the receipt.

For replay after the project release/provenance changes, add `--retained-inputs /absolute/path/to/archive/retained-inputs`. This pins the older register/script/manifest inputs while reading the unchanged current source JSON and runtime GLBs from `--repo`. No older full-original assembly GLB or source arrays are retained in the audited inputs; the old/new comparison is metadata only.
