# Individual male skeletal inventory — research edition 0.4.0

This is the next independent Phase 3 engineering milestone, not acceptance of
Phase 0–3 or a medically approved atlas. Earlier female coverage, review and
browser/device gates remain open. No money was spent and no reviewer engaged.

## Delivered scope

The original BodyParts3D source now drives a separately loaded, 201-entry male
skeletal scene: 24 vertebrae, 24 ribs, 27 bones per hand and 26 per foot, plus the
other mapped source bones and three explicitly named sternum parts. Search,
source IDs, selection, focus/isolation, local bookmarks, stable deep links and
source explanations use the same application shell as the overview.

The three sternum parts are not three extra independent bones. The 201 entries
are a source-selection count, not a claim to a complete 206-bone adult atlas.
There are no separate coccyx or auditory-ossicle entries in this packet. Four
foot sesamoid catalogue meshes have no files in the pinned archive and remain
explicitly unavailable. No fine landmark pins or joint soft tissues are added.

The previous grouped overview, its IDs, and the female/eye modules are unchanged.
An overview selection can open a scoped list of its constituent source entries.
Each detail can return to its exact overview group where one exists. Only one
anatomical GLB scene is displayed at a time; the grouped and individual meshes
are not overlaid or counted twice in an active scene. The detailed scene is
13,095,604 bytes and is loaded only when opened.

## Exact source and identity rules

The source is BodyParts3D 4.0, upstream 99% polygon-reduction release, downloaded
20 October 2026 from the official archive. Its SHA-256 matches the original
prototype's source pin:

`9fbc713fffeee924a5a657d9813d84d7eb957bded63adb854931dd5e3eb61c97`.

All five input URLs, hashes and byte sizes are in
`dist/data/male-bones-evidence.json`. The four primary metadata tables are
retained under `dist/sources/bp3d-detail/` for independent mapping inspection.
Bone membership is IS-A FMA5018, with three explicit sternum-part exceptions.
PART-OF containment is never treated as a general bone filter.

Two exact identity links need the primary PART-OF table: FMA230986 and FMA230988,
the middle phalanges of the right and left little toes. The corresponding files
are already members of the IS-A bone-organ class, but their specific singleton
concept/file links are absent from the IS-A element table. Exact PART-OF
singleton identity and both English tables agree; the exception is recorded,
not guessed from spatial position. Both bones were already contained in the
appropriate overview foot group.

## Exact duplicate hyoid payload

FJ2772 and FJ3201 both map to one hyoid concept and contain identical original
vertices and ordered triangle indices. This detailed scene keeps FJ2772 once
and records FJ3201 as an excluded exact duplicate. It does not merge two
different surfaces or infer a missing bone. Every source file has one record
owner; no regional group meshes are added to the detailed scene.

The old simplified overview is deliberately unchanged, including its previously
concatenated hyoid source payloads. This source issue remains recorded for
review of that older derivative; the duplicate fix is specific to the new
individual scene, not silently asserted across all previous assets.

## Transformation and medical cross-check

The same overview transform is used: millimetres/Z-up to metres/Y-up,
`(x,y,z) → (x,z,-y) × 0.001`. This is a determinant-positive axis rotation plus
unit conversion, with no reflection or pose changes. Every retained original
vertex and ordered triangle survives Float32 GLB encoding. No extra decimation,
remeshing, filling or anatomical reconstruction occurs. Shading normals and
neutral display materials are regenerated. “Individual detail” means more
specific selection, not microscopic or newly acquired surface resolution.

On 20 October 2026, authoritative OpenStax Anatomy and Physiology 2e sections
7.3, 7.4, 8.2 and 8.4 were retrieved to check regional vertebral numbering,
rib count, sternum-part distinctions and hand/foot composition. The source
licence was rechecked on the official BodyParts3D page (updated 27 February
2025): CC BY 4.0, with required DBCLS attribution. Older CC BY-SA 2.1 Japan OBJ
header notices are also documented. No textbook text or illustrations are
reproduced; links support fact checking. These checks do not approve the final
geometry, laterality or curriculum.

## Validation actually performed

- The independent original-source checker compared all 283,091 retained
  vertices and 511,968 ordered triangles to their original OBJ files after
  only documented conversion and encoding. It also independently verified the
  exact hyoid duplicate. The asset-bound result is saved in
  `dist/data/male-bones-source-check.json`.
- The main checker verifies actual GLB indices/bounds/payload hashes; exact
  primary concept/name/membership; source ownership; all 201 deep links and
  valid scoped groups; parent overview links; left/right query separation;
  correct regional counts; invalid/cross-scene selection rejection; and every
  earlier anatomy, landmark, microscopy and molecular integrity check.
- CPU orthographic projections of the whole skeleton, 24 vertebrae, left hand
  and right foot were generated and visually inspected. These are asset-audit
  projections, not final browser renders or anatomical sign-off.
- `git diff --check` passed. Earlier overview, female and pathway assets were
  not regenerated.

The continuation's supported control-browser skill is unavailable. No browser
server, alternative browser automation or device test was run. Actual picking,
scoped-list interactions, keyboard/Safari/iPad performance and final rendering
remain open. No expert identity, approval or phase acceptance is invented.

## Reproduce

Download the five exact input files listed in the evidence JSON, preserving
their basenames. With numpy available, run:

```sh
python scripts/prepare-male-bones.py /absolute/bp3d-source
python scripts/check-male-bones-source.py /absolute/bp3d-source
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-male-bones.py
git diff --check
```

The importer updates only its own module, source table snapshots and its
manifest entry. It does not rerun or overwrite the base/pathway/lower-body
importers. It rejects changed upstream bytes instead of silently adopting a
different release. Original input archives are reproducible scratch data, not
an extra copy of this repository.

## Next runnable requirement

Phase 3 selected joints: one primary-source knee or hip sample with explicit
bones/cartilage/ligaments, tissue controls, source coordinates and provenance.
An HRA knee's truncated long bones must remain labelled regional pieces, not
complete femora/tibiae. The previously blocked Denver endpoint must not be
retried without new evidence. Qualified anatomy/landmark review, higher-fidelity
accepted geometry, complete female coverage and real-device acceptance remain
independent requirements, not reasons to fabricate anatomy or sign-off.
