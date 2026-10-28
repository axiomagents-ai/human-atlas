export const tissueParts=[
  {
    "id": "dt-crown",
    "stage": "tooth",
    "name": "Anatomical crown",
    "plain": "The enamel-covered part of a tooth.",
    "detail": "The anatomical crown is defined by its covering, rather than by the changing visible gum margin. This simplified single-root example does not identify a numbered tooth or any member of the grouped source meshes.",
    "sources": [
      "dt-leeds"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-root",
    "stage": "tooth",
    "name": "Root",
    "plain": "The root has a cementum-covered outer surface.",
    "detail": "Crown and root are regions of a tooth, not two tissue types. Shape, length and number of roots vary; the selected drawing is a generic single-root profile.",
    "sources": [
      "dt-leeds"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-enamel",
    "stage": "tooth",
    "name": "Enamel",
    "plain": "Enamel covers the anatomical crown.",
    "detail": "The pale outer crown covering is enamel. Its drawn thickness and contour are illustrative, without measured composition, wear, disease or source-registered enamel geometry.",
    "sources": [
      "dt-leeds"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-dentin",
    "stage": "tooth",
    "name": "Dentin",
    "plain": "Dentin forms much of the tooth around its pulp tissue.",
    "detail": "Dentin continues through crown and root. It is distinct from the enamel or cementum at the outside and the soft pulp tissue on its inside. Tubules and cells are not shown at this scale.",
    "sources": [
      "dt-leeds"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-pulp",
    "stage": "tooth",
    "name": "Pulp tissue",
    "plain": "Soft connective tissue occupies the pulp space.",
    "detail": "The pink region represents pulp tissue, which includes vessels and nerves. The containing pulp space is not an extra tissue layer or an empty normal cavity. No measured root-canal or neurovascular anatomy is mapped here; apical entry detail is omitted.",
    "sources": [
      "dt-leeds"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-cementum",
    "stage": "tooth",
    "name": "Cementum",
    "plain": "Cementum covers root dentin.",
    "detail": "This root covering differs from enamel on the crown. A separate support enlargement shows its relationship with periodontal ligament and alveolar bone. Thickness and attachment details are illustrative.",
    "sources": [
      "dt-leeds",
      "dt-mcgill"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-preparation",
    "stage": "tooth",
    "name": "Preparation-related enamel gap",
    "plain": "Enamel can be removed during preparation of a histological section.",
    "detail": "In the cited McGill section, a chelating agent removed enamel. A resulting gap is a preparation finding, not evidence that the living tooth lacked enamel. The main schematic intentionally shows enamel present.",
    "sources": [
      "dt-mcgill"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-root-surface",
    "stage": "support",
    "name": "Root cementum · separate detail",
    "plain": "A new enlargement selects the cementum side of root support.",
    "detail": "This flat strip represents root cementum at an attachment interface. It is not a surface cut from the grouped 3D teeth and has no measured width or independently registered attachment points.",
    "sources": [
      "dt-leeds",
      "dt-mcgill"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-pdl",
    "stage": "support",
    "name": "Periodontal ligament",
    "plain": "Connective tissue links the root context to alveolar bone.",
    "detail": "The illustrated collagen bundles run between root cementum and alveolar bone. The ligament is tissue, not an empty gap. Bundle numbers, directions and spacing are selected teaching choices, not a complete fibre classification.",
    "sources": [
      "dt-leeds",
      "dt-mcgill"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-alveolar-bone",
    "stage": "support",
    "name": "Alveolar bone",
    "plain": "Alveolar bone forms part of tooth support.",
    "detail": "Bone is distinct from root cementum and the intervening periodontal ligament. The uniform block is a schematic tissue region, not a trabecular or osteonal reconstruction.",
    "sources": [
      "dt-mcgill",
      "dt-nlm-periodontium"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-epithelium",
    "stage": "support",
    "name": "Gingival epithelium",
    "plain": "A selected gum surface has stratified squamous epithelium.",
    "detail": "This is a separate gingival mucosa enlargement, not a fabricated attachment to the root above. Keratinization differs among gingival surfaces; no universal oral, sulcular or junctional pattern is assigned.",
    "sources": [
      "dt-uzh"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  },
  {
    "id": "dt-lamina-propria",
    "stage": "support",
    "name": "Gingival lamina propria",
    "plain": "Connective tissue supports the gingival epithelium.",
    "detail": "The underlying lamina propria is different from the periodontal ligament at the root-to-bone interface. Layer thickness and the simplified boundary shape are not measurements.",
    "sources": [
      "dt-uzh"
    ],
    "reviewStatus": "draft",
    "expertReviewer": null,
    "contentVersion": "0.48.0"
  }
];
export const tissueStages=[{id:"tooth",name:"Tooth tissues",title:"Separate a tooth region from a tissue."},{id:"support",name:"Root & gum support",title:"Change to two separate support details."}];
