export const testisStages=[
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Source anatomy. Explicit coverage.",
    "scale": "Gross geometry · source audit",
    "intro": "Inspect supplied source identities, specimen context and missing structures. Gross anatomy does not establish cell types, reproductive state or microscopic tissue."
  },
  {
    "id": "micro",
    "name": "Testicular tissue & cells",
    "title": "Supporting cells, germ cells and distinct boundaries.",
    "scale": "Tissue relationships · original concept",
    "intro": "Compare a generic tubular profile with an enlarged epithelial relationship example. Shapes and cell symbols are unscaled and unregistered, without fixed counts, cycle staging or fertility assessment."
  }
];
export const testisParts=[
  {
    "id": "te-s-capsule",
    "name": "Tunica albuginea",
    "text": "The tunica albuginea is the connective-tissue capsule surrounding the testis.",
    "detail": "It is distinct from the much smaller basal boundary around each seminiferous tubule. This concept does not reconstruct every testicular covering or a measured capsule thickness.",
    "sources": [
      "leeds-testis-capsule"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-tubule",
    "name": "Seminiferous tubule",
    "text": "A seminiferous tubule has a specialised germinal epithelium surrounding a lumen.",
    "detail": "The profile is a generic section through a tubular structure, not a source-traced tube, a complete duct route or a measured count of tubules.",
    "sources": [
      "yale-testis-organisation"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-basal-lamina",
    "name": "Tubular basal lamina",
    "text": "The basal lamina supports the outer edge of the seminiferous epithelium.",
    "detail": "This extracellular boundary is distinct from junctions between Sertoli cells. It must not be presented as the Sertoli junctional blood–testis barrier.",
    "sources": [
      "buffalo-testis-interstitium"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-myoid",
    "name": "Peritubular myoid cell",
    "text": "Peritubular myoid cells lie outside the seminiferous epithelial basal boundary.",
    "detail": "They are contractile supporting cells around tubules. Their symbols are separate from Sertoli cells within the epithelium; no contraction or fluid transport is simulated.",
    "sources": [
      "columbia-testis-cells"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-sertoli",
    "name": "Sertoli supporting cell",
    "text": "A Sertoli cell extends from the basal boundary to the lumen and supports developing germ cells.",
    "detail": "Its shaped cytoplasm surrounds germ-cell examples in pockets. The drawing represents this continuous support without assigning a fixed number of cells to each Sertoli cell.",
    "sources": [
      "leeds-sertoli-boundary"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-junction",
    "name": "Sertoli–Sertoli junction",
    "text": "Junctions between neighbouring Sertoli cells form the principal epithelial blood–testis barrier.",
    "detail": "They separate basal and adluminal compartments within the epithelium. The illustrated contact is above, and distinct from, the tubular basal lamina; no permeability measurement is supplied.",
    "sources": [
      "leeds-sertoli-boundary"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-spermatogonium",
    "name": "Spermatogonium",
    "text": "Spermatogonia are germ cells in the basal compartment of the seminiferous epithelium.",
    "detail": "The example lies near the basal lamina, below the Sertoli junctional boundary. It is not a source cell count, stem-cell census or complete subtype classification.",
    "sources": [
      "columbia-testis-cells"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-spermatocyte",
    "name": "Primary spermatocyte concept",
    "text": "A primary spermatocyte is a developing germ-cell type within the seminiferous epithelium.",
    "detail": "Its illustrative position distinguishes it from basal spermatogonia and more luminal spermatid examples. No chromosome count, meiotic substage, complete developmental sequence or cycle timing is assigned.",
    "sources": [
      "duke-testis-relationships"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-spermatid",
    "name": "Spermatid concept",
    "text": "Spermatids are later germ-cell forms found toward the luminal part of the seminiferous epithelium.",
    "detail": "A spermatid example is distinct from a released sperm cell. Cell shape and position are selected relationships, not a fixed radial conveyor or a whole-tubule stage.",
    "sources": [
      "columbia-testis-cells"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-lumen",
    "name": "Seminiferous lumen",
    "text": "The lumen is the central space bordered by the seminiferous epithelium.",
    "detail": "It is a space rather than a supporting-cell layer. This diagram does not supply a measured fluid volume, sperm output or verified connection to the complete duct system.",
    "sources": [
      "yale-testis-organisation"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-interstitium",
    "name": "Testicular interstitium",
    "text": "Interstitial connective tissue lies between seminiferous tubules and contains Leydig cells and blood vessels.",
    "detail": "The vascular symbols remain outside the tubular basal boundary. They do not reconstruct a vascular tree, measure perfusion or show blood entering the seminiferous lumen.",
    "sources": [
      "buffalo-testis-interstitium"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  },
  {
    "id": "te-s-leydig",
    "name": "Leydig cell",
    "text": "Leydig cells are interstitial endocrine cells that produce testosterone.",
    "detail": "They lie outside the tubules, unlike the Sertoli support cells within the epithelium. No measured secretion, hormone-feedback circuit, puberty stage or fertility prediction is supplied.",
    "sources": [
      "duke-testis-relationships"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.32.0"
  }
];
