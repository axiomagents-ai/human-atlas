# HRA urinary reference geometry

Original 3D reference objects by Kristen Browne and Heidi Schlehlein, 6 May 2022,
HuBMAP; project lead Katy Börner. Overall library: Browne, Schlehlein, Bruce W.
Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner. Created using US NLM
Visible Human male/female data. Each original metadata file and DOI is retained.

Original GLBs, metadata and geometry derivatives: CC BY 4.0,
https://creativecommons.org/licenses/by/4.0/ . Source repository:
https://github.com/hubmapconsortium/ccf-releases at
`b036a91aaf7234f462b1249d4a5f4fb0e982f412`, v1.3 container. Kidneys v1.2;
ureters/bladders v1.1. Exact downloaded bytes and identities are in the evidence.

Changes by Human Atlas: combine the five supplied same-reference organ files
into one untextured GLB per reference; unpack interleaved accessors; keep every
position, normal and ordered triangle; encode indices as UInt32; add stable IDs,
source-qualified labels and teaching colours. No mesh movement, mirroring,
registration, decimation, normal alteration, welding or invented anatomy.

Source dome/base label conflict and male papilla file-organisation discrepancy
remain explicit. Hilum/orifice regions are not extra tissue bodies. Source review
does not approve Human Atlas. Medical and actual browser/device gates remain open.
