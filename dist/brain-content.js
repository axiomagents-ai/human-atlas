export const brainStages=[
  {
    "id": "anatomy",
    "name": "Selected atlas regions",
    "title": "Selected regions. Qualified source anatomy.",
    "scale": "Gross surfaces \u00b7 HRA / Allen atlas",
    "intro": "Twenty selected region objects per body reference. Both files derive from the same mirrored and resized Allen atlas. This is partial brain coverage, without independent donor-sex comparison or registered cellular anatomy."
  },
  {
    "id": "micro",
    "name": "Neural tissue & signals",
    "title": "From tissue to neural signals.",
    "scale": "Neural relationships \u00b7 original concept",
    "intro": "Compare gray and white matter, neuronal components, CNS glia/myelin and electrical versus chemical signalling. Shapes and circuits are illustrative, without microscopic source registration or measured neural activity."
  }
];
export const brainParts=[
  {
    "id": "br-s-gray",
    "name": "Cortical gray matter",
    "text": "Cortical gray matter contains neuronal cell bodies, dendrites and glial cells.",
    "detail": "The cerebral cortex is one gray-matter arrangement; gray matter also forms deeper nuclei.",
    "sources": [
      "tartu-cns"
    ],
    "stage": "micro",
    "step": 1,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-white",
    "name": "White matter",
    "text": "White matter contains many myelinated axons and glial cells.",
    "detail": "In the cerebrum it lies beneath the cortical gray matter; this is a tissue distinction, not a complete connection map.",
    "sources": [
      "tartu-cns"
    ],
    "stage": "micro",
    "step": 2,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-soma",
    "name": "Neuron cell body",
    "text": "The soma contains a neuron\u2019s nucleus and cellular organelles.",
    "detail": "The example shape is illustrative; neuronal morphologies vary.",
    "sources": [
      "genoa-neuron"
    ],
    "stage": "micro",
    "step": 3,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-dendrite",
    "name": "Dendrite",
    "text": "Dendrites receive many neuronal inputs.",
    "detail": "Branching and contact patterns vary; this icon is not a traced human neuron.",
    "sources": [
      "genoa-neuron"
    ],
    "stage": "micro",
    "step": 4,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-axon",
    "name": "Axon",
    "text": "An axon carries signals toward its terminal regions.",
    "detail": "Axon, soma and dendrites are different neuronal components; drawn branch lengths are not measurements.",
    "sources": [
      "genoa-neuron"
    ],
    "stage": "micro",
    "step": 5,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-glia",
    "name": "Glial cells",
    "text": "Neural tissue includes several non-neuronal glial populations.",
    "detail": "Myelin production, metabolic support and immune roles belong to different glial types.",
    "sources": [
      "leeds-cns-glia"
    ],
    "stage": "micro",
    "step": 6,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-oligodendrocyte",
    "name": "Oligodendrocyte",
    "text": "Oligodendrocytes form myelin around axon segments in the central nervous system.",
    "detail": "They differ from Schwann cells, which form peripheral myelin.",
    "sources": [
      "leeds-cns-glia"
    ],
    "stage": "micro",
    "step": 7,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-myelin",
    "name": "Myelin sheath",
    "text": "Myelin insulates axon segments and supports faster action-potential conduction.",
    "detail": "Not every axon is myelinated; the drawn wrapping has no calibrated thickness.",
    "sources": [
      "leeds-cns-glia"
    ],
    "stage": "micro",
    "step": 8,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-action-potential",
    "name": "Axonal action potential",
    "text": "An action potential is a brief electrical change that propagates along an axon.",
    "detail": "This differs from neurotransmitter crossing a chemical synapse; no voltage trace or conduction speed is simulated.",
    "sources": [
      "uth-neuron-networks"
    ],
    "stage": "micro",
    "step": 9,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-synapse",
    "name": "Chemical synapse",
    "text": "A presynaptic terminal releases neurotransmitter across a cleft toward postsynaptic receptors.",
    "detail": "This selected chemical-synapse example does not represent electrical synapses or every contact arrangement.",
    "sources": [
      "uth-cns-synapses"
    ],
    "stage": "micro",
    "step": 10,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-response",
    "name": "Postsynaptic response",
    "text": "Chemical synaptic input can increase or decrease the likelihood of postsynaptic firing.",
    "detail": "A synaptic input does not automatically trigger an action potential; the response depends on the synapse and cell.",
    "sources": [
      "uth-cns-synapses"
    ],
    "stage": "micro",
    "step": 11,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  },
  {
    "id": "br-s-circuit",
    "name": "Neural circuit concept",
    "text": "Neurons participate in networks with converging and diverging connections.",
    "detail": "Excitatory and inhibitory inputs interact; a few symbols do not reconstruct a whole brain circuit or localise a function.",
    "sources": [
      "uth-neuron-networks"
    ],
    "stage": "micro",
    "step": 12,
    "representation": "original schematic",
    "reviewStatus": "draft",
    "expertReviewer": null,
    "expertReviewedAt": null,
    "contentVersion": "0.28.0"
  }
];
