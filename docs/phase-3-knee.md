# Partial regional knee — research edition 0.4.1

A runnable, partial Phase 3 milestone, not completion/acceptance of the selected
joint requirement. Earlier female coverage, expert and device gates stay open.

## Source and rights

Kristen Browne; Heidi Schlehlein (2022), *3D Reference Organ for Knee, Female,
Left v1.1*, 6 May 2022, HuBMAP / NLM Visible Human Female, CC BY 4.0.
https://doi.org/10.48539/HBM445.ZKHR.632

Repository `hubmapconsortium/ccf-releases`, pinned commit
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, container release `v1.3`.
Metadata calls the organ `v1.1` and links 3D Data to an earlier release `v1.2`.
Those labels are not conflated. Our exact `v1.3/models/VH_F_Knee_L.glb` hash is
`7cf9a73e1332ba674d92577b50ace274a774c3044d990463dc37338bc119125f`.
Original GLB, markdown and ASCT+B CSV are retained in `dist/sources/hra-knee/`;
all input hashes/URLs are in `dist/data/knee-evidence.json`. The CSV is Knee v1.1,
DOI https://doi.org/10.48539/HBM433.MCBL.623. Vocabulary occurrence does not
establish mesh availability. David Rowe is an upstream organ reviewer, not an
app reviewer; nobody has been contacted or appointed for Human Atlas approval.

## Coverage

| Selections | Interpretation |
| --- | --- |
| Femur, tibia, fibula | Regional source objects, not complete whole-body selections. |
| Patella | Source bone object; separate patellar cartilage absent. |
| Femoral cartilage | Only the supplied surface, not all knee cartilage or a validated thickness/solid model. |
| Menisci | One grouped object; medial/lateral segments cannot be selected independently. |
| Anterior/posterior cruciate entheses | Two source-named patches, with blank ontology/label fields; not ACL/PCL ligament bodies. |

Twelve additional overlapping surface/condylar/landmark annotations are withheld
and individually listed in the evidence packet. No extra tissues or landmark
pins are inferred from them. Missing: complete ACL/PCL/MCL/LCL, tibial/patellar
cartilage, independent meniscus labels, capsule, tendons, muscles, nerves and
vessels. Sparse surface detail is a source resolution/representation limit.
Watertightness and physical thickness are not established. Whole-body coverage
remains 11/50 female entries; no unregistered donor sources are overlaid.

## Processing and UI

All 8,662 selected float32 positions/normals and 16,900 ordered triangles are
retained exactly. The final GLB is 417,556 bytes, SHA-256
`c67fd3a5dccf328a3c75989898372c72ebcd909b5321bee44d64dfe20fe025c0`.
Indices are encoded uint32. IDs, packaging and materials change. No node
transforms occur in the source; its glTF metre/Y-up frame is retained unchanged.
The viewer recentres the entire scene for display only. No smoothing, resampling,
reflection, per-object displacement, completed tissue, motion or registration
onto the whole-body/BMFToolkit/BodyParts3D scenes is added. Upstream reconstruction
details beyond HRA's supplied asset/metadata are not established here.

Four visibility groups expose bones, cartilage, menisci and optional attachment
annotations. Colours are editorial categories, not measured material properties.
Selection reveals its group; hiding the selected group clears selection. All-hidden
URLs are valid. Reset, isolation and picking respect visibility. Initial framing
looks closely at the knee; Fit all shows the supplied extent. Camera cropping is
not a mesh cut. Labels say source-frame front/back rather than reviewed patient
orientation. No pivot, flexion range, mechanics, deformation or injury simulation.

## Authority checks — 20 October 2026

- AAOS OrthoInfo, *Anterior Cruciate Ligament (ACL) Injuries*, Anatomy of the Knee:
  https://www.orthoinfo.org/diseases--conditions/anterior-cruciate-ligament-acl-injuries/
  Checked patella position and articular cartilage versus menisci/ligaments.
- AAOS OrthoInfo, *Meniscus Tears*, Anatomy:
  https://www.orthoinfo.org/diseases--conditions/meniscus-tears/
  Checked two fibrocartilaginous menisci between femur/tibia; no source-specific
  segment labels are inferred. No diagnostic/treatment advice or images copied.
- Exact HRA GLB identity/metadata, not ASCT+B vocabulary alone, establishes the
  geometry actually supplied. Patch interpretations remain explicit draft data.

## Concrete asset blocker

Open Knee(s), https://simtk.org/projects/openknee, models DOI
https://doi.org/10.18735/b0zv-n395. Primary project states CC BY 4.0. Chokhandre et
al., published 14 September 2022, Ann Biomed Eng 51 (2023),
https://doi.org/10.1007/s10439-022-03074-0, describes 16 tissue geometries. It also
documents segmentation, smoothing, reconstruction and resampling. Future use
must record these transformations and specimen identity, not call it raw MRI.

On 20 October 2026 the public study/directory listing was readable, but its
standard download route led to a SimTK login (tested on the licence file).
No configured credentials exist; no login or mesh download was attempted and
no restriction bypassed. No Open Knee(s) geometry is shipped. Do not retry
without authorized access or a newly public primary distribution, create an
account, or contact authors. The earlier Denver access blocker is unchanged.

Kneeview, https://knee.view.upf.edu/, currently describes 81 bone STL geometries;
soft-tissue structured meshes are future work. It does not supply verified
complete ligaments for this milestone. Its Zenodo record also returned rate
limiting; no assets imported. Do not repeat research of these bone-only assets.

## Reproduce and evidence

```sh
python scripts/prepare-knee.py /absolute/checkout/dist/sources/hra-knee
node scripts/check-knee-source.mjs
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-knee.py
```

Importer requires numpy and preserves earlier manifests/assets. The independent
source checker does not call it: every selected position, normal and ordered
triangle is compared to the retained original. Route tests cover 128 selection/
visibility combinations, all-hidden state, group hiding/reveal and cross-scene
rejection. CPU tests load the actual GLB with vendored Three.js: 128 visibility
checks, 16 actual-triangle/hidden ray-picking cases, reset and isolation.
No DOM, canvas, WebGL, preview server or browser is used. Three CPU projection
panels were inspected, not mistaken for browser/device QA or medical approval.

G12 and A08 remain open. Next unfinished joint requirement: lawfully accessible
complete ligament surfaces followed by independent scientific and browser/device
review. Independent bounded Phase 4 draft work may proceed with this earlier
blocker documented. No phase is accepted.
