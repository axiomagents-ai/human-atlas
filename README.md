# Human Atlas — private research prototype 0.1.0

The first implementation of the 20 October 2026 production roadmap. The user's goal is a university-quality visual atlas, from whole body to molecular structures. This version starts the source audit and engineering foundation. It is **not a medically approved atlas or a completed Phase 1**.

## Included

- Separate male BodyParts3D and female HRA reference scenes, retaining their own coordinates.
- Skin and skeleton views; 50 candidate entries on the male reference, 11 on the female reference.
- Rotation, zoom, camera reset, mesh selection, focus/isolate, name/synonym search, grouped keyboard list, sources, browser-local bookmarks and stable view links.
- An isolated left-eye sample with 9 source components and an explicitly illustrative clipping control.
- A coverage register, versioned provenance, checksums, optimization record and open review gates.

## Architecture

Buildless, modular JavaScript with vendored Three.js r180. No AI or external CDN is needed at runtime. A shared structure ID model drives the list, selection, bookmarks and links. Review metadata is separate from availability. Production educational publication requires a named expert, timestamp and approved state. This prototype is hosted privately for project inspection.

The current JSON records can move into the roadmap's relational content store without changing stable IDs. Distinct views for microscopy and molecular coordinates remain future modules. No invented intracellular or virus scene is present.

## Reproduce

The `dist/data/provenance.json` file lists exact source URLs, hashes and the pinned HRA repository commit. Download those sources to a scratch directory using each URL's basename and extract the HRA female united GLB. In that directory, save the provenance `downloads` array as `downloads.json`, and save an object containing `sha` equal to `upstreamCommit` as `ccf-tree.json`. Retain the downloaded metadata markdown files alongside the assets. Then run:

```sh
python scripts/prepare-assets.py /absolute/source-directory
python scripts/render-references.py
node scripts/check.mjs
```

Asset preparation requires Python, numpy, trimesh and fast-simplification. Reference projections use matplotlib, Pillow and shapely. The generated site itself has no install or build step. Serve `dist/` through a static HTTP server or the supported Sites preview workflow.

## Scientific and operational status

See `dist/data/review-register.json`, `dist/data/provenance.json` and `docs/phase-0.md`. No medical reviewer has been engaged or has approved these derivatives. The upstream review record must not be treated as approval of this application. Mac/iPad performance and browser interaction have not yet been tested. Bookmarks are local and are not a backed-up progress database.

## Source acknowledgements

BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. Official licence: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html (checked 20 October 2026). Original OBJ comments carry an older licence notice; both observations are retained in provenance.

HRA / HuBMAP CCF 3D Reference Object Library (2022), Kristen Browne, Heidi Schlehlein, Bruce W. Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner. CC BY 4.0. Female united source DOI: https://doi.org/10.48539/HBM245.CNSG.248. Source metadata is included in `dist/sources/`. Geometry selection, simplification, material and normal changes are recorded per asset.

Three.js r180 is MIT-licensed; see `dist/vendor/LICENSE`. Linked reference texts support factual checking; their illustrations and passages are not reproduced.
