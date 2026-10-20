# Phase 0 execution record — 20 October 2026

## Product and style decisions

Private educational prototype first, English labels, adult reference datasets. A neutral warm canvas, restrained bone materials and green selection highlights keep the anatomical scene central. Labels are searchable, and an accessible list provides the selection route. Colour is illustrative; no appearance is presented as microscopy. Male and female datasets remain separate. Native source coordinate relationships are preserved within each body.

## Asset audit and route decision

The first implementation uses a custom viewer and reusable scientific meshes. No commercial viewer, subscription, paid asset or commissioned review has been purchased. HRA provides a viable distinct female body surface and partial skeletal coverage. BodyParts3D supplies the current male overview. A complete reviewed female skeletal path has not been secured, so the roadmap's Phase 0 exit gate is not passed.

The downloaded BodyParts3D PART-OF hierarchy is not a safe bone filter: containment can include non-bone structures, and grouped hand/foot entries do not cover all constituent bones. The importer instead uses the IS-A bone-organ class, explicit named bones and side mappings, and explicit sternum components. Every output selection records its source mesh set. Four foot sesamoids listed in the IS-A data are absent from the mesh archive and are explicitly omitted.

The HRA female source includes six objects named lumbar vertebrae. This remains a visible source-specific review issue, not a generalization about female anatomy. Knee long-bone fragments are excluded from whole-bone entries. Pelvic cortical components are grouped into corresponding hip-bone selections; bone-interior content is not implied.

The HRA male united file was also inspected. Its metadata has inconsistent v1.2/v1.3 wording and a previous-release data link. It is not used in the delivered prototype; the male skin and skeleton use a common BodyParts3D frame.

## Initial content inventory

`dist/data/structures.json` defines exactly 50 candidate entries. These include named bones, regional groups and skin, with stable IDs, region, side, source concept, source mesh mapping, available reference bodies, source-linked draft explanations, content version, objective, relationships and empty expert approval fields. This is a proposed curriculum slice, not a signed-off complete skeletal inventory. Sources are section-level; independent claim-level corroboration and review remain tasks.

## Scientific review capacity

Required roles are anatomy/histology reviewer, medical illustrator, and later cell/structural biologist. No qualified reviewer appointment has been secured. The owner's authorization to start building does not constitute a licence purchase or a paid engagement. Named upstream reviewers remain source credits, not assigned project reviewers.

Approval records are currently empty. Severity definitions and the required evidence for each gate are in `dist/data/review-register.json`. A critical wrong label, side or biological relationship blocks educational release. Drafts are visible only in this private research prototype.

## Optimization and visual inspection

Source files are pinned and hashed. Assets are split by body/layer, allowing the active scene to load without loading all organs or scales. Mesh reduction retains stable selection boundaries; before/after triangle counts and bounding changes are saved in `dist/data/optimization.json`. Final medical fidelity after simplification remains an independent review gate. CPU orthographic reference renders inspect orientation and broad shape; they do not replace final browser or expert review.

## Device validation

The supported browser-control skill is unavailable in this environment, so no browser preview server or substitute browser automation was started. Static checks and source-derived mesh inspection are performed. Actual Safari, mouse, keyboard, iPad touch, screen-reader, cold-load, frame-rate and context-recovery acceptance remain open. Do not report the roadmap's 5-second / 30-fps targets as measured results.

## Next bounded milestone

Inspect the deployed prototype on Pascal's Mac and iPad; fix observed defects. Secure independent anatomy review and resolve female skeletal coverage. Select a rights-cleared human retinal section with calibrated scale and preparation metadata, then the specific photoreceptor and molecular reference. Extend the eye pilot only after those content packets are ready. Continue detailed skeletal expansion in parallel where qualified review is available.

## 0.3.1 continuation checkpoint

Source-aware Phase 1 gap navigation is now implemented; see
`phase-1-navigation.md`. The female model remains 11/50, with the source-specific
six-lumbar issue unresolved. Existing source geometry and review gates are
unchanged. Supported browser QA and independent medical acceptance remain
external blockers. The next runnable independent task is the detailed male
individual-bone inventory, not another copy of the eye pathway.
