# HRA uterus and bilateral uterine-tube source audit · 2026-10-23

This is a bounded audit of canonical HRA v2.0 catalogue metadata linking v1.2-container GLBs, all described as modelv1.1 dated6May2022, CC BY4.0. Pinned ccf-releases commit b036a91aaf7234f462b1249d4a5f4fb0e982f412 remains current main; official CDN bytes match all three pinned files. Current HRA portal lists newer release counts20uterus/5per tube; those are not imported or equated with the actual10/4/4 objects here.

## Actual coverage

18source objects;38,458positions/normals;73,235orderedtriangles. Uterus10:20,151v/37,184tri; lefttube4:9,282v/18,281tri; righttube4:9,025v/17,770tri. All triangle primitives and provided source normals are finite, with indices inrange. Uterus includes COLOR_0; tube sources have POSITION/NORMAL only. UInt16 indices are audited as ordered UInt32 values for app comparison; no geometry transformation is needed.

The uterus file contains source-labelled abdominalostium,body,fundus,lowersegment,anteriorwall,posteriorwall,cervix,internalos,externalos and one unnamed/ontology-missing cornua object. Each tube supplies ampulla,isthmus,fimbria,infundibulum. No ovary, vagina, ligament, vessel, endometrium/myometrium/perimetrium layer or cellular geometry is supplied by this selected set. No intramural tube subdivision or complete reproductive-system coverage is claimed.

## Provenance conflict and identities

The uterus title,file and mesh extras identify female-reference anatomy, but its v2.0 description states Visible Human Male. This unresolved contradiction must be visible and retained; do not claim a verified female donor, pregnancy state, cycle, menopause or sex comparison. Both tube descriptions say Visible Human Female. Newer general provider descriptions do not silently repair the pinned metadata. Upstream reviewer names are not app approval.

17identified mesh-label/ontology pairs match17nonobsolete OLS FMA/UBERON preferred labels. All17 representation_of fields encode the same source ontology ID. FMA source IRIs and OLS canonical IRIs have different standard encodings; raw fields remain unchanged. Uterus node4 VH_F_cornua has label/ontologyid/representation_of all"-"; preserve it as an unidentified source-named object, not a validated anatomical cornual label. Tube original node names spell"fibria"; source labels/IDs identify fimbria and original names remain intact. Generic abdominalostium has no supplied left/right identity.

## Frames, topology and use limits

All21nodes have no transforms. All18 meshes state source_spatial_entity=#VHFemaleOrgans. Three files retain their original coordinates, axes and default glTFmetre units. They can be displayed together as an unmodified source-coordinate assembly without an app registration or lumen-joining claim. They are not aligned to the app's other organ/skeleton references. Tube file names, labels and IDs agree on side. Uterus-side metadata is unspecified, including objects spanning bilateral positions.

Source-index boundaries:uterus3006,left283,right280(total3569), nonmanifold0. Analysis-only exact-position welding leavesuterus1100,left283,right280(total1663), nonmanifold0. Anterior/posterior walls contain954/952index seam boundaries that become0 under analysis-only welding. No welding/repair is applied. Zero repeated-index or zero-area triangles, no duplicate-oriented-position/normal triangles and no exact cross-object orientedPN overlaps. Open surfaces and zero-welded-boundary walls do not establish valid solids,tissue volumes,anatomical relationships or patent cervical/tubal lumens. Intended surface placement and source labels, including generic abdominalostium/lowersegment, need independent interpretation.

No app movement,registration,mirroring,decimation,rescaling or biological simulation is authorized by the audit. Separate tissue concepts must be original,unregistered and explicit about absent microscopy. No cycle,pregnancy,transport,fertility or clinical inference.

## Packet

selected.json/source-primitives.json preserve file,node,mesh,parent,rawextras,sourceattributeIDs,originalnames and all payload/topology hashes. source-hierarchy.json preserves all root/child relationships. inputs.json pins rawfiles,metadata and exactdownload URLs. audit.py reproduces geometry audit using rawfiles inthis directory, or docs/source-archive/hra-uterus fallback when copied under dist/sources/hra-uterus. ontology-check.json and ontology/ retain raw OLS responses. byte-identity-check.json records canonicalCDN and v1.3Gitblob matches. provenance.json records conflicts and limits. No repository files edited by this research task.

## Additional position-only audit ·24October2026

The source-byte checker scripts/check-uterus-source.py additionally compares exact triangle vertex positions without normals or winding. It finds234 position-shared triangles between source nodes6/7 (posterior/anterior walls), plus one duplicate position triangle inside node7. Earlier zero exact oriented position-normal overlap counts use a stricter key and remain true. Both source geometries are preserved; the app shows them as exclusive wall alternatives. These exact-duplicate checks do not constitute a general surface-intersection or independent anatomical-validity test. Reproduce through the root source checker; results retained in data/uterus-source-check.json.
