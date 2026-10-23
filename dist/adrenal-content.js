export const adrenalStages=[
  {
    "id": "anatomy",
    "name": "Source glands",
    "title": "Two glands. Male source only.",
    "scale": "Organ surfaces \u00b7 BodyParts3D",
    "intro": "Inspect the supplied left and right adrenal glands. Female geometry, microscopic layers and tissue segmentation are unavailable."
  },
  {
    "id": "micro",
    "name": "Cortex & medulla concepts",
    "title": "Distinct tissues. Distinct signals.",
    "scale": "Tissue relationships \u00b7 original concept",
    "intro": "Compare cortical zones and medullary cells in a separate qualitative diagram. Card positions and sizes do not measure tissue or register to the source surfaces."
  }
];
export const adrenalParts=[
  {
    "id": "ad-s-capsule",
    "name": "Connective-tissue capsule",
    "text": "A connective-tissue capsule surrounds the adrenal gland.",
    "detail": "This supporting boundary is distinct from hormone-producing tissue.",
    "sources": [
      "columbia-adrenal"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-cortex",
    "name": "Adrenal cortex",
    "text": "The outer cortex produces steroid hormones.",
    "detail": "Its endocrine tissue differs from the medulla; steroid synthesis uses cholesterol.",
    "sources": [
      "yale-adrenal"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-glomerulosa",
    "name": "Zona glomerulosa",
    "text": "The outer cortical zone produces mineralocorticoids, including aldosterone.",
    "detail": "This identifies a principal output class, not an exclusive chemical inventory.",
    "sources": [
      "yale-adrenal"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-fasciculata",
    "name": "Zona fasciculata",
    "text": "This cortical zone produces glucocorticoids, including cortisol.",
    "detail": "The example connects a zone with a hormone class without assigning a secretion rate.",
    "sources": [
      "yale-adrenal"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-reticularis",
    "name": "Zona reticularis",
    "text": "The inner cortical zone produces adrenal androgens.",
    "detail": "Zone names describe cortical organisation; their drawn widths are not measurements.",
    "sources": [
      "yale-adrenal"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-medulla",
    "name": "Adrenal medulla",
    "text": "Medullary endocrine tissue differs from the surrounding steroid-producing cortex.",
    "detail": "A teaching section separates these identities without claiming that every specimen section contains both.",
    "sources": [
      "columbia-adrenal"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-chromaffin",
    "name": "Chromaffin cell",
    "text": "Chromaffin cells are endocrine cells of the adrenal medulla.",
    "detail": "Their secretory identity differs from that of cortical steroid-producing cells.",
    "sources": [
      "csu-medulla"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-catecholamines",
    "name": "Medullary catecholamines",
    "text": "The medulla releases catecholamines such as epinephrine and norepinephrine.",
    "detail": "These hormones differ chemically from cortical steroids.",
    "sources": [
      "csu-medulla"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-blood",
    "name": "Endocrine blood destination",
    "text": "Adrenal hormones enter the circulation.",
    "detail": "Nearby blood spaces provide an endocrine destination; they are not an excretory duct.",
    "sources": [
      "columbia-adrenal"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-acth",
    "name": "ACTH and glucocorticoids",
    "text": "Anterior-pituitary ACTH stimulates adrenal glucocorticoid secretion.",
    "detail": "This relationship does not make ACTH the shared primary stimulus for all adrenal outputs.",
    "sources": [
      "csu-acth"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-raas",
    "name": "Aldosterone stimuli",
    "text": "Angiotensin II and increased blood potassium stimulate aldosterone secretion.",
    "detail": "This qualitative control relationship differs from the ACTH\u2013glucocorticoid relationship.",
    "sources": [
      "csu-raas"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  },
  {
    "id": "ad-s-sympathetic",
    "name": "Sympathetic medullary input",
    "text": "Preganglionic sympathetic fibres stimulate chromaffin secretion.",
    "detail": "Acetylcholine conveys this neural input; the endocrine output is catecholamine release.",
    "sources": [
      "csu-medulla"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.26.0"
  }
];
