# Human Atlas v0.40 runtime retention audit

Read-only review of `/workspace/sites/human-atlas`, 2026-10-26. No repository files were changed. All audit outputs are in `/workspace/scratch/runtime-retention-audit`.

## Recommendation

Use the three-file tranche below. It removes **2,757,403 exact deployed payload bytes**, while keeping byte-identical copies available in the existing deployed source collection. None of these three copies is an active browser link, teaching payload, image, molecule, runtime geometry file, or input to a deployed portable audit. Preserve their exact original paths/bytes in a new `docs/source-archive/runtime-retention-v0.40` collection, with a path-to-hash manifest; add explicit canonical access fields to the two evidence records that currently use a bare metadata filename.

| Deployed duplicate to archive | Exact bytes | Kept deployed counterpart |
|---|---:|---|
| `sources/bp3d-stomach/isa_element_parts.txt` | 1,081,344 | `sources/bp3d-detail/isa_element_parts.txt` |
| `sources/bp3d-biliary/isa_element_parts.txt` | 1,081,344 | `sources/bp3d-detail/isa_element_parts.txt` |
| `sources/hra-thymus/hra-tree.json` | 594,715 | `sources/thyroid-coverage/hra-tree.json` (also identical in adrenal and pituitary) |

All counterpart comparisons were performed as full byte equality, followed by SHA-256, rather than inferred from filenames. Machine-readable records with full hashes and proposed archive paths: `recommended-tranche.json`.

The two table copies and canonical table all have SHA-256 `ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761`.
The HRA tree copies have SHA-256 `01365974785c6705e9d4681beb905f72572ab48abac33f7a0656bf22afa90fc2`.

## Capacity accounting

- Current expanded `dist`: **267,198,630 B**, 1,457 files.
- Hosting cap: **268,435,456 B**. Current raw headroom: **1,236,826 B**.
- Required 1 MiB reserve leaves only **188,250 B** current usable headroom.
- Three-file tranche gives **264,441,227 B** before tiny evidence/manifest/inventory edits and **2,945,653 B** usable headroom after that reserve.
- The supplied previous tar size, 268,349,440 B, is only 86,016 B below the cap. This audit does not assume payload savings equal final tar savings; parent should build and count the actual final tar.
- The exact gross byte reduction above is known. Net release bytes depend on final retention-map fields, regenerated release inventory, and release text. Recompute rather than claiming gross savings as exact net savings.

## Why the tranche is bounded

1. Searches of all repository `dist`, `scripts`, and `docs` text for the three full deployed paths found only `dist/data/release-integrity.json`. Searches of all root runtime JS/HTML found no `isa_element_parts.txt`, `partof_element_parts.txt`, `hra-tree.json`, `isa_parts_list_e.txt`, or `partof_parts_list_e.txt` names.
2. Stomach and biliary runtime code render original OBJ downloads from `r.sourceFile`, plus source identity/hierarchy/credit JSON and evidence records. They do not render `evidence.metadata.file` as a download or fetch metadata tables. Their record `sourceFile` values are OBJ files, which remain unchanged.
3. `dist/data/stomach-evidence.json` and `dist/data/biliary-evidence.json` contain `metadata.file: isa_element_parts.txt`. Keep this historical filename and hash, adding an explicit deployment-relative canonical field and archive location; do not leave a newly ambiguous implied location.
4. `scripts/prepare-stomach.py:7` and `scripts/prepare-biliary.py:7` already read and hash the canonical `dist/sources/bp3d-detail/isa_element_parts.txt`, then write a redundant per-module copy. Remove only that duplicate write, keeping canonical parsing/hash verification. This prevents regeneration from restoring the duplicate.
5. There is no stomach/biliary deployed `audit.py` depending on these tables. `check-stomach-source.py` and `check-biliary-source.py` independently parse original retained OBJ downloads and runtime GLBs; they do not read these redundant copies.
6. Neither the thymus portable `audit.py`, `scripts/prepare-thymus.py`, nor source checker refers to `hra-tree.json`. Its root runtime UI does not reference that file. It is leftover source-discovery evidence with exact retained runtime/archive counterparts.
7. The tree already has exact archive counterparts such as `docs/source-archive/hra-prostate/hra-tree.json`. The old table has **no exact `docs/source-archive` counterpart today**; later `isa_element_parts.txt` snapshots differ. Archive the exact old bytes, not a newer same-name table. `archive-byte-matches.json` records matching hashes.

## Concrete implementation and retention/access plan

