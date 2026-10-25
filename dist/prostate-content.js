export const prostateStages = [
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Source anatomy. Explicit coverage.",
    "scale": "Gross geometry · source audit",
    "intro": "Inspect actual source identities, reference provenance, frame and missing structures. Supplied regions do not establish microscopic gland/cell boundaries, histological zone registration or physiological function."
  },
  {
    "id": "micro",
    "name": "Prostate tissue & cells",
    "title": "Glandular lining. Fibromuscular support.",
    "scale": "Tissue relationships · original concept",
    "intro": "Compare a generic branching gland concept with a separate secretory/basal-cell example. Shapes are unscaled and unregistered, without a zone map, secretion measurement or clinical interpretation."
  }
];
export const prostateParts = [
  {
    "id": "pr-s-gland",
    "name": "Tubuloalveolar gland concept",
    "text": "Prostatic glandular tissue contains branching tubular and alveolar secretory structures.",
    "detail": "This selected relationship is separate from the gross source surfaces. Its branches and profiles do not count whole glands, trace a source section or assign a prostate zone.",
    "sources": [
      "pr-columbia-glands",
      "pr-yale-tissue"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-lumen",
    "name": "Glandular lumen",
    "text": "A glandular lumen is the space bordered by the apical epithelial surface.",
    "detail": "The pale area is a space for secretory contents rather than a cell or stromal layer. Its outline supplies no source patency, fluid volume, pressure or output measurement.",
    "sources": [
      "pr-minnesota-cells"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-epithelium",
    "name": "Variable glandular epithelium",
    "text": "Prostatic glandular lining can appear cuboidal, columnar or pseudostratified.",
    "detail": "The enlarged strip is one selected secretory/basal-cell relationship. Epithelial height, folding and basal-cell coverage are not fixed for every gland or inferred from the source model.",
    "sources": [
      "pr-columbia-glands",
      "pr-duke-stroma"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-secretory",
    "name": "Luminal secretory cell",
    "text": "Luminal epithelial cells face the gland lumen and contribute prostatic secretion.",
    "detail": "The apical face borders luminal space. Selected basal cells occupy the epithelial base beneath or beside luminal cells; the illustration does not force every luminal cell to reach the basal lamina or assign cell proportions.",
    "sources": [
      "pr-leeds-secretion"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-basal",
    "name": "Basal epithelial cell",
    "text": "Small basal cells lie at the base of the prostatic glandular epithelium.",
    "detail": "The selected short cell is epithelial, not an external smooth-muscle cell or a salivary-type myoepithelial cell. Its position and coverage are illustrative; no continuous basal-cell sheet, stem-cell lineage or diagnostic rule is supplied.",
    "sources": [
      "pr-minnesota-cells",
      "pr-toronto-basal"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-polarity",
    "name": "Apical and basal orientation",
    "text": "The apical epithelial face borders the lumen; the basal side faces underlying support.",
    "detail": "This selected orientation separates a cell surface from the lumen and stroma. It is not a calibrated direction or rate of molecular secretion.",
    "sources": [
      "pr-leeds-polarity"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-basal-lamina",
    "name": "Epithelial basal lamina",
    "text": "The basal lamina is extracellular support beneath the epithelial sheet.",
    "detail": "It lies between epithelial cells and underlying connective tissue. Keep it distinct from basal cells and stromal muscle; its drawn thickness and composition are not measured.",
    "sources": [
      "pr-leeds-basal-lamina"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-stroma",
    "name": "Fibromuscular stroma",
    "text": "The tissue between prostatic glands combines connective tissue and smooth muscle.",
    "detail": "This supporting compartment is outside the glandular epithelial boundary. It is not a second luminal space, a complete vascular or neural map, or a source-defined anatomical zone.",
    "sources": [
      "pr-duke-stroma"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-connective",
    "name": "Stromal connective tissue",
    "text": "Fibroelastic connective tissue supports the glandular structures.",
    "detail": "Selected fibre and stromal symbols illustrate support outside the epithelial basal boundary. They do not count fibroblasts, measure fibre composition or reconstruct a vascular tree.",
    "sources": [
      "pr-columbia-glands"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-muscle",
    "name": "Stromal smooth muscle",
    "text": "Smooth-muscle bundles intermingle with the connective tissue between prostatic glands.",
    "detail": "The spindle-shaped symbols represent muscle distinct from basal epithelial cells. They are not arranged as a universal concentric three-coat duct wall, and no contraction, force or expulsion is simulated.",
    "sources": [
      "pr-duke-stroma",
      "pr-toronto-basal"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-duct",
    "name": "Glandular excretory duct concept",
    "text": "Prostatic glandular secretions reach the prostatic urethra through ducts.",
    "detail": "This is a qualitative gland-to-outlet relationship. It is not the ductus deferens or an ejaculatory duct, and the schematic does not verify a connected patent route in any gross source model.",
    "sources": [
      "pr-minnesota-cells"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  },
  {
    "id": "pr-s-secretion",
    "name": "Contribution to seminal fluid",
    "text": "Prostatic secretory cells produce fluid that contributes to semen.",
    "detail": "This fluid contribution is separate from sperm production. The uncounted content symbols supply no composition percentage, measured secretion rate, hormone output, fertility or clinical assessment.",
    "sources": [
      "pr-leeds-secretion",
      "pr-yale-tissue"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.35.0"
  }
];
