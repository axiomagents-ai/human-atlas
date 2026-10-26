# Sternum reference audit — Phase 1

Verified 2026-10-26. This packet supports source terminology and scope decisions. It does not approve geometry or increase whole-body coverage.

## Finding

The supplied `UBERON:2001553` resolves to **manubrium** but carries teleost-anatomy provenance. The retained graph makes it a subclass of **Weberian ossicle** (`UBERON:2000461`) and **endochondral bone** (`UBERON:0002513`), and **part of intercalarium** (`UBERON:2000525`). This is an ontology-context conflict with human sternal manubrium. Preserve the supplied source identifier and show identity uncertainty. Do not silently remap the mesh.

The distinct `UBERON:0002205` record is **manubrium of sternum**, cross-referenced to `FMA:7486`. Its retained graph includes a `BFO:0000050` part-of edge to `UBERON:0000975` **sternum**. It is contextual terminology, not a correction to source node 1005.

## Verified terminology

| Scope | Verified identifier | Context |
|---|---|---|
| Whole sternum | UBERON:0000975 / FMA:7485 | Nonobsolete, cross-species Uberon concept with human FMA cross-reference |
| Sternal manubrium | UBERON:0002205 / FMA:7486 | Nonobsolete; explicit part-of sternum graph edge |
| Body of sternum | UBERON:0006820 / FMA:7487 | Nonobsolete; distinct middle portion |
| Xiphoid process | FMA:7488 | Nonobsolete FMA record |
| Source-supplied manubrium | UBERON:2001553 | Nonobsolete but incompatible teleost/Weberian/intercalarium context |

The existing male records use FMA:7486, FMA:7487 and FMA:7488 as named sternal portions. Those terms must not be counted as three extra independent bones in addition to the overview sternum. This counting policy follows the whole/part distinction; it is not a mesh result.

## Completeness and overlap rule

A source label and ontology term describe intended concept scope. They do not prove that a mesh includes every relevant anatomical portion. Inspect source metadata and geometry separately, document any overlap, and leave completeness unresolved when evidence is insufficient. Complementary spatial extents alone cannot establish full sternum coverage. No claim that source node 1004 is a complete sternum, only a body, or a duplicate is made by this packet. No replacement mapping for node 1005 is authorized by these references.

## Source handling

`sourcecards.json` contains five primary reference cards; `original-teaching.json` contains four short original paragraphs. `verified-terms.json` records the inspected identifiers and `evidence-receipts.json` records exact fetch URLs, outcomes, timestamps and retained-byte hashes. Raw files are evidence archives; none are proposed as copied artwork or deployable teaching pages.

OpenStax provides human anatomical context: the manubrium, body and xiphoid are named sternal portions. The source is paraphrased briefly; no images or source passages are reused. Its current page footer reports CC BY-NC-SA, so this packet does not assume a prior CC BY license.

Haendel et al. (2014), DOI 10.1186/2041-1480-5-21, explains general label collisions, including an amphibian cranial manubrium versus sternal manubrium. It does not itself establish the particular UBERON:2001553 conflict; the fresh OLS term and graph do. Publisher full text was verified through web retrieval. Separate raw fetch outcomes are retained honestly.

## Receipt limitations

Initial `obo_id=FMA:7485`–`7488` API requests returned 404. Full FMA IRI queries succeeded with HTTP 200. The PMC raw request returned a 203 challenge page, not article text. HRA raw HTML returned 200 but only a JavaScript shell; it is not full catalogue evidence. The OLS API could not be opened by web retrieval, while independent raw JSON requests succeeded. Graph edges, not the broad term collection returned by the `/part_of` endpoint, support exact relation claims.

The ontology fetches verify current returned records, not the release encoded by the original HRA asset. No reviewer status, specimen identity, sex-wide anatomical generalization, clinical conclusion, shape correctness or anatomical validation is inferred.
