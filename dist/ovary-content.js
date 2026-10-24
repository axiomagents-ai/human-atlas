export const ovaryStages=[
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Source anatomy. Explicit coverage.",
    "scale": "Gross geometry · source audit",
    "intro": "Inspect the supplied references, original identities, laterality and missing structures. Gross surfaces do not establish follicles, microscopic tissue or reproductive state."
  },
  {
    "id": "micro",
    "name": "Ovarian tissue & follicles",
    "title": "Regions, supporting cells and a follicular space.",
    "scale": "Tissue relationships · original concept",
    "intro": "Compare cortical and medullary organisation with a separate generic antral follicle. Shapes and cell symbols are unscaled and unregistered, without cycle staging, reserve estimates or ovulation simulation."
  }
];
export const ovaryParts=[
  {
    "id": "ov-s-cortex",
    "name": "Ovarian cortex",
    "text": "The cortex is the outer ovarian region in which follicles are found.",
    "detail": "Its boundary with the medulla is indistinct. A shaded region is an organisational concept, not a measured shell or a source-registered tissue map.",
    "sources": [
      "yale-ovary-organisation"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-medulla",
    "name": "Ovarian medulla",
    "text": "The inner medullary region contains prominent vessels, nerves and supporting tissue.",
    "detail": "The cortex also has a blood supply. A vessel symbol does not reconstruct a vascular tree or measure perfusion.",
    "sources": [
      "yale-ovary-organisation"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-stroma",
    "name": "Ovarian stroma",
    "text": "Cell-rich supporting stroma occupies tissue around ovarian follicles.",
    "detail": "Stroma is present in both cortex and medulla. Its illustrative texture is distinct from a follicle’s fluid space or the oocyte.",
    "sources": [
      "siu-ovarian-stroma"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-follicle",
    "name": "Ovarian follicle concept",
    "text": "A follicle includes an oocyte together with surrounding supporting cells.",
    "detail": "The enlarged example shows antral relationships; it is not a traced source follicle, a complete stage series or evidence of follicle number or ovarian reserve.",
    "sources": [
      "siu-ovarian-stroma"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-oocyte",
    "name": "Oocyte",
    "text": "The oocyte is the large germ-cell component within the follicular example.",
    "detail": "It is distinct from its surrounding coat and supporting cells. No meiotic phase, chromosome content, maturity or reproductive outcome is assigned to the source anatomy.",
    "sources": [
      "columbia-follicle-relationships"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-granulosa",
    "name": "Granulosa cells",
    "text": "Granulosa cells surround the oocyte region and form the inner cellular wall of the antral example.",
    "detail": "Their arrangement varies with follicular morphology. Cell symbols represent relationships without a fixed cell number, layer thickness or hormone-output model.",
    "sources": [
      "columbia-follicle-relationships"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-zona",
    "name": "Zona pellucida",
    "text": "The zona pellucida is a glycoprotein coat surrounding the oocyte.",
    "detail": "It is an extracellular coat, not an additional cell or the outer wall of the whole follicle. Its drawn thickness is uncalibrated.",
    "sources": [
      "leeds-follicle-layers"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-basal-lamina",
    "name": "Follicular basal boundary",
    "text": "A basal lamina separates the granulosa compartment from the surrounding thecal tissue.",
    "detail": "This boundary belongs to the follicular wall and is distinct from the zona pellucida around the oocyte. No molecular permeability or measured membrane thickness is supplied.",
    "sources": [
      "leeds-follicle-layers"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-theca-interna",
    "name": "Theca interna",
    "text": "Theca interna lies outside the granulosa basal boundary and has a capillary supply.",
    "detail": "This positional and tissue distinction does not simulate endocrine synthesis, hormone release or blood flow.",
    "sources": [
      "duke-follicular-cells"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-theca-externa",
    "name": "Theca externa",
    "text": "Theca externa is a more fibrous outer thecal region that blends with surrounding stroma.",
    "detail": "The example distinguishes this supporting region from the inner theca and granulosa; its edge and thickness are illustrative.",
    "sources": [
      "leeds-follicle-layers"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-antrum",
    "name": "Follicular antrum",
    "text": "The antrum is a fluid-filled space within an antral follicle.",
    "detail": "It is a space rather than a solid tissue layer. Its outline does not imply a measured volume, pressure, source lumen or connection to another organ.",
    "sources": [
      "columbia-follicle-relationships"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  },
  {
    "id": "ov-s-cumulus",
    "name": "Cumulus oophorus",
    "text": "The cumulus is a cluster of granulosa cells supporting the oocyte region at the antral follicle wall.",
    "detail": "The generic example shows a cellular connection to the wall, not a freely floating oocyte. An arbitrary histological section need not include the oocyte and cumulus.",
    "sources": [
      "duke-follicular-cells"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.31.0"
  }
];
