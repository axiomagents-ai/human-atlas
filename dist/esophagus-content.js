export const esophagusStages=[
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Esophagus. Source surface first.",
    "scale": "Gross anatomy · constructed male BodyParts3D reference",
    "intro": "Inspect the existing esophagus surface and same-source stomach context. No source wall layers, sphincters or internal lumen are segmented."
  },
  {
    "id": "wall",
    "name": "Wall relationships",
    "title": "A layered wall. Distinct muscle layers.",
    "scale": "Selected wall plan · original unscaled schematic",
    "intro": "Follow the wall from luminal space to outer covering. Keep mucosa, submucosa and muscularis externa distinct; muscle and covering vary by region."
  },
  {
    "id": "epithelium",
    "name": "Epithelial cells",
    "title": "Many cell layers. One lining.",
    "scale": "Epithelial enlargement · original unscaled schematic",
    "intro": "Compare basal, suprabasal and flattened nucleated surface cells. The basement membrane is extracellular support, separate from the basal cells."
  }
];
export const esophagusParts=[
  {
    "id": "es-s-lumen",
    "name": "Luminal space",
    "stage": "wall",
    "text": "The lumen is the space through which swallowed material passes.",
    "detail": "The space is distinct from the lining and surrounding tissues. Its size and shape vary with section and state; this drawing establishes no source lumen or patency.",
    "sources": [
      "es-columbia",
      "es-minnesota"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 1
  },
  {
    "id": "es-s-lining",
    "name": "Stratified squamous lining",
    "stage": "wall",
    "text": "The human esophageal lining normally has many layers of squamous epithelial cells without a surface keratin layer.",
    "detail": "Nonkeratinized stratified squamous epithelium is part of the mucosa. The epithelial enlargement is a separate drawing, without measured thickness or a fixed cell inventory.",
    "sources": [
      "es-columbia",
      "es-leeds"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 2
  },
  {
    "id": "es-s-lamina",
    "name": "Lamina propria",
    "stage": "wall",
    "text": "Connective tissue supports the epithelial lining.",
    "detail": "Together, epithelium, lamina propria and muscularis mucosae form the mucosa. Lamina propria is distinct from the deeper submucosa. Papillae and fine vessels are not reconstructed here.",
    "sources": [
      "es-leeds",
      "es-minnesota"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 3
  },
  {
    "id": "es-s-mucosa-muscle",
    "name": "Muscularis mucosae",
    "stage": "wall",
    "text": "A thin smooth-muscle layer belongs to the mucosa.",
    "detail": "This layer is separate from the much thicker muscularis externa. This selected wall plan supplies no measured thickness, uniform extent or contraction model.",
    "sources": [
      "es-columbia",
      "es-leeds"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 4
  },
  {
    "id": "es-s-submucosa",
    "name": "Submucosa",
    "stage": "wall",
    "text": "Supporting connective tissue lies outside the muscularis mucosae.",
    "detail": "It contains vessels, nerves and esophageal glands. Only a selected gland-and-duct relationship is drawn; no complete vascular or neural network is reconstructed.",
    "sources": [
      "es-columbia",
      "es-minnesota"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 5
  },
  {
    "id": "es-s-glands",
    "name": "Submucosal gland & duct",
    "stage": "wall",
    "text": "Esophageal glands in the submucosa release mucus through ducts toward the lumen.",
    "detail": "The gland body, its duct and its secretion are distinct. A schematic duct crosses the mucosa; branch number, gland density and secretion rate are not measured. Selected mucosal glands near the ends of the esophagus are outside this drawing.",
    "sources": [
      "es-columbia",
      "es-leeds",
      "es-duke-2015"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 6
  },
  {
    "id": "es-s-externa",
    "name": "Muscularis externa",
    "stage": "wall",
    "text": "Outer muscle has inner circular and outer longitudinal layers; its muscle composition varies along the esophagus.",
    "detail": "The upper region is mainly skeletal muscle, the middle region mixed skeletal and smooth muscle, and the lower region mainly smooth muscle. This is a qualitative regional teaching summary, not exact thirds or a source-registered map.",
    "sources": [
      "es-columbia",
      "es-minnesota"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 7
  },
  {
    "id": "es-s-outer",
    "name": "Adventitial covering",
    "stage": "wall",
    "text": "An outer connective-tissue covering attaches much of the esophagus to surrounding tissues.",
    "detail": "Adventitia predominates. The short abdominal portion has serosal covering. This selected adventitial wall plan is not universal along the entire organ, and source geometry does not segment either covering.",
    "sources": [
      "es-unam",
      "es-duke-2015"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 8
  },
  {
    "id": "es-s-sheet",
    "name": "One stratified epithelial sheet",
    "stage": "epithelium",
    "text": "Several cell layers together form one lining.",
    "detail": "Stratified refers to the layered epithelium. This enlargement is a separate qualitative concept, without a measured number of layers, fixed cell ratios or a patient-specific section.",
    "sources": [
      "es-columbia",
      "es-leeds"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 9
  },
  {
    "id": "es-s-basal",
    "name": "Basal epithelial cells",
    "stage": "epithelium",
    "text": "Deeper epithelial cells lie next to the supporting basement membrane.",
    "detail": "Basal cells contribute to renewal of the lining. Cell symbols indicate position and renewal context only; no lineage tree, stem-cell marker panel, migration speed or turnover clock is supplied.",
    "sources": [
      "es-leeds"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 10
  },
  {
    "id": "es-s-suprabasal",
    "name": "Suprabasal cell examples",
    "stage": "epithelium",
    "text": "Cells above the basal layer form part of the layered lining.",
    "detail": "The selected polygonal cells bridge the deeper and flatter superficial examples. The drawing gives no fixed maturation trajectory, cell count or state classification.",
    "sources": [
      "es-columbia",
      "es-leeds"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 11
  },
  {
    "id": "es-s-surface",
    "name": "Flattened superficial cells",
    "stage": "epithelium",
    "text": "Cells at the free surface are flattened and retain nuclei in this nonkeratinized lining.",
    "detail": "No surface keratin sheet is drawn. These human normal-lining concepts are separate from disease, metaplasia and the simple columnar gastric lining beyond the esophagogastric transition.",
    "sources": [
      "es-columbia",
      "es-minnesota",
      "es-duke-2015"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 12
  },
  {
    "id": "es-s-basement",
    "name": "Basement membrane",
    "stage": "epithelium",
    "text": "An extracellular supporting boundary lies between epithelial cells and connective tissue.",
    "detail": "It is distinct from the basal cells themselves. The line is illustrative; it does not resolve basement-membrane ultrastructure, molecular composition or calibrated thickness.",
    "sources": [
      "es-leeds-basal"
    ],
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.41.0",
    "step": 13
  }
];
