# Epididymal tissue/cell teaching packet · 0.33.0

Prepared 24 October 2026 for the Human Atlas private research prototype. This is original educational draft content, not scientific acceptance. No source images, passages, patient data or clinical thresholds are reproduced. Root owns the repository, diagram implementation, source import, browser checks and publication; this packet makes no repository edits.

## Scope and selected concepts

Twelve selectable concepts: `ep-s-duct`, `ep-s-section-plane`, `ep-s-epithelium`, `ep-s-principal`, `ep-s-basal`, `ep-s-stereocilia`, `ep-s-polarity`, `ep-s-basal-lamina`, `ep-s-muscle`, `ep-s-stroma`, `ep-s-lumen`, `ep-s-sperm`. They are separate from supplied gross organ geometry. None is asserted to be segmented from the source model.

The ductus epididymidis is the selected coiled duct. The concept does not reduce the entire organ and its associated entry structures to an app-reconstructed single tube. Repeated section profiles can arise from different turns of that duct; they are not counted as independent ducts or a complete regional inventory. No source organ/duct joins, patent lumens, calibrated lengths, uniform head/body/tail histology or transport animation is supplied.

The tall principal/short basal comparison is deliberately selective. Principal-cell apical processes are nonmotile actin-supported microvilli, distinct from true motile cilia of efferent ductules and from sperm flagella. Pseudostratified nuclei occur at differing heights while cells retain basal contact. The short basal example ends below the lumen; no statement about every possible basal-cell process across species is intended. Other epithelial subtypes and detailed regional variation are outside this bounded illustration.

## Primary evidence and exclusions

Six user-facing sources are listed in sources.json, with source-receipts.json recording exact URLs, retrieval references and available byte hashes. Facts were checked through the primary university pages using the web tool before any raw receipt downloads.

- Histology@Yale epididymis page: coiled-duct profiles, pseudostratified lining and luminal sperm in a teaching section. Its functional answer does not become a measured maturation or motility model.
- Columbia male-system overview: principal and basal cell relationships, nonmotile stereocilia, surrounding muscle. No numerical physiology or fixed regional distribution is imported.
- Duke Normal Body male-system page: epididymis slide0088_M is explicitly monkey, Orange G stain. Its adjacent human sections are separate teaching material. No image, species, age or specimen is adopted by this generic concept; the true-cilia versus stereocilia distinction is used.
- Histology@Yale stereocilia page: actin content only, corroborated by microvillus identity in the organ-specific pages. Its unrelated universal size ranking of cilia versus stereocilia is not reproduced.
- Leeds pseudostratified page: general classification and basal contact only. Airway cilia/goblet-cell examples and unrelated duodenal specimen wording are not assigned to epididymis.
- Leeds epithelial-functions page: basal support, polarity and epithelial avascularity. No permeability, transport or secretion-rate model is inferred.

Two additional primary pages in source-receipts.json corroborate the relationships: Leeds epididymis and Columbia testis/epididymis. Unqualified secretion wording, full tract sequence, numeric lengths and regional storage descriptions are not turned into app measurements or a source reconstruction.

## Diagram requirements for the owner

An upper coiled-duct context may use a dashed conceptual section plane and a separate selected circular epithelial/luminal profile. Label the latter as a generic example rather than a traced intersection from a source mesh. A dotted explanatory connector must not become a transport arrow or imply actual luminal continuity.

In the lower enlarged strip, tall principal cells must retain contact with basal lamina and reach the luminal surface. Insert short basal-cell domes as distinct cells at the basal boundary, ending below the lumen. Keep principal-cell basal feet visible beside the domes; basal cells must not look like intracellular inclusions. Nuclear height variation illustrates pseudostratified appearance without a fixed cell ratio or a complete cell-type census.

Draw long, unscaled microvillar symbols only on the principal apical surface. Do not add beating arrows, synchronized waves or ciliary motor icons. The basal lamina lies beneath the epithelial cells; connective tissue, smooth-muscle and capillary symbols remain outside it. The epithelium is avascular. The wall illustration does not prescribe one coat thickness or layer arrangement throughout the organ.

Sparse sperm symbols may lie free in the lumen, separate from the epithelial cells. They must not fix luminal density, measured maturity, viability, motility, fertility, complete sperm morphology or an inferred source specimen state. No clinical assessment follows from selecting them. Remove inherited Sertoli, germinal-epithelium and blood-testis-barrier labels if reusing the earlier module template; those are not this lesson's identities.

## Delivery and validation

`content.json` contains twelve draft/null-reviewer concepts; `stages.json` contains anatomy and micro stages; `epididymis-content.js` exports matching arrays; `lesson.json` contains those parts, five guided steps and four four-option MCQs with correct indices0/1/2/3. Sources and links are exact, IDs unique and all content records use version0.33.0. `build.py` deterministically reconstructs the content files and asserts counts, source-reference closure, links and review fields. JavaScript syntax passes.

Root still needs to inspect the actual source packet, final SVG geometry, pointer/keyboard behavior, canonical links, saved state, source context, lesson grading and private release. Independent anatomy/histology/illustration, actual WebGL/device, accessibility and learner acceptance remain open.
