# Phase 1 coverage navigation — research edition 0.3.1

## Problem and scope

The previous body list filtered out entries with no mapped geometry in the
active reference. A female-reference search for a humerus or femur therefore
returned no result without explaining the source limitation. Switching male /
female also discarded the selected entry. This could make a dataset gap look
like a search failure, and made reference comparison unnecessarily difficult.

The next runnable Phase 1 milestone fixes that navigation. It adds no anatomy,
changes no meshes and does not accept Phase 1. The female whole-body scene
still maps 11 of the 50 candidate entries. Those entries include skin and bone
groups; they are not an individual-bone count.

## Implemented

- All 50 curriculum entries can be searched in either whole-body reference.
  Unavailable ones say “Not modelled here”; a coverage filter can restrict the
  list to mapped geometry.
- Missing entries open an explicit coverage page. They can be bookmarked and
  linked using their existing stable ID. The scene shows its normal reference
  context with no selected bone and no focus/isolation action for absent data.
- Switching whole-body reference preserves the selected name and canonical
  layer. Each switch loads that reference's own asset. There is no registration,
  rescaling, substituted geometry or invented spatial correspondence.
- Gap pages link to the male reference. The six currently missing female
  femur/tibia/fibula entries also link directly to the same named, same-side
  BMFToolkit bone. Ten curated named-bone correspondences are retained in the
  mapping, including hip bones and patellae that already exist in HRA. Sacrum is
  deliberately not equated to BMFToolkit's sacrum source group.
- The coverage table opens its female entries and gaps directly. Source identity,
  constructed symmetry and the lack of registration stay visible in the app.

## Scientific evidence and limits

`dist/data/coverage-evidence.json` records exact input hashes, coverage IDs,
reference-link meaning and sources. Coverage flags are checked against actual
GLB node identifiers, rather than inferred from the external provider's current
library. HRA's current portal describes separately versioned reference organs;
its newer release is not silently substituted for the pinned v1.3 scene.

On 20 October 2026, OpenStax Anatomy and Physiology 2e sections 1.6, 8.3 and 8.4
were retrieved to check body-relative directions and the named lower-limb bone
distinctions. Existing HRA and BMFToolkit source packets and transformations are
retained. No source text or artwork is copied into this increment. Metadata
matching is an engineering check, not independent approval of geometry or side.

## Validation and acceptance

`node scripts/check.mjs` passes route round trips for every candidate in both
reference bodies, canonical layers, null model selection for unavailable
geometry, actual mesh/availability correspondence, rejection of cross-scene IDs,
same-side regional links and evidence hashes. Existing mesh, landmark,
microscopy and molecular checks still pass. `git diff --check` passes.

The saved continuation instructions require the supported control-browser skill
for browser QA. It is unavailable in this run, so no browser server or alternative
browser automation was started. Layout, keyboard interactions, Safari, iPad and
final rendered reference transitions remain unverified. G06/G07 and the new
G10 reference-navigation review remain open, with no named reviewer or approval.

## Next runnable requirement

Phase 1 still needs complete lawful female whole-body coverage and qualified
acceptance. Phase 2 still needs scientific and supported browser/device review.
While those external gates are open, the next independent implementation task
is Phase 3: split the existing male skeletal groups into source-identified
individual vertebrae, ribs, hand bones and foot bones, preserving overview IDs
and avoiding duplicate geometry. Use the IS-A bone membership and retain the
documented missing sesamoid coverage. Then proceed to a selected-joint module.
