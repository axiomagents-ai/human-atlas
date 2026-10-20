# Selected right-thigh muscles — research edition 0.5.0

A bounded Phase 4 engineering milestone. This does not accept Phase 3 or any
other phase. Complete female skeletal coverage, complete selected-joint
ligament geometry, independent scientific review and browser/device acceptance
remain open. The separate knee working tree was left untouched. Its completed 0.4.1
checkpoint was merged into this release before publication.

## Scope and experience

`thigh.html` provides 14 individually selectable muscle/head entries and five
context bones on the right side of the BodyParts3D male reference. It includes
four classic quadriceps muscles, sartorius, five medial/proximal entries and
four posterior entries. The two biceps femoris heads are parts of one muscle;
14 entries is not a count of all muscles in the thigh. Adductor minimus,
iliopsoas, gluteal muscles and other regional structures are outside this packet.

The page has accessible list selection, search, group visibility, individual
hiding, focus/isolation, local bookmarks and URL state. Selecting a hidden
structure reveals it. Hiding the selected object or its group clears selection.
All-hidden states remain valid. Reset and ending isolation retain visibility.
Deep anterior hides rectus femoris and sartorius without moving any geometry.
Camera framing does not cut source meshes; Fit all exposes complete source bone
extents. Copied links retain selection and visibility, not camera orientation.

This page reuses the camera/loader/disposal methods of AtlasViewer through a
small subclass. It adds no state to whole-body routes and does not combine
different reference bodies. Its bookmarks have their own browser-local key.
Three.js is vendored; the page uses no external runtime services or AI.

## Source and scientific evidence

BodyParts3D release 4.0, official `isa_BP3D_4.0_obj_99.zip`, is the upstream
99%-polygon-reduction IS-A mesh distribution. The earlier PART-OF archive does
not contain the selected muscle objects. Do not fabricate geometry from names
that appear only in an ontology table. Exact archive hash, source OBJ hashes,
singleton concept mappings and retained source objects are in
`data/thigh-evidence.json`, `data/thigh.json` and `sources/bp3d-thigh/`.

The official licence page, updated 27 February 2025, states CC BY 4.0:
https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html

Required attribution: BodyParts3D, © The Database Center for Life Science
licensed under CC Attribution 4.0 International. Original OBJ headers retain
an older CC BY-SA 2.1 Japan notice; both observations are recorded.

Mitsuhashi et al., *BodyParts3D: 3D structure database for anatomical concepts*,
Nucleic Acids Research 37 (2009), D782–D785, DOI 10.1093/nar/gkn613, Construction
process section, describes the MRI foundation and supplemental anatomical
modelling. The app calls these reconstructions, not raw scans. Release 4.0
notes warn that the model is not a canonical representation of every common
anatomical feature. No claim of universal anatomy is made.

Short, original action notes were checked against OpenStax Anatomy and
Physiology 2e §11.6, thigh-muscle discussion/Figures 11.30–11.31. The posterior
joint-crossing distinction is supported by *Muscle Recruitment Pattern of the
Hamstring Muscles in Hip Extension and Knee Flexion Exercises* (2020),
PMC7126262, Introduction. Source links and claim locations are retained.
No textbook illustrations, research figures or verbatim passages are reproduced.
Search retrieval supplied the relevant primary-paper introduction; a later
direct page request returned a challenge and was not bypassed.

Teaching groups are editorial filters. Pectineus compartment classification
varies by convention; the interface calls this the medial/proximal group.
No fascia boundary is claimed. Muscle surfaces do not establish tendon
boundaries, precise footprints, fibre architecture, forces or mechanics.

The exact source ontology distinguishes muscle organs, zones of quadriceps and
biceps femoris muscle heads. The importer checks these separate classes;
quadriceps components are not incorrectly required to be whole muscle organs.
Each record exposes its source class alongside the teaching label.

Pinned archive SHA-256:
`40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e`.
The first resumed transfer was corrupt and rejected. The accepted transfer was
reassembled from verified HTTP byte ranges with exact Content-Range/length
checks; every archive entry passed ZIP CRC validation before import.

## Transformations and reproduction

The same existing male-reference conversion is used:
`(x,y,z) millimetres → (x,z,-y)/1000 metres`. Every source vertex and ordered
triangle remains, with Float32 coordinate encoding, computed shading normals,
new IDs and editorial colours. No source object is moved independently.
All five bone payloads must match their existing detailed-skeleton counterparts.

```sh
python scripts/prepare-thigh.py /absolute/isa-source-directory
python scripts/check-thigh-source.py /absolute/isa-source-directory
node scripts/check-thigh.mjs
python scripts/render-thigh.py
```

The importer only writes the new regional files. It does not overwrite prior
manifests. After updating the global asset manifest, refresh the coverage
snapshot with `node scripts/prepare-coverage-evidence.mjs` and run the original
`node scripts/check.mjs` as well as the new regional checker.

The source checker independently reparses every original OBJ, compares all
converted position bytes and ordered triangle indices, and verifies archive
and object hashes. The regional checker loads the actual GLB with vendored
Three.js, exercises visibility, isolation/reset and visible/hidden ray picking,
and tests URL state across every group subset and selection. CPU projections
support mesh inspection only. No DOM, browser, WebGL or device test is claimed.

## Next runnable work

The completed 0.4.1 knee module is retained. Complete the missing joint
requirement only with accessible,
licensed, source-identified tissue geometry. The separate thigh module can
gain selected same-reference vessels with their source extent and
branch coverage checked; no nerve or vessel should be inferred from a name
alone. All content and final rendered views still require qualified review.

## Recorded verification

The original-source check passed for 38,621 vertices and 61,986 ordered
triangles. The 19-object GLB is 1,685,948 bytes. Five bone payloads match
the earlier skeleton. Regional checks passed 320 selection/group URL cases,
304 actual mesh visibility checks and 38 actual-triangle/hidden picking checks,
including reset and isolation. Four CPU source projections were inspected.
The prior body, eye, molecular and skeletal integrity checks also passed.
These are not browser, device, performance or independent medical acceptance.

The final merged checks include the 0.4.1 knee source comparison and CPU viewer
checks. No concurrent uncommitted files were edited.


## Later checkpoint: 0.6.0

The same scene now includes 12 selected vessel objects, exact source geometry
and artery/vein presets. See `phase-4-vessels.md`. The original 14 muscle/head
entries and five bones retain identical payloads, identity and placement.
This does not accept any earlier phase or add complete neurovascular coverage.
