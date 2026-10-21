# Guided study, corrections and release maintenance — 0.20.0

Partial Phase 8–10 engineering. No learning, scientific, accessibility/device,
staffed correction service or production acceptance is claimed.

## Learning tools

`learn.html` has eleven curated routes with 54 explicit steps: bone-to-cell,
kidney-to-filtration interface, shoulder layers and experimental molecular
context, plus heart surfaces/circulation, lung/alveolar concepts and liver blood/bile relationships and pancreatic secretory destinations and intestinal lining/absorption concepts and colon crypt/water-handling concepts, plus gastric pit/gland/secretory roles. Study links open separately so the checklist remains available.
Marking a step records the learner's explicit review, not automatic observation
of another tab or evidence of competence.

Forty source-linked draft questions provide one-answer self-check practice,
short explanations and direct study/source links. All records remain draft with
null reviewer/date. Correctness evaluation follows the curated answer packet;
automated tests validate keys/options/links, not medical knowledge. Formal
assessment requires approved content and real educational/learner review.

Progress is browser-local and versioned. Unknown steps, questions and answers
are rejected; a content-version change invalidates old marks/answers. Storage
failure preserves session use with a visible message. No account database, AI
service, network progress sync or qualification record exists.

## Local corrections

`review.html` displays current phase status, remaining requirements and open
gates. A correction form offers 1127 whitelisted structure/question contexts
across 23 modules. The chosen context resolves to a known source-specific URL;
unknown or cross-module IDs are not exported as scene targets.

The form can save a local draft and prepare/copy/download a JSON packet with:
schema/release/date, source context, user-reported severity, description and
supporting notes. It explicitly carries `submitted:false`, `expertApproval:false`
and `reviewState:reported_locally`. It does not send email/messages, create a
ticket, engage a reviewer or change content. No patient/account data is needed.

Actual browser storage, download/clipboard, new-tab return, keyboard, screen-
reader and device journeys remain untested. G23 and G06/G07 remain open.

## Manual correction and release procedure

1. Receive an exported packet through an explicitly authorized channel. Verify
   the named version/source context and reproduce the reported observation.
2. Triage severity against `review-register.json`. Treat possible critical
   identity/side/relationship errors as release blockers; qualify or withhold
   affected draft content while obtaining appropriate domain interpretation.
3. Preserve the original source and evidence. Draft any correction in source;
   never synthesize missing anatomy, overwrite source identity or self-approve.
4. Update stable relationships, claim references, transformation notes, content
   versions, affected learning packets, coverage/gap records and change log.
5. Run relevant original-source/geometry/route/asset checks, then the full
   `node scripts/check.mjs`. Inspect changed vector/images offline where useful.
   Obtain actual domain and final browser/device reviews for acceptance.
6. Regenerate the dated release inventory, then use the supported Sites helper
   for source commit/push and packaging. Verify gzip, archive checksum stability,
   every packaged file/manifest and unchanged earlier assets before publishing
   privately with the helper's exact commit/archive. Preserve the audience.
7. Retain returned version/commit/deployment IDs. For withdrawal/rollback, select
   a known saved version and use the supported native deployment workflow after
   checking source/audience. Do not confuse an offline archive comparison with
   an actual hosted rollback rehearsal. No such rehearsal has been performed.

`prepare-release.mjs` creates `data/release-integrity.json` covering every runtime
file except itself, its check report and helper-owned hosting metadata.
`check-release.mjs` compares names, sizes, hashes and per-object hosting limits.
The full checker regenerates/checks the final inventory after component reports
are complete. The supported helper's archive is independently compared to this
inventory before deployment. This is a manual process, not a backup/monitoring
service or a scheduled source-freshness task.

`check-learning-review.mjs` passes 1,070 known study links, 1,632 learning routes,
96 answer-option evaluations, version invalidation and 1012 correction contexts.
Reports remain unsubmitted and cannot self-approve content. Final device,
learner/accessibility, actual backup/hosted rollback and operational ownership
evidence remain outstanding. All accepted phases remain empty.
