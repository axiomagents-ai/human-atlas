export const spinalStages=[
  {
    "id": "anatomy",
    "name": "Source anatomy",
    "title": "Source anatomy. Explicit coverage.",
    "scale": "Gross geometry · source audit",
    "intro": "Inspect the available reference, original labels and missing structures. Gross surfaces do not establish internal tissue or neural connectivity."
  },
  {
    "id": "micro",
    "name": "Cord tissue & routes",
    "title": "Gray matter, white matter and neural routes.",
    "scale": "Neural organisation · original concept",
    "intro": "Separate inner gray matter, surrounding white matter, sensory entry, motor exit and long-route direction. The schematic is generic, unscaled and unregistered to gross geometry; it is not a complete reflex circuit."
  }
];
export const spinalParts=[
  {
    "id": "sc-s-gray",
    "name": "Spinal gray matter",
    "text": "The inner gray matter includes neuronal cell bodies, dendrites and glia.",
    "detail": "Its outline changes along the cord; this generic shape has no measured proportions.",
    "sources": [
      "leeds-spinal-tissue"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-white",
    "name": "Spinal white matter",
    "text": "White matter surrounds the central gray matter and contains many myelinated axons.",
    "detail": "Tissue colours are teaching colours, not a staining result or a tract reconstruction.",
    "sources": [
      "leeds-spinal-tissue"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-dorsal-horn",
    "name": "Dorsal horn",
    "text": "Dorsal gray matter receives and processes sensory input.",
    "detail": "Dorsal means posterior here. This is distinct from the dorsal root outside the cord.",
    "sources": [
      "uth-spinal-anatomy"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-ventral-horn",
    "name": "Ventral horn",
    "text": "Ventral gray matter contains motor neurons whose axons reach skeletal muscle.",
    "detail": "Ventral means anterior here. A horn is gray matter; a root is an axon route.",
    "sources": [
      "uth-spinal-anatomy"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-central-canal",
    "name": "Central-canal concept",
    "text": "Ependymal cells line the spinal central canal.",
    "detail": "The drawn opening is an anatomical concept, not evidence of lumen patency, continuity or size in a source model.",
    "sources": [
      "yale-spinal-ependymal"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-dorsal-root",
    "name": "Dorsal root · sensory entry",
    "text": "Sensory afferent axons enter the cord through a dorsal root.",
    "detail": "The arrow indicates travel toward the CNS. It does not specify a complete sensory pathway.",
    "sources": [
      "yale-spinal-cord"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-ganglion",
    "name": "Dorsal root ganglion",
    "text": "Sensory neuron cell bodies lie in the dorsal root ganglion.",
    "detail": "A pseudounipolar neuron has peripheral and central branches; its soma is outside the cord.",
    "sources": [
      "yale-spinal-ganglion"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-ventral-root",
    "name": "Ventral root · motor exit",
    "text": "Motor efferent axons leave the cord through a ventral root.",
    "detail": "The selected skeletal-motor example is not a complete representation of all ventral-root fibres.",
    "sources": [
      "yale-spinal-cord"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-spinal-nerve",
    "name": "Mixed spinal nerve",
    "text": "Dorsal and ventral root fibres join in a spinal nerve containing sensory and motor axons.",
    "detail": "Mixed describes different axons together, not one axon reversing between sensory and motor roles.",
    "sources": [
      "uth-spinal-anatomy"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-interneuron",
    "name": "Spinal interneuron",
    "text": "Interneurons connect neurons within spinal circuits.",
    "detail": "Their effects can be excitatory or inhibitory. The example is not a complete reflex circuit.",
    "sources": [
      "uth-spinal-synapses",
      "uth-spinal-motor"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-ascending",
    "name": "Ascending route concept",
    "text": "Ascending axon pathways convey information toward higher CNS levels.",
    "detail": "This direction symbol has no named tract boundary, crossing point or source registration.",
    "sources": [
      "uth-spinal-anatomy"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  },
  {
    "id": "sc-s-descending",
    "name": "Descending route concept",
    "text": "Descending pathways from the brain influence spinal neurons and circuits.",
    "detail": "They can shape movement and reflex responses; this symbol does not trace a full motor pathway.",
    "sources": [
      "uth-spinal-motor"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.29.0"
  }
];
