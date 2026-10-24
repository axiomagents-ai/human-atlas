# Ovary teaching-content audit · draft v0.31.0

Prepared 24 October 2026. All 12 concept records are original draft text; reviewer and review-date fields are null. The packet matches the existing uterus content/lesson schema: 12 parts, two display stages, one five-step tour, and four multiple-choice questions with four options and zero-based correct indices 0–3.

This is a separate, generic tissue-and-cell teaching concept. It is not a histological reconstruction of the supplied gross ovary geometry. Source geometry identity, laterality, specimen coverage and omissions remain the responsibility of the gross-source audit. No external image, slide, illustration or passage was copied.

## Exact concept targets and verified factual basis

| Target ID | Concept | University source | Verified section |
|---|---|---|---|
| ov-s-cortex | Ovarian cortex | Yale | Ovary; cortex/medulla and indistinct boundary |
| ov-s-medulla | Ovarian medulla | Yale | Ovary; vessels, nerves and supporting tissue |
| ov-s-stroma | Ovarian stroma | SIU | Stromal tissue in cortex and medulla |
| ov-s-follicle | Ovarian follicle concept | SIU | Follicular oocyte and supporting-cell relationships |
| ov-s-oocyte | Oocyte | Columbia | Oocyte, granulosa and surrounding zona |
| ov-s-granulosa | Granulosa cells | Columbia | Follicular cellular wall and antral space |
| ov-s-zona | Zona pellucida | Leeds | Glycoprotein coat around the oocyte |
| ov-s-basal-lamina | Follicular basal boundary | Leeds | Boundary between granulosa and theca interna |
| ov-s-theca-interna | Theca interna | Duke | Inner theca and capillary supply |
| ov-s-theca-externa | Theca externa | Leeds | More fibrous outer region, blending with stroma |
| ov-s-antrum | Follicular antrum | Columbia | Fluid-filled space within the follicular example |
| ov-s-cumulus | Cumulus oophorus | Duke | Granulosa-cell support joining oocyte region to wall |

## Diagram constraints

- Show cortical and medullary organisation as an unscaled regional concept with an indistinct transition. Stroma is present in both regions. A medullary vessel symbol must not imply that cortex is avascular or reconstruct a source vascular tree.
- Use one separate generic antral relationship example, not a developmental stage series or a timeline. From the fluid space outward, distinguish the granulosa wall, its basal boundary, theca interna and more fibrous theca externa, with the outer region blending into stroma.
- Show the oocyte inside its zona pellucida and associated granulosa cells. Connect the oocyte region to the follicular wall through a cumulus-cell cluster; do not leave the oocyte freely floating in an empty antrum.
- Distinguish the zona pellucida around the oocyte from the basal boundary around the granulosa compartment. Both are structural concepts with uncalibrated thickness; neither implies measured permeability.
- Cell symbols and layer widths are illustrative. Do not imply fixed cell ratios, counts, follicle density, measured diameters, reserve, maturity, chromosome content, meiotic phase, cycle timing, hormone output, ovulation, fertilisation, pregnancy or clinical predictions.
- No arrows implying source-specific maturation or ovulatory movement. No fused ovarian–tubal lumen or asserted organ connection.
- The selected conceptual plane makes relationships visible. An arbitrary histological section may not include an oocyte or cumulus. Shapes are original teaching graphics, not registered microscopy or a claimed section from the source mesh.
- Corpus luteum is not among the 12 targets; no source-specific luteal identity is inferred.

## Source interpretation and exclusions

University pages use follicular stage names differently. The draft therefore uses antral morphology as an explicit generic example without claiming a universal stage taxonomy, a measured stage threshold, or a progression represented by the gross specimen. SIU explicitly notes section-plane limitations and the continuum behind staged descriptions.

Calendar examples, fixed recruitment counts, follicle totals, reserve estimates, hormonal sequences and meiotic/chromosome assertions on some older teaching pages are not adopted. SIU's stem-cell aside is not a basis for this packet. Surface/capsule targets are omitted; inconsistent surface-epithelium descriptions are not resolved through the drawing. The Duke teaching collection mixes human and primate examples: the packet copies no specimen or image and does not present any one Duke image as a human specimen.

A contemporary NIH nomenclature page timed out and a PMC article returned a browser challenge. Neither is used as a verified basis. The five university sources below were read directly, including their relevant structural passages.

## Primary university references

1. Yale, Histology — [Ovary / ovarian follicle](https://medcell.org/histology/ovary_follicle.php). Outer cortex, inner medulla, indistinct boundary; vessels and nerves; follicular relationships. Accessed 24 October 2026.
2. Southern Illinois University, Histology — [Ovary](https://histology.siu.edu/erg/ovary.htm). Cellular stroma, follicular organisation, basal boundary and section-plane limits. Accessed 24 October 2026.
3. Columbia University, Histology Lab — [Ovary](https://histologylab.ctl.columbia.edu/lab15/ovary/). Oocyte, granulosa, zona, theca and antral relationships. Accessed 24 October 2026.
4. University of Leeds, Histology Guide — [Ovarian follicles](https://histology.leeds.ac.uk/home/female/frs_ovarian_fol/). Zona glycoprotein coat, basal boundary and fibrous outer theca. Accessed 24 October 2026.
5. Duke University, Histology — [Female reproductive system](https://histology.oit.duke.edu/MBS/SysSci/SS-FemaleRepro/SS-FemaleRepro.html), Extra slides I: Ovary. Theca, capillary supply, cumulus and section-plane relationships; human/primate teaching collection. Accessed 24 October 2026.

## Validation

`build.py` reproduces the four JSON files and `ovary-content.js`. Validation checks the required counts, target/source/link integrity, schema compatibility with the current uterus lesson, and reviewer/version status. The content remains draft and has no expert approval.
