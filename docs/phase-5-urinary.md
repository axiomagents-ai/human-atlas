# Kidney and urinary pathway — research edition 0.13.0

A bounded Phase 5/6 draft. Earlier phase acceptance and all independent domain,
illustration, actual browser/accessibility/Mac/iPad gates remain open.

## Source coverage

`urinary.html` keeps two HRA references separate. Five supplied organ files per
reference retain their same-source native positions: left/right kidney,
left/right ureter and bladder. They are not registered onto BodyParts3D or the
existing HRA body scene. No male/female rescaling or invented reflection occurs.

| Reference | Source selections | Vertices / normals | Ordered triangles | Runtime GLB |
| --- | ---: | ---: | ---: | ---: |
| Female | 87 | 131,966 | 258,496 | 6,351,420 bytes |
| Male | 79 | 121,155 | 236,881 | 5,824,520 bytes |
| Total | 166 | 253,121 | 495,377 | Two independently loaded files |

Objects include capsules, outer cortex, columns, source-instance pyramids and
papillae, minor/major calyces, renal pelvis, ureters, bladder surfaces/neck/trigone
and source-defined hilum/orifice regions. Repeated source objects are not
universal counts or homologous numbered parts across references.

No urethra, renal vessels, nephrons, measured microscopic wall layers, dynamic
flow or pressure model is supplied. The source surfaces do not establish
watertight lumina, precise urine junctions or calibrated tissue thickness.

## Exact source and discrepancies

The pinned repository is `hubmapconsortium/ccf-releases`, commit
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, container `v1.3`. Metadata describes
kidneys v1.2 and ureter/bladder v1.1, dated 6 May 2022. Creators Kristen Browne
and Heidi Schlehlein; HuBMAP, library credits Browne, Schlehlein, Herr, Quardokus,
Bueckle and Börner. The references were created using NLM Visible Human data.
All ten original GLBs and metadata files, exact input hashes/DOIs and the full
node/mesh/extras catalogue are retained under `dist/sources/hra-urinary/`.
CC BY 4.0 attribution and changes are in `CREDIT.md`.

All source and parent nodes lack transforms. Every interleaved accessor is
unpacked respecting `byteStride`; every Float32 position and normal is unchanged.
Ordered triangle values are preserved, with UInt32 runtime encoding. Source
materials are replaced with teaching colours. One whole-scene display recentering
preserves relative placement. There is no decimation, smoothing, recomputed
normal, welding, geometry repair, reflection, scaling or synthetic connection.

Female runtime SHA-256:
`d39e30995d5914effcafc3abfab3051518a49434c9b4f1213907b1dc59a9c694`.
Male runtime SHA-256:
`0a506d87127665bf06fe5229fa68424f91beaade4bb16acdbe9f7ef002832bf8`.
All 13 earlier 3D asset byte hashes remain unchanged.

Two source discrepancies stay visible:

- Both dome/base bladder surfaces carry “fundus of urinary bladder” and
  UBERON:0006082. Display names remain source-qualified; no corrected ontology
  identity or dome=fundus teaching claim is invented.
- Metadata says papillae moved into ureter models. The female files follow that
  organisation; the retained male papillae remain in kidney files. This is
  packaging history, not demonstrated sexual dimorphism. Exact older version
  identifiers inside source extras are retained, without silently rewriting them.

Supplied left/right payloads differ and no reflection transform exists. The
metadata does not prove independent bilateral segmentation or exclude upstream
reconstruction reuse. Source reviewers are upstream credits, not app reviewers.

## Study behaviour and transitions

Organ surfaces shows kidney capsules, ureters and selected bladder surfaces.
Reveal kidney layers hides outer coverings. Collecting route exposes supplied
calyces/pelvis/ureters and papillae, with covering bladder surfaces hidden.
All source objects includes the separately identified region annotations.
Selecting an internal object hides its exterior coverings without moving tissue.

Left/right kidney framing excludes the long ureter from camera bounds; Fit all
includes the complete active reference. Focus includes the entire selected
source object. Hiding, group controls, isolation, search, saved views and URLs
preserve identity. Unique same-role/same-side selections can transfer between
references. Repeated or conflicted objects are cleared, never falsely paired.
Individual hiding does not transfer between references. Leaving the organ stage
disposes its geometry/controls/renderer; the new reference loads separately.

Two original CC BY 4.0 schematic maps provide 16 source-linked selections:
one simplified long-loop nephron and a local glomerular filtration interface.
Collecting duct is a shared downstream system, separately labelled from a
nephron. Blood versus tubular routes, reabsorption versus secretion and the
endothelium/GBM/podocyte interface are explicit. Geometry, thickness, pore size,
counts, arrows and colours are illustrative. No calibrated GFR, fluid dynamics,
clinical calculation, registered nephron or continuous zoom is claimed.

Foundational factual links are NIDDK *Your Kidneys & How They Work* and *The
Urinary Tract & How It Works*, and OpenStax A&P2e §§25.3–25.6. Current OpenStax
terms are restricted; no textbook art, table or prose is copied. Original text
and diagrams are independently authored. Sources/locations are recorded in
`urinary-sources.json` and individual content targets.

## Original human image evidence

Siegerist et al., *Structured illumination microscopy and automatized image
processing as a rapid diagnostic tool for podocyte effacement*, Scientific
Reports 7:11473, 13 September 2017, DOI
https://doi.org/10.1038/s41598-017-11553-x, publishes Figures 1–2 under CC BY 4.0.
Both full original images are unchanged, totalling 1,535,657 bytes.

These fixed, paraffin-embedded human samples compare MCD on the left with
controls on the right. Controls are excess partial-nephrectomy tissue. Figure 1
contains PAS and nephrin-confocal panels; white nephrin and blue DAPI are stains.
Figure 2 compares widefield/SIM/3D-SIM; depth colour encodes 0–4.5 µm position.
All labels, insets and bars remain intact. Captions identify panel-specific bars
and Figure 2's 10 µm bars. No extra image calibration, automatic segmentation,
diagnosis or registration into an HRA organ is added. Images load only at the
evidence stage, with fit/enlarge/scroll controls.

Conti et al., Scientific Reports 16:10095, 21 February 2026, DOI
https://doi.org/10.1038/s41598-026-40816-9, is a separate link-only research note.
Its CC BY-NC-ND figures are not embedded. One non-diabetic nephrectomy control
and one diabetic biopsy, plus mouse work, are not population anatomy or
validation of this model.

## Verification and remaining gates

Independent `check-urinary-source.py` compares all original hashes/metadata,
node/mesh/extras identities and every decoded position/normal/ordered triangle.
`check-urinary.mjs` passes 172,096 routes, 32 restored-visibility states,
166 reference-switch cases, 864 pathway routes, 42,496 actual Three.js CPU
mesh-visibility cases, 332 visible/hidden triangle picks and 64 framing cases.
Source images, SVG XML/targets, three-dimensional extents and all 13 earlier
asset hashes are checked.

Six offline geometry projections, both original diagrams and both full research
figures were visually inspected. This is source/CPU/vector/image verification,
not DOM, canvas, WebGL, browser, learner, device or scientific acceptance.
G19/G20 and all earlier gates stay open. Full urinary/system requirements remain
incomplete; all accepted phases remain empty.
