export const pituitaryStages=[
  {
    "id": "anatomy",
    "name": "Source gland",
    "title": "One surface. Tissue regions unavailable.",
    "scale": "Organ surface \u00b7 BodyParts3D",
    "intro": "Inspect the supplied male pituitary gland. Female geometry and separate anterior/posterior tissues are unavailable. The source has open boundaries and supplies no hypothalamic registration."
  },
  {
    "id": "micro",
    "name": "Anterior & posterior concepts",
    "title": "Two tissues. Two signalling routes.",
    "scale": "Tissue relationships \u00b7 original concept",
    "intro": "Compare portal-blood regulation of anterior cells with hypothalamic synthesis and posterior neural release. This original diagram has no segmented source counterpart, measured endocrine model or registered microscopic tissue."
  }
];
export const pituitaryParts=[
  {
    "id": "pi-s-anterior",
    "name": "Anterior glandular tissue",
    "text": "The anterior pituitary contains hormone-secreting epithelial cells.",
    "detail": "The pars distalis forms most of this glandular component; it differs from posterior neural tissue.",
    "sources": [
      "leeds-pituitary"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-posterior",
    "name": "Posterior neural tissue",
    "text": "The posterior pituitary contains hypothalamic axons and their terminals.",
    "detail": "The corresponding neuronal cell bodies remain in the hypothalamus.",
    "sources": [
      "yale-pituitary"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-hypothalamic-neuron",
    "name": "Hypothalamic hormone synthesis",
    "text": "Hypothalamic neurons synthesize oxytocin and vasopressin (ADH).",
    "detail": "Their axons transport these hormones toward posterior terminals; the cell body and release site are distinct.",
    "sources": [
      "basel-pituitary"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-portal",
    "name": "Hypophyseal portal route",
    "text": "Portal veins connect a hypothalamic capillary bed with anterior-pituitary capillaries.",
    "detail": "Blood carries hypothalamic signals to anterior endocrine cells; this differs from the posterior axonal route.",
    "sources": [
      "csu-pituitary-anatomy"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-regulators",
    "name": "Releasing and inhibiting signals",
    "text": "Hypothalamic hormones can stimulate or inhibit anterior-pituitary secretion.",
    "detail": "Their effects depend on the signal and target cell; there is no single universal activating hormone.",
    "sources": [
      "csu-pituitary-overview"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-somatotroph",
    "name": "Somatotroph and growth hormone",
    "text": "Somatotrophs are anterior-pituitary endocrine cells that produce growth hormone (GH).",
    "detail": "This cell\u2013output pairing does not define a measured growth response.",
    "sources": [
      "leeds-pituitary"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-lactotroph",
    "name": "Lactotroph and prolactin",
    "text": "Lactotrophs, also called mammotrophs, produce prolactin.",
    "detail": "They belong to anterior glandular tissue, distinct from posterior axon terminals.",
    "sources": [
      "leeds-pituitary"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-corticotroph",
    "name": "Corticotroph and ACTH",
    "text": "Corticotrophs are anterior-pituitary endocrine cells that produce ACTH.",
    "detail": "This identifies one cell\u2013hormone relationship, not the output of every pituitary cell.",
    "sources": [
      "yale-pituitary"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-thyrotroph",
    "name": "Thyrotroph and TSH",
    "text": "Thyrotrophs are anterior-pituitary endocrine cells that produce thyroid-stimulating hormone (TSH).",
    "detail": "TSH is a pituitary hormone, distinct from the thyroid hormones T3 and T4.",
    "sources": [
      "csu-pituitary-overview"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-gonadotroph",
    "name": "Gonadotroph and gonadotropins",
    "text": "Gonadotrophs produce follicle-stimulating hormone (FSH) and luteinizing hormone (LH).",
    "detail": "The pairing names selected anterior-pituitary outputs without assigning cell proportions.",
    "sources": [
      "yale-pituitary"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-pituicyte",
    "name": "Pituicyte",
    "text": "Pituicytes are specialised glial cells in the posterior pituitary.",
    "detail": "They are distinct from the hypothalamic neurons whose axons reach this tissue.",
    "sources": [
      "basel-pituitary"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  },
  {
    "id": "pi-s-release",
    "name": "Posterior storage and release",
    "text": "Oxytocin and vasopressin are stored and released from posterior-pituitary axons into blood.",
    "detail": "Posterior release does not mean that posterior endocrine cells synthesize these hormones.",
    "sources": [
      "basel-pituitary"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.27.0"
  }
];
