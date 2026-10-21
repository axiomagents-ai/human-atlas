# Bounded lymph-node source audit

Pinned ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412. Current main matches that commit. v1.3 tree contains both NIH female/male lymph-node GLBs and metadata, plus both thymus files; lymph-node chosen, thymus deferred. Inputs and availability records pin original file bytes/URLs and retained tree. Linked organ metadata v1.2, 6 May 2022, CC BY4.0.

## Provenance and scope

These are NIH/Ce3D-derived lymph-node exports, not Visible Human specimens. Metadata cites Li/Germain/Gerner 2017 Ce3D research and acknowledges cross-species size/cellular-composition differences. The primary paper uses mice. Female/male export names and #VHFemaleOrgans/#VHMaleOrgans do not establish human donor sex, age or experimental-specimen identity. No normal sex comparison or registration to other atlas modules is justified. See species-provenance.json.

## Exact inventory

Seven meshes per reference: afferent lymphatic vessel, capsule, follicle aggregate, efferent lymphatic vessel, medulla, T-cell domain/paracortex and a conflicting vascular aggregate. Source node4 raw name Yao_efferent_lymph_node differs in wording from its efferent-vessel label/ontology. Preserve both, rather than treating it as a separate node. Follicles are a single supplied aggregate, not individually assigned follicles or cells.

Node7 Yao_blood_vasculature conflicts with label Lymph vasculature and UBERON:0004536 (preferred lymph vasculature). Keep its identity uncertain. Do not resolve it to blood or lymph vessels from shape; keep outside default views, no role correspondence or mechanism assigned. All seven ontology terms nonobsolete, exact representation_of URIs agree with ontology IDs.

Female: 125312 vertices/normals, 254663 ordered triangles. Male:127218 vertices/normals,254663 ordered triangles. Combined252530 positions/normals,509326triangles. No node transforms/images/textures. Male COLOR_0 present on all primitives; female POSITION/NORMAL only. Preserve original GLBs and full attribute metadata; runtime may omit colour for teaching material. No smoothing/repair/welding or coordinate changes.

Female node5 medulla has118 nonmanifold source-index edges and72boundary edges; node7 aggregate636nonmanifold and296boundary. Male counterparts0nonmanifold,362/1379boundary. Both references node1 has4boundary,node2 has48;nodes3/4/6 have0boundary. Counts do not establish closure, anatomical lumen patency or measured volume. No exact position+normal triangle duplicates, degenerate faces, or intra-reference oriented triangle overlaps.

## Cross-reference comparison

Corresponding node payloads are not byte-identical. Follicle node3 and T-domain node6 retain identical index streams, but position/normal streams differ. Every node pair has zero exact oriented position+normal triangle overlap in original coordinates; references occupy different original frames. This does not establish independent donors, sex differences or geometric registration. No transforms were applied to seek a correspondence.

## Reproduction

audit.py decodes source positions/normals/indices respecting stride and measures source-index topology and oriented PN triangles. extra-audit.py compares reference payloads and caches primary OLS term responses. Inputs.json pins originals/metadata; raw ontology responses and ontology-check.json preserve exact lookup evidence. All app scientific and actual browser/device acceptance remains open.
