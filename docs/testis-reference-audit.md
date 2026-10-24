# Testicular tissue/cell teaching packet · 0.32.0

Prepared 24 October 2026 for Human Atlas. This packet supplies original draft teaching text, twelve concept targets, two stage descriptions, five guided steps and four four-option questions. It makes no source-geometry, donor-age, pubertal-state or reproductive-function finding. Root owns repository edits, source import, artwork, checks and publication.

## Primary university references checked

| ID | Official source and selected section | Use |
|---|---|---|
| leeds-testis-capsule | https://histology.leeds.ac.uk/home/male/testis/ · Testis organisation and Tunica albuginea | Whole-organ connective-tissue capsule; tubular organisation. No counts, lengths or image reuse. |
| yale-testis-organisation | https://medcell.org/histology/testis_sperm_development.php · Testes, Seminiferous Tubules, Sertoli Cells | Tubular epithelium/lumen; distinction between support and germ cells. |
| columbia-testis-cells | https://histologylab.ctl.columbia.edu/lab14/testis-and-epididymis/ · adult teaching testis | Basal spermatogonia/Sertoli contacts; selected germ-cell positions; peritubular myoid cells. Adult section context is not assigned to source geometry. |
| leeds-sertoli-boundary | https://histology.leeds.ac.uk/home/male/sertoli_cells/ · cell extent and lower blood–testis barrier paragraphs | Sertoli extent, pockets around germ cells, short Sertoli–Sertoli junctional contact and basal/adluminal distinction. |
| buffalo-testis-interstitium | https://ubwp.buffalo.edu/histology/malereproductivehistologynotes/ · Testis, Sertoli cells, Leydig cells | Basal lamina versus junctions; interstitial connective tissue/vessels and Leydig position. |
| duke-testis-relationships | https://histology.oit.duke.edu/MBS/SysSci/SS-MaleRepro/SS-MaleRepro.html · human 0087_M / 0275_M plus separately identified hamster 0031_M | Capsule/tubule/interstitium and selected cell relationships. No age, species, image or specimen adopted for the generic artwork. |

Routine search results were verified through the stronger search engine and official page opens. All six pages were successfully retrieved in that process. A later follow-up open of Yale returned a transient 502 after earlier successful retrieval; no availability conclusion is inferred. `source-receipts.json` retains URLs, date and method without copying source pages. The factual scope is qualitative histological organisation, not clinical or physiological guidance.

## Relationships required in the artwork

1. Keep a capsule/tubular-context illustration separate from an enlarged epithelial strip. The organ capsule is not the tubular basal lamina. Any coiled tubular symbols are illustrative, without a fixed number of tubules/lobules, a measured geometry or a verified complete duct route.
2. The enlarged strip has a luminal surface on one side and a distinct basal lamina on the opposite side. Myoid cells, interstitium, Leydig cells and capillary symbols lie outside the epithelial basal boundary. Blood is not drawn into the seminiferous lumen.
3. At least two adjacent Sertoli cell bodies extend continuously from basal lamina to luminal surface. Their lateral cytoplasm creates pockets around separate germ-cell profiles; germ cells are not depicted as organelles inside Sertoli cells. A narrow pale halo/cell outline may distinguish adjacent membranes.
4. Show a SHORT junction mark at the basal-region interface of adjacent Sertoli cells. It must lie between Sertoli cell membranes, above and separate from the basal lamina. No germ-cell halo should interrupt the contact itself. Do not label a full-width basal line or a capillary wall as the Sertoli junctional barrier.
5. A spermatogonium lies near/abuts basal lamina, on the basal side of the Sertoli junctional contact. A selected primary spermatocyte and spermatid can illustrate more luminal relationships. Do not imply that every primary spermatocyte stage is uniformly adluminal; preleptotene transit and junction remodelling are not simulated here.
6. No conveyor arrows, developmental clock, radial ratios, fixed cell layers/counts, exact sperm morphology inventory, chromosome/DNA quantities or whole-tubule stage classification. Sertoli nuclei may be shown near the basal region, but their location is not a rigid alignment rule.
7. The lumen is space; the interstitium is tissue outside/between tubules. Leydig is an interstitial endocrine-cell identity; qualitative testosterone production is stated without a hormone feedback loop, measured secretion, puberty-stage or fertility inference.
8. Root's proposed basal lamina y1190 / lumen y800 strip and short Sertoli contact y1110 are appropriate if the above relationships remain explicit. The coordinate choices are original illustration design, not anatomical measurement.

## Important exclusions and source-quality cautions

- No external illustration, microscope slide, textbook panel or prose passage is reproduced. All packet phrasing is original; source links support bounded factual checking.
- The Leeds Sertoli page includes unrelated wording that confuses one maturation product, and an overbroad sentence about all germ cells being isolated. Those statements are not imported. Use its lower basal-compartment paragraph together with Yale/Buffalo and Columbia for the depicted relationship.
- Buffalo includes historical quantitative fertility statements and timing/clinical material. These are excluded; this module neither adopts thresholds nor evaluates fertility.
- SIU was considered but is not a packet source because unrelated covering and meiotic wording contained errors. No covering hierarchy, DNA-replication count or other disputed statement from it is used.
- Duke's detailed thin-section cell example is explicitly hamster, while other sections are human. It is a cross-reference to qualitative relationships, not evidence that the source meshes or original drawing derive from one human section. No hooked sperm morphology or specimen age is copied into the app.
- No source cell mapping, histology registration, germ-cell count, sperm output, fertility outcome, pubertal state, endocrine dynamics, complete transport simulation or clinical interpretation.

## Packet and validation

- `content.json`: 12 original targets, stable IDs `te-s-*`, steps1–12; representation `original schematic`; all draft, expertReviewer/expertReviewedAt null; contentVersion0.32.0.
- `stages.json` and `testis-content.js`: anatomy/micro descriptions and matching targets; no assumed source-object counts.
- `lesson.json`: same parts, `testis-depth` tour with five steps, four questions (`testis-sertoli`, `testis-junction`, `testis-lumen`, `testis-leydig`) with correct indices0,1,2,3 and matching study links.
- `sources.json`: six official teaching pages across five university domains.
- `build.py`: regenerates packet deterministically and asserts target uniqueness, draft/null review fields, reference resolution and question shape.

This is a draft research packet. Independent reproductive anatomy/histology/illustration, learner, accessibility and device acceptance remain open.
