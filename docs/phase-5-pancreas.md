# Pancreas source regions and secretion concepts — 0.17.0

Partial Phase 5 implementation; no medical or whole-phase acceptance.

The pinned HuBMAP CCF release b036a91aaf7234f462b1249d4a5f4fb0e982f412
supplies five regions per reference: head, neck, body, tail and uncinate process.
Original GLBs, metadata, hierarchy, provenance, ontology checks and credits are
retained under dist/sources/hra-pancreas. Female and male stay separate, with
original hierarchy, coordinates, positions, normals and ordered triangles.
Runtime indices use UInt32. Display recentering is reversible and not registration.
All 13,246 positions/normals and 25,650 triangles compare exactly; all 21 prior
runtime GLBs retain their hashes. Every source region has boundary edges.
Male head has 12 source-index edges with incidence above two (maximum four).
No smoothing, closing, repair, measured volume or manifold claim is made.

The source has no ducts, vessels, acini, islets or cells. The original 12-target
relationship map is an explicitly separate teaching representation, with acinar
and duct contributions to digestive secretion and islet hormones to blood.
It does not imply a fixed alpha/beta arrangement, anatomical islet capsule,
cell proportion, rate, activation sequence or microscopic organ registration.
Primary Columbia/Duke/Leeds histology and NIDDK sources are linked per concept;
source conflicts excluded from the teaching claims are recorded in the audit.

Source checks decode originals independently. CPU tests use actual Three.js
meshes, visibility, ray picking and framing: 122 routes, 10 reference transfers,
20 mesh visibility cases, 20 visible/hidden ray picks and 18 frames. Four offline
source projections were inspected. Supported Chrome preview checks passed all
12 SVG targets, keyboard navigation, detail, reference transfer, hide/restore,
saved/reloaded view, clipboard and lesson/correction context. The screenshot is
in docs/qa/pancreas-concept-browser.jpg. WebGL could not initialize; this is DOM,
SVG and fallback evidence only. Mac/iPad, Safari, accessibility, learner and
independent scientific acceptance remain open. All reviewers remain null.

The lesson adds five steps and four draft questions. Totals: eight tours,
39 steps, 28 draft questions, 1038 local correction contexts across 20 modules.
Correction packets remain local and unsubmitted. G27/A25 records remaining
review. Next runnable work is a bounded small-intestine/digestive-tract audit.
