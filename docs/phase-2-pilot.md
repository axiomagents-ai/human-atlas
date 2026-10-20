# Phase 2 early pilot — 0.2.0

This is a private engineering and source-inspection milestone. Phase 0 and Phase 1 acceptance remain incomplete; this does not declare the atlas medically approved or production-ready.

## Why this increment

The whole-body explorer gives spatial orientation. The early eye pilot tests the difficult part of the roadmap: navigating between an organ, tissue, a defined cell type and a molecular dataset while keeping the biological relationship and limits clear. Questions about this choice should be answered as requests for explanation, not treated as changes of direction.

The new pathway can be entered from the sidebar, the bottom scale strip, Learning paths, or the selected retina's detail panel. The primary link is `#path=vision&stage=retina&mode=map&part=segments`. Browser history and valid stage/part/mode links are supported. Unknown states resolve to a valid view.

## Scope and evidence

| View | Available | Representation and limit |
| --- | --- | --- |
| Eye | Existing HRA female left-eye sample | Source-derived 3D geometry; illustrative clipping |
| Retinal layers | 10 selectable labels | Original SVG teaching map; order is meaningful, dimensions and cell counts are not quantitative |
| Tissue image | Cowan 2020, Figure 1H, adult panel | Real confocal image; Bassoon and Hoechst; original 25 µm bar retained; limited to published web-image resolution |
| Rod | 7 selectable compartments | Original SVG schematic, including the 2025 accessory inner segment; no claim to be a reconstructed complete cell |
| Rod microscopy | Lewis 2025, Figures 1–2 | Human TEM and fluorescence, with original scale bars and species-labelled comparisons |
| Molecular | PDB 6CMO, revision 2.2 | Original experimental mmCIF rendered by pinned Mol* Viewer; engineered rhodopsin–Gi complex |

The layer descriptions cite University of Utah Webvision and the primary human-retina study. Rod structure cites the 2025 primary human ultrastructure study; basic organelle descriptions are cross-checked against NHGRI. Rhodopsin location and native signalling are cross-checked against reviewed UniProt P08100. PDB deposition metadata and Kang et al. provide the experimental context. Every teaching-map record has explicit draft review state and a null reviewer.

The accessory inner segment is included because the human-specific evidence matters to this project. The proposed mechanical-support role is labelled as interpretation. The TEM study used two human donors; exact panel-to-donor assignment is not inferred. Human images and organoid or mouse comparisons are explicitly distinguished.

The microscopy, HRA eye and molecular experiment are separate specimens. There is no implied registration between them. Scale labels describe units, and original image scale bars remain intact; image magnification is never presented as added biological resolution.

For 6CMO, author chain R corresponds to mmCIF label chain A, a rhodopsin–b562 construct. Other chains have human, rat, bovine and synthetic origins. The native rod partner transducin is distinguished from the experimental Gi complex. No retinal ligand is present in the coordinates. The 168 unmodelled polymer residues are not reconstructed. Overall 4.5 Å resolution is not claimed as uniform accuracy at every atom.

## Rights and reproducibility

The two primary microscopy studies are CC BY 4.0. Complete original figures are hosted unchanged and accessible from captions. SVG image viewports frame relevant panels; they do not rewrite pixels or remove scale bars. Original markers, pseudocolours and authors' arrows are identified. The PDB coordinates are CC0 1.0. Mol* 5.7.0 is vendored under MIT. No source's licence is inferred merely from public accessibility.

`data/pathway-assets.json` contains original source URLs, hashes, sizes, credit and display transformations. `data/pathway-evidence.json` records specimen context, molecular components, limitations and hashes of the source XML/metadata used for checking. The complete RCSB metadata snapshot is at `sources/6cmo-entry.json`.

To reproduce the packet in a scratch source directory:

1. Download the two full-text XML records and UniProt JSON using URLs in `pathway-evidence.json`.
2. Download Cowan's Europe PMC `supplementaryFiles` ZIP; extract its original `gr1.jpg` without editing.
3. Download the Lewis figure PNG URLs in `pathway-assets.json`, naming them `rod-figure1.png` and `rod-figure2.png`.
4. Download `6cmo.cif` and the RCSB entry metadata as `6cmo-entry.json`.
5. Retain the pinned Mol* JS, CSS and LICENSE at their recorded `dist/vendor/molstar/` paths. The manifest includes exact CDN URLs and SHA-256 hashes.
6. Run `python scripts/prepare-pathway.py /absolute/source-directory`, then `node scripts/check.mjs`.

No external service is needed to render the packaged figures or model once these files are hosted. External source and fallback links remain available for further reading. The molecular iframe is only created in its stage and removed when leaving the pathway; it does not keep an unseen molecular renderer running across other pages.

## Verification and outstanding acceptance

Automated checks validate all original anatomy integrity checks plus pathway route normalization, layer ordering, claim-source resolution, matching SVG selection targets, asset hashes and object-size limits. The actual mmCIF is checked for 11,834 atoms, finite coordinates, 1,516 modelled polymer residues, all six author/label chain correspondences, and the absence of a retinal ligand. No record passes the educational release predicate.

The two SVG maps were rendered with CairoSVG and visually inspected for label placement and drawn connections. Source figures were visually inspected. These are static asset checks, not browser screenshots or scientific approval.

The supported browser-control capability was unavailable. No preview server or alternative browser automation was used. Final browser layout, Mol* interaction, keyboard navigation, Safari, WebGL recovery and iPad performance remain unverified. These remain explicit G06/G07 acceptance work. Eye/histology and structural-biology review are still open under G04/G08, with no assigned reviewer or invented sign-off.

The next step is to obtain review and real-device feedback on this assembled pathway. Higher-resolution calibrated tissue tiles, organelle reconstructions, disease mechanisms, a fuller female skeleton and broad anatomy expansion remain separate work items.