1. Before any deployed removal, copy the three originals unchanged to `docs/source-archive/runtime-retention-v0.40/dist/sources/...`, or retain one byte copy per SHA-256 with a manifest mapping every original path. The simplest reviewable choice is preserve each original path separately.
2. Add an archive manifest outside dist with original path, bytes, SHA-256, canonical deployed path, archive path, reason, and current consumer audit. Assert each archived file and each canonical deployed counterpart byte-equals the original. Commit these originals and manifest in Git.
3. Add `retainedRuntimeFile: sources/bp3d-detail/isa_element_parts.txt` and an explicit Git archive path to the two `evidence.metadata` objects, keeping their existing filename/hash. A minimal source-retention note can point readers of evidence JSON to exact same-deployment bytes without changing teaching UI or active downloads.
4. Remove the two copy writes from the prepare scripts, then remove only the three deployment duplicates. Keep every original OBJ/GLB download and credit/licence field untouched.
5. Capture and compare the complete 51-runtime-GLB baseline, not only aggregate bytes. Preserve asset files, ordered geometry evidence, source names/identities, images, mmCIFs, attribution, active root links, and module records byte-for-byte unless separately authorized.
6. Regenerate release integrity only after final content edits. Run relevant checks (`check:stomach`, `check:biliary`, `check:thymus`, release checks), and hash-compare runtime assets and protected source download files against the starting inventory. Check every emitted local browser/download URL. Package the actual release and check both expanded size plus reserve and actual tar size.
7. A retention guard should forbid these archived duplicate paths from reappearing in dist and verify the retained canonical bytes by SHA-256. A repository check should validate original-to-archive byte identity independently of canonical bytes.

## Larger candidate pool, requiring more consumer changes

The five largest duplicate hash groups have **9,706,713 redundant bytes across 17 copies** if one deployed copy per hash is kept. They are genuine byte duplicates, but this larger set is **not a blanket deletion recommendation**: deployed audit scripts and local evidence manifests read the files by per-module basename.

| Duplicate group | Bytes each | Copies | Gross redundant bytes |
|---|---:|---:|---:|
| Old `isa_element_parts.txt` | 1,081,344 | 6 | 5,406,720 |
| `partof_element_parts.txt` | 651,179 | 4 | 1,953,537 |
| Pinned `hra-tree.json` | 594,715 | 4 | 1,784,145 |
| `isa_parts_list_e.txt` | 128,086 | 4 | 384,258 |
| `partof_parts_list_e.txt` | 59,351 | 4 | 178,053 |

`expanded-dedupe-candidates.json` lists all 17 paths and canonical counterparts. An expanded pass must update local read resolution in adrenal `audit.py`, pituitary `audit.py`/`finish.py`, thyroid `audit.py`/`prepare-absence.py`, related pins/availability/inputs JSON, and prepare scripts. Preserve original source filenames and hashes while adding explicit canonical deployed and archive locations; retain standalone audit usability. Adrenal/pituitary/thyroid availability evidence is actively linked, so silent stale local paths are unacceptable.

All duplicate groups in dist total 10,435,864 theoretically redundant bytes, but smaller groups include attribution snapshots, source-catalogue aliases, and generated audit outputs. Their existence is not proof they are safe to remove. For example spinal/uterus `selected.json` aliases are emitted by portable source audits and would need regeneration policy updates.

## Largest-file review and protected classes

- There are **51 runtime GLBs totaling 122,951,336 B** and **51,890,848 B source GLBs**. Runtime meshes are excluded entirely from this recommendation.
- Large raw HRA GLBs are active downloads. `lungs.js:61` builds `sources/hra-lungs/${r.sourceFile}` and explicitly promises full original GLBs remain downloadable; the 11,240,608 B female lung original and 6,355,840 B male original must remain. `lymph.js:60` similarly links its 7,413,900 B and 4,542,832 B full originals; `heart.js:63` links original source GLBs.
- Open3D `selected-source.obj` files are active editable-geometry downloads: limb 8,643,858 B (`limb.js:62`), upper 6,801,344 B (`upper.js:44`), joints 2,041,743 B (`joints.js:34`). They are source downloads, not disposable build intermediates.
- Raw BP3D OBJ files are dynamic active downloads in stomach/biliary/adrenal/pituitary and other applicable modules. Keep all of them.
- The 9,818,704 B 5LE5 mmCIF, other molecular coordinate payloads, teaching microscopy/figure images, Mol* and Three.js runtime code remain protected; no compression, resizing, geometry change, paid infrastructure, remote host, or active-download removal is proposed.

## Audit files

- `inventory.json`: every dist file with bytes/SHA-256, largest-file order, all byte-identical groups, top-level/extension byte sums.
- `recommended-tranche.json`: three-file bounded recommendation with exact original and canonical identity proof.
- `expanded-dedupe-candidates.json`: larger five-group pool, explicit candidate-only status.
- `archive-byte-matches.json`: existing archive counterparts by full SHA-256.
- `metadata-runtime-json-references.json`: all current top-level data JSON string fields naming the five metadata basenames, excluding generated release inventory.
