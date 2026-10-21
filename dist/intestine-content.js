export const intestineStages=[
  {
    "id": "anatomy",
    "name": "Intestinal source surfaces",
    "title": "Separate references. Explicit identities.",
    "scale": "Gross anatomy \u00b7 separate HRA references",
    "intro": "Explore supplied duodenal regions, jejunum and ileum. Qualified fields and missing counterparts remain explicit; microscopic structures are not registered to these surfaces."
  },
  {
    "id": "micro",
    "name": "Lining & absorption",
    "title": "A folded lining. Two transport routes.",
    "scale": "Mucosal concepts \u00b7 original schematic",
    "intro": "Compare folds, villi and microvilli, then follow selected nutrient examples across the lining toward blood or lymph. These are separate, illustrative structural levels."
  }
];
export const intestinalParts=[
  {
    "id": "si-s-lumen",
    "name": "Intestinal lumen",
    "text": "Food-derived material occupies this space inside the intestine.",
    "detail": "The lumen is a space beside the epithelium, not a cell or blood vessel. Digestion precedes absorption across the lining.",
    "sources": [
      "niddk-digestion"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 1
  },
  {
    "id": "si-s-fold",
    "name": "Circular fold",
    "text": "A larger fold of the intestinal lining adds surface for absorption.",
    "detail": "A plica circularis includes mucosa and a submucosal core. It is a different structural scale from a villus or microvillus.",
    "sources": [
      "siu-lacteals",
      "leeds-small-intestine"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 2
  },
  {
    "id": "si-s-villus",
    "name": "Intestinal villus",
    "text": "A small projection of mucosa extends toward the intestinal lumen.",
    "detail": "A multicellular mucosal projection with an epithelial covering and connective-tissue core; microvilli belong to individual cells.",
    "sources": [
      "duke-gi-tract",
      "leeds-small-intestine"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 3
  },
  {
    "id": "si-s-crypt",
    "name": "Intestinal crypt",
    "text": "A gland extends down between the villi.",
    "detail": "Its epithelial lining surrounds a lumen; gland, space and cells are distinct.",
    "sources": [
      "duke-gi-tract",
      "leeds-small-intestine"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 4
  },
  {
    "id": "si-s-enterocyte",
    "name": "Enterocyte",
    "text": "An absorptive epithelial cell helps take up nutrients from the gut lumen.",
    "detail": "The lumen-facing surface has microvilli; the opposite side faces tissue. Uptake is simplified.",
    "sources": [
      "duke-gi-tract",
      "niddk-intestinal-stem-cells"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 5
  },
  {
    "id": "si-s-brush-border",
    "name": "Microvillus brush border",
    "text": "Tiny projections on an enterocyte increase its absorptive surface.",
    "detail": "Microvilli are parts of a cell surface. A villus is a larger mucosal projection made of many cells and connective tissue. No measured dimensions are drawn.",
    "sources": [
      "leeds-microvilli"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 6
  },
  {
    "id": "si-s-goblet",
    "name": "Goblet cell",
    "text": "This epithelial cell secretes protective mucus.",
    "detail": "Goblet cells occur among absorptive cells. The symbol identifies a cell type without specifying its proportion or a complete mucus layer.",
    "sources": [
      "columbia-small-intestine",
      "niddk-intestinal-stem-cells"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 7
  },
  {
    "id": "si-s-paneth",
    "name": "Paneth cell",
    "text": "Cells near the crypt base contribute antibacterial secretions.",
    "detail": "Paneth cells release substances including lysozyme. They are secretory epithelial cells, not absorptive villi or circulating immune cells.",
    "sources": [
      "columbia-small-intestine"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 8
  },
  {
    "id": "si-s-stem",
    "name": "Crypt stem and progenitor context",
    "text": "Cells in the crypt help renew the intestinal epithelial lining.",
    "detail": "This example marks renewal context, not a fixed human stem-cell arrangement, marker panel, migration simulation or turnover clock.",
    "sources": [
      "niddk-intestinal-stem-cells",
      "duke-gi-tract"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 9
  },
  {
    "id": "si-s-lamina",
    "name": "Lamina propria",
    "text": "Connective tissue beneath the epithelium supports the villus.",
    "detail": "Blood and lymphatic channels occupy the villus core. Tissue components are simplified.",
    "sources": [
      "duke-gi-tract",
      "siu-lacteals"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 10
  },
  {
    "id": "si-s-blood",
    "name": "Blood capillary route",
    "text": "Blood carries absorbed nutrients such as simple sugars and amino acids toward the liver.",
    "detail": "This route is distinct from intestinal lymph. Examples illustrate transport destinations, not a rule covering every nutrient or a measured flow.",
    "sources": [
      "niddk-digestion",
      "siu-lacteals"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 11
  },
  {
    "id": "si-s-lacteal",
    "name": "Lacteal and lymph route",
    "text": "A lacteal is a lymphatic channel within a villus.",
    "detail": "Dietary lipid packaged as chylomicrons enters intestinal lymphatic drainage. This is not a blood capillary and is not the route for every fat-derived molecule.",
    "sources": [
      "siu-lacteals"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.18.0",
    "step": 12
  }
];
