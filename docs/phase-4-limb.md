# Separate nerve and knee study — research edition 0.7.0

A source-aware draft milestone for Phases 3 and 4. No phase is accepted.

## Scope and decision

The retained BodyParts3D 4.0 IS-A table has 26 nerve-class objects, all in the
orbital region; it has no named lower-limb nerves. Its thigh page and 31
selections remain unchanged. The new `limb.html` uses a separate Open3DModel
reference, keeping all selected structures in that model's own source frame.

The 38 selections comprise 12 nerve/segment/branch entries, five bones, eight
muscle/head objects, four vessels, three ligament bodies, three cartilage
objects, two main meniscal objects and a knee capsule. Twelve nerve entries
is not twelve whole nerves or complete innervation coverage.

The source uses right-sided objects and normally mirrors them for bilateral
viewing. Human Atlas shows only the original right side. No sex equivalence,
population average, donor scan or registration onto earlier references is
asserted. No motion, conduction, muscle force or skin territory is simulated.

## Provider and rights

Primary source pages retrieved on 20 October 2026:

- https://anatomytool.org/content/open3dmodel-lower-limb-english-labels
- https://anatomytool.org/open3dmodel-about
- https://anatomytool.org/open3dmodel-create

The provider describes retopology and anatomical remodelling, including newly
modelled limb nerves and vessels. It lists source review contributors; these
are credited upstream roles, not appointed Human Atlas reviewers. The item
page also retains a to-be-reviewed status. The provider page labels this model
July 2025; the actual imported snapshot is identified by its byte hashes.

Model geometry derivatives, selected compressed geometry packets and editable
OBJ are CC BY-SA 4.0. Attribution and change notices are in
`dist/sources/open3d-limb/CREDIT.md`. Texture images, texture maps and the
upstream GPL viewer code are not shipped. Raw compressed geometry contains
mesh attributes but no images. Human Atlas uses its existing viewer code.

## Exact asset and transformations

Publisher archive: `lower-limb-glb.zip`, 5,980,787 bytes, SHA-256
`d989a6f076054ada639f597a0d21764e7e7b165a008f73493b5c803af826d7f0`.
The first response was truncated; a verified Content-Range/length completed
the file, and every ZIP member passed CRC. Inner GLB SHA-256:
`5ecb1ef4c07a2f6aa17021ee6f6d0bb0587595821467ec8c6a14f24ee1091173`.

The publisher's triangulated web export is used. Its existing Draco
quantization/optimization differs from the higher-resolution OBJ export;
no higher-resolution equivalence is asserted. Offline DracoPy 2.2.0 decodes
selected original primitives. Every decoded Float32 position/normal and
ordered triangle is copied exactly. Source nodes have no matrix/rotation/
scale/translation. glTF metre units and axes are retained. No object is moved,
mirrored, rescaled or registered. Source UVs/materials/images are omitted from
the runtime derivative; plain teaching colours are applied.

The package retains 38 exact compressed mesh packets and their original
primitive/node/mesh references. The editable untextured selected OBJ
round-trips to the same positions/triangles. Source object spelling is kept;
the display label corrects `cuteneous` to `cutaneous`. Stable editorial IDs
are not presented as ontology mappings. Full source/selection catalogues,
hashes and transformations are in the new evidence packet.

## Joint interpretation and withheld overlays

ACL, PCL and fibular collateral ligament are selected source ligament bodies.
The capsule stays continuous. The source explains that some named structures
are overlays on continuous parent tissue. Its medial-collateral label and
other capsule overlays are withheld pending interpretation. Separate meniscal
horn annotations are also withheld; the main named meniscal meshes remain
available. This improves accessible ligament coverage but is not a complete
accepted knee or proof of full attachment accuracy.

Reveal ligaments hides the femur and patella to expose the three bodies.
Knee overview preserves skeletal context; Joint surfaces shows cartilage and
main meniscal objects. Frame study uses knee-tissue bounds in knee presets;
Fit all exposes full supplied source extents. Hiding and selection never
translate any structure. Saved links retain study/selection/visibility, not
an arbitrary camera angle. Bookmarks are local to this browser.

## Evidence and validation

Brief original nerve context is checked against OpenStax A&P 2e §13.4;
selected knee names/context against §9.6. No textbook artwork, passage or
clinical instruction is reproduced. Other nerve descriptions identify exact
source objects rather than inventing innervation territories.

Kegoye et al., BMC Musculoskeletal Disorders 26, 422 (29 April 2025),
https://link.springer.com/article/10.1186/s12891-025-08641-9,
provides primary cadaveric evidence that sciatic exit/branching/termination
patterns vary. No study frequencies or universal branching rule are adopted;
the research does not validate this model or this app.

- Full original-source comparison: 112,130 positions, 112,130 normals and
  199,278 ordered triangles, including source node/mesh/packet identity.
- Editable OBJ round-trip, unique IDs/source payloads, links/licences and
  rejection of cross-reference selection IDs.
- 9,984 route combinations, 9,728 actual CPU mesh-visibility checks, 76 actual
  source-triangle/hidden-picking checks; isolation/reset and framing bounds.
- CPU projections inspected for nerves, selected skeletal/vessel context,
  ligament bodies and cartilage/meniscal objects. This is not browser QA.

Reproduce from the pinned archive with numpy and offline DracoPy 2.2.0:

```sh
python scripts/prepare-limb.py /absolute/source-directory
python scripts/check-limb-source.py /absolute/source-directory
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-limb.py
```

Scientific approval, MCL/overlay interpretation, complete promised joint
coverage and supported browser/Mac/iPad acceptance remain open. Next earliest
runnable milestone: the representative bone-to-tissue pathway in Phase 3.
