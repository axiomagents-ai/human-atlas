export const thyroidStages=[
  {
    "id": "coverage",
    "name": "Source geometry gap",
    "title": "No supplied gland model.",
    "scale": "Coverage audit \u00b7 checked source releases",
    "intro": "Both male and female thyroid gland geometry are absent in the checked datasets. Thyroid cartilage and arteries are different structures and are not substituted."
  },
  {
    "id": "micro",
    "name": "Follicles & hormone routes",
    "title": "Follicles. Colloid. Hormone release.",
    "scale": "Tissue relationships \u00b7 original concept",
    "intro": "Compare the follicle cavity and lining, cell polarity and endocrine destinations. This separate diagram has no source-mesh counterpart, measured hormone model or microscopic registration."
  }
];
export const thyroidParts=[
  {
    "id": "ty-s-follicle",
    "name": "Thyroid follicle",
    "text": "A follicle is an epithelial arrangement surrounding a central cavity.",
    "detail": "Its lining and internal space are different structures; follicle sizes vary.",
    "sources": [
      "yale-thyroid"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-lumen",
    "name": "Follicular lumen",
    "text": "The follicular lumen is the space enclosed by follicular cells.",
    "detail": "It contains colloid and remains distinct from nearby blood spaces.",
    "sources": [
      "yale-thyroid"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-colloid",
    "name": "Colloid",
    "text": "Colloid fills the follicular lumen and contains abundant thyroglobulin.",
    "detail": "It is extracellular material, not a layer of cells or a blood vessel.",
    "sources": [
      "yale-thyroid"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-follicular",
    "name": "Follicular cell",
    "text": "Follicular cells form the lining and produce thyroid-hormone components.",
    "detail": "Their epithelial organisation differs from the separate parafollicular cell population.",
    "sources": [
      "columbia-thyroid"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-apical",
    "name": "Apical surface",
    "text": "The apical face of a follicular cell points toward colloid.",
    "detail": "This lumen-facing interface differs from the basal side near the basement membrane.",
    "sources": [
      "yale-thyroid-polarity"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-basal",
    "name": "Basal and blood-facing context",
    "text": "The basal side rests on a basement membrane toward surrounding tissue.",
    "detail": "Thyroid-hormone release reaches circulation from this side; capillary blood is outside the follicular lumen.",
    "sources": [
      "yale-thyroid-polarity"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-thyroglobulin",
    "name": "Thyroglobulin",
    "text": "Follicular cells produce thyroglobulin, a major protein in colloid.",
    "detail": "Processing iodinated thyroglobulin releases thyroid hormones; the protein and released hormones are distinct.",
    "sources": [
      "duke-thyroid"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-release",
    "name": "T3 and T4 release",
    "text": "Thyroid hormones released from follicular cells enter nearby capillaries.",
    "detail": "This endocrine destination differs from colloid storage; no secretion rate is calculated.",
    "sources": [
      "duke-thyroid"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-tsh",
    "name": "TSH stimulation",
    "text": "Pituitary TSH stimulates follicular thyroid-hormone production and release.",
    "detail": "The relationship is qualitative, without concentrations, response timing or a clinical thyroid-function assessment.",
    "sources": [
      "duke-thyroid"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-c-cell",
    "name": "Parafollicular C cell",
    "text": "C cells are a second thyroid-cell population associated with follicles.",
    "detail": "They are not the follicular lining; scattered or clustered examples do not imply a fixed ring.",
    "sources": [
      "columbia-thyroid"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-calcitonin",
    "name": "Calcitonin",
    "text": "C cells secrete calcitonin, a hormone involved in calcium regulation.",
    "detail": "Its identity differs from T3, T4 and parathyroid hormone; no calcium response is simulated.",
    "sources": [
      "columbia-thyroid"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  },
  {
    "id": "ty-s-parathyroid",
    "name": "Parathyroid distinction",
    "text": "Parathyroid chief cells produce PTH in a separate gland.",
    "detail": "This comparison distinguishes parathyroid tissue from thyroid C cells; it does not add missing parathyroid geometry.",
    "sources": [
      "columbia-parathyroid"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.25.0"
  }
];
