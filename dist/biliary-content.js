export const biliaryStages=[
  {
    "id": "anatomy",
    "name": "Male gallbladder & duct surfaces",
    "title": "Five source elements. Explicit limits.",
    "scale": "Gross anatomy \u00b7 male BodyParts3D reference",
    "intro": "Explore gallbladder, cystic, common hepatic, right hepatic and left hepatic surfaces. Female geometry and a separately identified common bile duct are not supplied."
  },
  {
    "id": "micro",
    "name": "Bile routes & concentration",
    "title": "Production. Storage. Concentration.",
    "scale": "Biliary concepts \u00b7 original schematic",
    "intro": "The liver makes bile; the gallbladder stores and concentrates it. Separate storage/release directions and an epithelial concept do not simulate source flow or reconstructed duct joins."
  }
];
export const biliaryParts=[
  {
    "id": "gb-s-hepatic-bile",
    "name": "Hepatic bile production",
    "text": "The liver makes bile.",
    "detail": "The gallbladder receives bile for storage; it does not produce it.",
    "sources": [
      "niddk-digestion"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 1
  },
  {
    "id": "gb-s-common-hepatic",
    "name": "Common hepatic duct",
    "text": "The usual route collects liver bile into the common hepatic duct.",
    "detail": "Right and left hepatic ducts unite before this extrahepatic segment.",
    "sources": [
      "hopkins-biliary"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 2
  },
  {
    "id": "gb-s-cystic",
    "name": "Cystic duct",
    "text": "This branch links the gallbladder with the biliary route.",
    "detail": "Storage brings bile inward; release carries it outward at a different time. Arrows are qualitative.",
    "sources": [
      "glasgow-cystic"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 3
  },
  {
    "id": "gb-s-common-bile",
    "name": "Common bile duct",
    "text": "The usual common hepatic and cystic duct junction forms the common bile duct.",
    "detail": "This downstream route leads toward the duodenum; individual duct arrangements vary.",
    "sources": [
      "hopkins-biliary"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 4
  },
  {
    "id": "gb-s-lumen",
    "name": "Gallbladder lumen",
    "text": "Bile occupies the gallbladder\u2019s inner space.",
    "detail": "The lumen is the cavity bounded by the lining, not a layer of epithelial cells.",
    "sources": [
      "niddk-biliary",
      "columbia-gallbladder"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 5
  },
  {
    "id": "gb-s-storage-release",
    "name": "Storage and release",
    "text": "The gallbladder stores bile and releases it during digestion.",
    "detail": "Some liver bile can reach the intestine without first entering the gallbladder.",
    "sources": [
      "niddk-digestion"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 6
  },
  {
    "id": "gb-s-duodenum",
    "name": "Duodenal destination",
    "text": "The duodenum receives bile through the biliary tract.",
    "detail": "This destination marker does not reconstruct a junction with the pancreatic duct.",
    "sources": [
      "niddk-biliary"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 7
  },
  {
    "id": "gb-s-folds",
    "name": "Mucosal folds",
    "text": "The gallbladder lining forms large folds.",
    "detail": "These folds are tissue contours, not glands or individual microvilli.",
    "sources": [
      "columbia-gallbladder"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 8
  },
  {
    "id": "gb-s-epithelium",
    "name": "Columnar epithelium",
    "text": "A simple columnar epithelium borders the lumen.",
    "detail": "The lining and the bile-filled cavity are distinct targets.",
    "sources": [
      "columbia-gallbladder"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 9
  },
  {
    "id": "gb-s-microvilli",
    "name": "Apical microvilli",
    "text": "Small projections border the epithelial cells\u2019 luminal surface.",
    "detail": "Cellular microvilli differ in scale from mucosal folds.",
    "sources": [
      "columbia-gallbladder"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 10
  },
  {
    "id": "gb-s-water",
    "name": "Bile concentration",
    "text": "Water and electrolytes cross the lining as stored bile becomes concentrated.",
    "detail": "The cue shows a qualitative process, without transport rates or a measured fluid simulation.",
    "sources": [
      "pennstate-transport"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 11
  },
  {
    "id": "gb-s-lamina",
    "name": "Lamina propria",
    "text": "Connective tissue supports the folded epithelial lining.",
    "detail": "The supporting tissue contains vessels; no complete wall inventory is implied.",
    "sources": [
      "columbia-gallbladder"
    ],
    "stage": "micro",
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.21.0",
    "step": 12
  }
];
