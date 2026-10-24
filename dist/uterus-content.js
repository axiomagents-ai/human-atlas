export const uterusStages=[
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Source anatomy. Explicit coverage.",
    "scale": "Gross geometry · source audit",
    "intro": "Inspect the supplied reference, original identities and missing structures. Gross surfaces do not establish microscopic tissue or patent connections."
  },
  {
    "id": "micro",
    "name": "Uterine & tubal tissue",
    "title": "Lining, glands and smooth muscle.",
    "scale": "Tissue relationships · original concept",
    "intro": "Compare uterine lining and muscle, a separate endocervical example and folded tubal epithelium. Shapes are generic and unscaled, without source registration, cycle staging or transport simulation."
  }
];
export const uterusParts=[
  {
    "id": "ut-s-endometrium",
    "name": "Endometrium",
    "text": "The endometrium is the mucosal lining of the uterine body.",
    "detail": "It includes a surface epithelium, glands and supporting stroma; this is a tissue concept rather than a source-registered section.",
    "sources": [
      "siu-uterine-wall"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-surface",
    "name": "Uterine surface epithelium",
    "text": "A simple columnar epithelium faces the uterine cavity.",
    "detail": "This lining is distinct from the underlying stroma and muscle. Cell shapes and spacing are illustrative.",
    "sources": [
      "yale-uterine-wall"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-gland",
    "name": "Endometrial gland",
    "text": "Tubular glands extend from the lining surface into the endometrium.",
    "detail": "Their shape and secretion change with tissue state; no menstrual phase or secretory rate is assigned here.",
    "sources": [
      "leeds-uterine-glands"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-stroma",
    "name": "Endometrial stroma",
    "text": "The stroma is vascular connective tissue supporting the endometrial glands.",
    "detail": "It is tissue around the glands, not the empty gland lumen or a muscle layer.",
    "sources": [
      "siu-uterine-wall"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-functionalis",
    "name": "Functional endometrial region",
    "text": "The superficial functional region is shed during menstruation.",
    "detail": "It can regrow from retained basal tissue. A conceptual bracket does not define a sharp visible boundary in every section.",
    "sources": [
      "yale-uterine-wall",
      "siu-uterine-wall"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-basalis",
    "name": "Basal endometrial region",
    "text": "The basal region remains and contributes to endometrial regrowth.",
    "detail": "It includes stroma and deep gland portions. No measured thickness or fixed cycle timing is represented.",
    "sources": [
      "siu-uterine-wall"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-myometrium",
    "name": "Myometrium",
    "text": "The myometrium is the uterine wall’s smooth-muscle component.",
    "detail": "Its bundles run in varying directions; the diagram does not simulate contractions or measure wall mechanics.",
    "sources": [
      "yale-uterine-wall"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-cervical-mucus",
    "name": "Endocervical mucus concept",
    "text": "Endocervical columnar cells produce mucus.",
    "detail": "This cervical epithelial example differs from the ectocervical stratified squamous lining; no exact transition position or mucus-flow model is supplied.",
    "sources": [
      "yale-uterine-tube-cervix"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-tubal-folds",
    "name": "Uterine-tube mucosal folds",
    "text": "The uterine tube has a folded inner mucosa.",
    "detail": "Folding varies along its regions. This generic fold is not a traced source lumen or proof that a tube is open.",
    "sources": [
      "leeds-uterine-tube"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-ciliated",
    "name": "Tubal ciliated cell",
    "text": "Ciliated epithelial cells help move tubal contents toward the uterus.",
    "detail": "The cilia symbol indicates a cell feature, without measured beating, transport speed or a guaranteed transport outcome.",
    "sources": [
      "leeds-uterine-tube"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-secretory",
    "name": "Tubal secretory cell",
    "text": "Non-ciliated tubal epithelial cells add secretions to the luminal environment.",
    "detail": "They differ from the adjacent ciliated-cell example; the drawing sets no cell ratio or secretion rate.",
    "sources": [
      "yale-uterine-tube-cervix"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  },
  {
    "id": "ut-s-tubal-muscle",
    "name": "Uterine-tube smooth muscle",
    "text": "Smooth muscle forms part of the uterine-tube wall outside its mucosa.",
    "detail": "Muscle and cilia are distinct components. No contraction pattern, embryo movement or functional tubal patency is simulated.",
    "sources": [
      "leeds-uterine-tube"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.30.0"
  }
];
