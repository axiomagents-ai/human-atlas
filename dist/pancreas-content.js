export const pancreasStages=[
  {
    "id": "anatomy",
    "name": "Pancreatic source regions",
    "title": "Five regions in each reference.",
    "scale": "Gross anatomy \u00b7 separate HRA references",
    "intro": "Select head, neck, body, tail or uncinate process. Source names and coordinates remain explicit; no microscopic structures are registered to these surfaces."
  },
  {
    "id": "micro",
    "name": "Digestion & hormone release",
    "title": "One gland. Two destinations.",
    "scale": "Cell relationships \u00b7 original concept",
    "intro": "Acinar and duct secretion reaches the intestine through ducts. Islet hormones enter blood. These are separate routes in an original relationship map."
  }
];
export const pancreaticParts=[
  {
    "id": "pc-s-acinar",
    "name": "Acinar cells",
    "text": "Acinar cells produce digestive enzyme proteins and release them into a small acinar lumen.",
    "detail": "Cells surround a small lumen. Symbols are illustrative, without a measured count or tissue section.",
    "sources": [
      "columbia-pancreas",
      "niddk-pancreas-functions"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 1
  },
  {
    "id": "pc-s-centroacinar",
    "name": "Centroacinar cells",
    "text": "Centroacinar cells mark the beginning of the small duct within an acinus.",
    "detail": "They form the initial duct system and differ from enzyme-producing acinar cells.",
    "sources": [
      "columbia-pancreas"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 2
  },
  {
    "id": "pc-s-duct-cell",
    "name": "Duct epithelial cells",
    "text": "Cells lining pancreatic ducts contribute fluid and bicarbonate to the digestive secretion.",
    "detail": "The epithelial wall is distinct from its internal fluid space. Small-duct levels are simplified here.",
    "sources": [
      "duke-pancreas"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 3
  },
  {
    "id": "pc-s-bicarbonate",
    "name": "Bicarbonate-rich fluid",
    "text": "Bicarbonate in pancreatic juice helps neutralize acidic contents arriving in the duodenum.",
    "detail": "This contribution differs from enzyme proteins; no concentration, pH or secretion rate is calculated.",
    "sources": [
      "leeds-pancreas"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 4
  },
  {
    "id": "pc-s-duct-lumen",
    "name": "Pancreatic duct lumen",
    "text": "The duct lumen carries digestive secretions toward the small intestine.",
    "detail": "The fluid space is separate from duct epithelium and blood. This is no reconstructed lumen.",
    "sources": [
      "duke-pancreas",
      "niddk-pancreas-functions"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 5
  },
  {
    "id": "pc-s-duodenum",
    "name": "Duodenal destination",
    "text": "Pancreatic digestive juice reaches the duodenum, the first part of the small intestine.",
    "detail": "The destination omits papillae, sphincters and bile-duct anatomy; no digestive activation sequence is simulated.",
    "sources": [
      "niddk-pancreas-functions"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 6
  },
  {
    "id": "pc-s-exocrine-route",
    "name": "Exocrine route",
    "text": "Exocrine secretion travels through a duct system to the intestine.",
    "detail": "Acinar and duct contributions share a digestive destination; islet hormones take the blood route below.",
    "sources": [
      "niddk-pancreas-functions"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 7
  },
  {
    "id": "pc-s-islet",
    "name": "Pancreatic islet",
    "text": "An islet is a group of endocrine cells associated with a rich capillary network.",
    "detail": "The grouping specifies no human cell positions, proportions, anatomical capsule or complete cell inventory.",
    "sources": [
      "columbia-islets"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 8
  },
  {
    "id": "pc-s-beta",
    "name": "Beta cell \u00b7 insulin",
    "text": "Beta cells release insulin, a hormone involved in how the body uses and stores nutrients.",
    "detail": "Insulin helps regulate blood glucose. No glucose threshold, treatment or hormonal response is calculated.",
    "sources": [
      "niddk-pancreatic-hormones",
      "columbia-islets"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 9
  },
  {
    "id": "pc-s-alpha",
    "name": "Alpha cell \u00b7 glucagon",
    "text": "Alpha cells release glucagon, which signals the liver to release glucose into blood.",
    "detail": "This normal signal does not calculate a glucose change or specify a universal human-islet pattern.",
    "sources": [
      "niddk-pancreatic-hormones"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 10
  },
  {
    "id": "pc-s-capillary",
    "name": "Islet capillary blood",
    "text": "The islet capillary network receives hormones for transport in blood.",
    "detail": "Blood and duct lumen are distinct destinations. Vessel density and perfusion are not measured.",
    "sources": [
      "leeds-pancreas"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 11
  },
  {
    "id": "pc-s-endocrine-route",
    "name": "Endocrine route",
    "text": "Endocrine cells release hormones toward nearby capillaries, rather than into a digestive duct.",
    "detail": "Local islet interactions, circulation and glucose regulation are not simulated.",
    "sources": [
      "leeds-pancreas"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.17.0",
    "step": 12
  }
];
