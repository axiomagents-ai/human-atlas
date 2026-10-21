// Original schematic explanations; separate from the organ source geometry.
export const liverStages=[
  {
    "id": "anatomy",
    "name": "Liver source surfaces",
    "title": "A surface is not a segment volume.",
    "scale": "Gross anatomy \u00b7 separate HRA references",
    "intro": "Explore the capsule, source-named segment patches, surface regions and ligaments. Alternate views preserve the source and keep unresolved identities visible."
  },
  {
    "id": "micro",
    "name": "Blood, bile & liver cells",
    "title": "Two blood supplies. A separate bile route.",
    "scale": "Microcirculation \u00b7 original concept",
    "intro": "Two blood supplies meet in liver sinusoids. Hepatocytes also make bile, which leaves through a separate network. This portal-to-central strip is an explanatory relationship map, not a measured tissue section."
  }
];
export const hepaticParts=[
  {
    "id": "lv-s-portal",
    "name": "Portal venous branch",
    "text": "A portal vein branch brings blood from the digestive organs into the liver's microcirculation.",
    "detail": "Its blood enters sinusoids alongside arterial inflow. This branch symbol represents an inlet, not a reconstructed vascular connection.",
    "sources": [
      "basel-human-liver"
    ],
    "step": 1,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-artery",
    "name": "Hepatic arterial branch",
    "text": "A hepatic artery branch supplies oxygenated blood to the liver.",
    "detail": "Arterial and portal venous supplies feed the sinusoidal network. Colour and arrow width do not quantify oxygen content or the contribution of either supply.",
    "sources": [
      "basel-human-liver"
    ],
    "step": 2,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-sinusoid",
    "name": "Hepatic sinusoid",
    "text": "A sinusoid is a small blood channel beside the liver cells.",
    "detail": "Blood from the two supplies passes through the sinusoidal network toward central venous drainage. The channel is schematic, without measured dimensions.",
    "sources": [
      "basel-human-liver",
      "columbia-liver"
    ],
    "step": 3,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-central",
    "name": "Central venous outlet",
    "text": "Central veins collect blood leaving the sinusoids.",
    "detail": "Drainage continues through collecting veins toward the hepatic veins. This outlet is not a bile duct or the source of the bile pathway.",
    "sources": [
      "columbia-liver"
    ],
    "step": 4,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-hepatocyte",
    "name": "Hepatocytes",
    "text": "Hepatocytes are liver cells arranged in plates next to the sinusoids.",
    "detail": "Their surface facing blood exchange differs from their bile-secreting surface. The cell symbols show this relationship, without reproducing a tissue section.",
    "sources": [
      "aasld-liver",
      "columbia-liver"
    ],
    "step": 5,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-canaliculi",
    "name": "Bile canaliculi",
    "text": "Tiny channels between neighbouring hepatocytes collect bile secreted by those cells.",
    "detail": "Canaliculi lead toward canals of Hering and portal-area ductules. They are separate from blood channels; the drawing abbreviates this branching drainage network.",
    "sources": [
      "leeds-hepatocyte"
    ],
    "step": 6,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-duct",
    "name": "Portal bile duct",
    "text": "A bile duct near a portal tract receives bile through the smaller drainage passages.",
    "detail": "This is a duct lined by biliary epithelial cells. It carries bile, while the nearby portal venous and arterial branches carry blood.",
    "sources": [
      "aasld-liver"
    ],
    "step": 7,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-endothelium",
    "name": "Sinusoidal endothelium",
    "text": "Specialized endothelial cells line the sinusoidal blood channel.",
    "detail": "Their fenestrations support exchange between blood plasma and the perisinusoidal region. This simplified boundary is not a measured continuous basement membrane.",
    "sources": [
      "basel-human-liver",
      "leeds-hepatocyte"
    ],
    "step": 8,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-kupffer",
    "name": "Kupffer cell",
    "text": "Kupffer cells are resident macrophages associated with the blood-facing side of liver sinusoids.",
    "detail": "They take up material from blood, including microbes and ageing red blood cells. They do not form a continuous vessel lining.",
    "sources": [
      "nlm-kupffer"
    ],
    "step": 9,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-disse",
    "name": "Space of Disse",
    "text": "The space of Disse lies between sinusoidal endothelium and hepatocytes.",
    "detail": "Plasma exchange occurs here, next to hepatocyte microvilli. This is not a second blood lumen or a bile channel; blood cells remain in the sinusoid.",
    "sources": [
      "leeds-hepatocyte"
    ],
    "step": 10,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-stellate",
    "name": "Hepatic stellate cell",
    "text": "Hepatic stellate cells occupy the perisinusoidal space beside hepatocytes and endothelial cells.",
    "detail": "In normal liver they store vitamin A. A single star-shaped symbol indicates this cell type without describing disease, density or a complete cell inventory.",
    "sources": [
      "nlm-stellate",
      "columbia-liver"
    ],
    "step": 11,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-blood-route",
    "name": "Blood direction",
    "text": "Blood travels from portal-area inflow through sinusoids toward central venous outflow.",
    "detail": "The arrow records overall direction. It does not simulate velocity, oxygen gradients, pressure or functional acinar zones.",
    "sources": [
      "aasld-liver",
      "columbia-liver"
    ],
    "step": 12,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  },
  {
    "id": "lv-s-bile-route",
    "name": "Bile direction",
    "text": "Bile moves from hepatocytes through canaliculi toward portal-area bile ducts.",
    "detail": "This overall direction opposes sinusoidal blood drainage. Bile is secreted by hepatocytes throughout the network; the central vein does not produce or supply it.",
    "sources": [
      "leeds-hepatocyte",
      "aasld-liver"
    ],
    "step": 13,
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.16.0"
  }
];
