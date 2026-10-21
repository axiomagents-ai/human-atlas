# Stomach and upper-GI source study — 0.20.0

Partial Phase 5 implementation; no medical or whole-phase acceptance.

Checked pinned/current HRA tree b036a91aaf7234f462b1249d4a5f4fb0e982f412
contains no stomach/esophagus path. The bounded BodyParts3D 4.0 male IS-A99
alternative supplies FJ2564/FMA7148 stomach and FJ2563/FMA7131 esophagus. Exact
OBJ bytes match the pinned archive SHA40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e
and retained source concept/element table. Original OBJs, header metadata, hashes,
source audit, HRA availability record and credits are in dist/sources/bp3d-stomach.
Current publisher licence is CC BY4.0; original headers retain historical
CC BY-SA2.1 Japan wording. Both records are explicit; upstream is not app approval.

All 1237 source positions and normals retain their order: positions (x,z,-y)/1000
from millimetres to metres, normals (nx,nz,-ny), then Float32. All 2388 ordered
triangle indices retain values as UInt32. Source normal indices equal vertex
indices; normals are not recomputed. No extra decimation, clipping, repair,
mirroring, welding or registration. Teaching materials replace original material.
Runtime GLB60424bytes, SHA d59073e725fea1e04d76f15c90c9640c12d11f3a6200e286a5e72db35ad0383c.
All 27 prior GLBs remain unchanged. Two offline source projections were inspected.

Female geometry is unavailable: no substitution or mirrored counterpart. Neither
surface identifies gastric subregions, wall layers, sphincters, glands, cells,
vascular or functional lumen/junction. Stomach22/esophagus72 source-index boundary
edges remain open. Source-header volume values stay raw metadata, not measured
anatomy. No luminal continuity, motility or quantitative digestion is inferred.

Original twelve-target teaching map distinguishes lumen, pit, fundic/body gland,
surface mucous cells, mucus/bicarbonate context, neck cells, parietal/chief cells,
pepsinogen versus active pepsin, lamina propria, renewal and a separate regional
pyloric/antral G-cell endocrine inset. Exocrine products go toward gastric lumen;
gastrin toward blood. No universal gland layout, fixed cell proportions, calibrated
mucus/pH, activation/secretion/emptying or turnover simulation. Primary university/
NIDDK references are linked. No external art/micrograph or passage copied.

Independent OBJ/runtime comparison checks every converted payload, original
source normals and ordered index. Actual Three.js CPU checks: 55 routes, two
source selections, unavailable-reference rejection, four mesh-visibility cases,
four visible/hidden ray picks and six frames. Supported Chrome preview verified
all twelve diagram targets, list/SVG keyboard, source detail, female gap,
hide/restore, bookmark/reload, clipboard and five-step lesson/correction context.
Screenshot: docs/qa/stomach-concept-browser.jpg. WebGL could not initialize;
these are DOM/SVG/fallback checks only. Actual 3D, Mac/iPad/Safari, accessibility,
learner and independent scientific acceptance remain open. All reviewers null.

Five study steps/four draft questions bring totals to eleven tours, 54 steps,
40 questions and 1127 local contexts across 23 modules. G30/A28 remain open.
Next bounded work: gallbladder/biliary source audit, no invented ducts or joins.
