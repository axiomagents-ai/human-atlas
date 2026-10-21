export const lymphStages=[
  {
    "id": "anatomy",
    "name": "Qualified source models",
    "title": "Seven objects. Provenance stays visible.",
    "scale": "HRA catalogue models \u00b7 Ce3D provenance qualified",
    "intro": "Capsule, named lymphatics and tissue regions retain original source geometry. The blood/lymph identity conflict is unresolved; catalogue female/male labels do not verify human specimens."
  },
  {
    "id": "micro",
    "name": "Lymph routes & immune tissue",
    "title": "Two entry routes. Different spaces.",
    "scale": "Tissue relationships \u00b7 original concept",
    "intro": "Follow lymph through sinus spaces separately from blood lymphocyte entry via HEVs. Immune regions are tissue, not stages of a serial lymph pipe."
  }
];
export const lymphaticParts=[
  {
    "id": "ln-s-lymph",
    "name": "Lymph surveillance",
    "stage": "micro",
    "step": 1,
    "text": "Lymph nodes filter lymph draining from tissues.",
    "detail": "They support encounters between antigens and immune cells. This differs from the spleen\u2019s blood-filtering role.",
    "sources": [
      "leeds-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-afferent",
    "name": "Afferent lymphatic route",
    "stage": "micro",
    "step": 2,
    "text": "Afferent lymphatic vessels bring lymph into a node.",
    "detail": "The usual route enters the subcapsular sinus; arrows show direction without simulating flow.",
    "sources": [
      "leeds-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-capsule",
    "name": "Capsule",
    "stage": "micro",
    "step": 3,
    "text": "Connective tissue encloses the node.",
    "detail": "Trabeculae extend inward from this support layer. Neither thickness nor mechanical strength is measured.",
    "sources": [
      "columbia-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-subcapsular",
    "name": "Subcapsular sinus",
    "stage": "micro",
    "step": 4,
    "text": "A lymph-containing space lies beneath the capsule.",
    "detail": "This sinus is distinct from surrounding connective tissue and lymphoid cell regions.",
    "sources": [
      "columbia-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-follicle",
    "name": "B-cell follicle",
    "stage": "micro",
    "step": 5,
    "text": "Follicles are B-cell-rich areas in the outer cortex.",
    "detail": "A follicle is tissue, not a lymphatic vessel or a hollow chamber.",
    "sources": [
      "yale-lymph-follicle"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-germinal",
    "name": "Germinal centre",
    "stage": "micro",
    "step": 6,
    "text": "A secondary follicle contains a germinal centre.",
    "detail": "This region contains proliferating B cells. The diagram does not model cell selection or antibody changes.",
    "sources": [
      "yale-lymph-follicle"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-paracortex",
    "name": "Paracortex",
    "stage": "micro",
    "step": 7,
    "text": "The paracortex is a T-cell-rich region.",
    "detail": "It is a tissue compartment rather than a conduit carrying all lymph through the node.",
    "sources": [
      "yale-lymph-paracortex"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-hev",
    "name": "High endothelial venule",
    "stage": "micro",
    "step": 8,
    "text": "Circulating lymphocytes can enter the node across HEVs.",
    "detail": "These are blood venules with specialised endothelial cells, separate from afferent lymphatic vessels.",
    "sources": [
      "yale-lymph-paracortex"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-cords",
    "name": "Medullary cords",
    "stage": "micro",
    "step": 9,
    "text": "Cell-rich cords occupy parts of the medulla.",
    "detail": "They contain lymphocytes, macrophages and antibody-secreting plasma cells; cords are not sinus lumens.",
    "sources": [
      "columbia-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-sinuses",
    "name": "Medullary sinuses",
    "stage": "micro",
    "step": 10,
    "text": "Lymph passes through medullary sinus spaces.",
    "detail": "These drainage spaces remain distinct from neighbouring cellular cords and from blood vessels.",
    "sources": [
      "leeds-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-efferent",
    "name": "Efferent lymphatic route",
    "stage": "micro",
    "step": 11,
    "text": "Efferent lymphatic vessels carry lymph away at the hilum.",
    "detail": "This is an exit route, not a measured connection to a complete body-wide lymphatic network.",
    "sources": [
      "leeds-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  },
  {
    "id": "ln-s-macrophage",
    "name": "Macrophage context",
    "stage": "micro",
    "step": 12,
    "text": "Macrophages can engulf material carried into the node.",
    "detail": "The illustrative cell represents a role, not a fixed cell location or a simulated immune response.",
    "sources": [
      "columbia-lymph"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.23.0"
  }
];
