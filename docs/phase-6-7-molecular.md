# Experimental molecular studies — research edition 0.13.0

Bounded Phase 6/7 drafts. `molecular.html` adds two independently documented
experiments. Both are separate from the body, kidney, retina and cell diagrams.
The existing engineered, mixed-species 6CMO asset/viewer is unchanged.

| Entry | Experimental model | Coordinate rows | Protein residues modelled / deposited | Unmodelled |
| --- | --- | ---: | ---: | ---: |
| 5LE5 | Human 20S proteasome core | 52,161 | 6,225 / 6,458 | 233 |
| 3N0I | D37 fiber-knob trimer + glycan | 4,991 | 552 / 582 | 30 |

Original mmCIF data are CC0 1.0 under wwPDB archive policy. The unmodified files
total 10,762,177 bytes. Primary citations and depositors remain acknowledged;
portal/article artwork and prose are not copied. Default Mol* representation and
colours are display choices; the original rows retain waters/ions, alternate
locations and modified residues. Gaps are not filled. Resolution is an overall
experimental metric, not uniform coordinate certainty or a measured trajectory.

## Human 20S core: 5LE5

Original 9,818,704-byte CIF, SHA-256
`e3f4fbd1ac6d9182a394bf857454d84dccc4cf3ae18852bb9fb3e5c832ca848a`.
X-ray diffraction, 1.80 Å. Released 17 August 2016; retrieved entry revision
1.2, 10 January 2024. Biological assembly 1 is a PISA-defined 28-mer with an
identity operator; the deposited coordinates already contain the assembly.

All 14 distinct protein entities identify HeLa cell-line source, with two chains
per entity. This is not healthy kidney tissue, a podocyte preparation or a
registered component of the atlas. Exact label chains A–Z, AA, BA are retained;
AA/BA have author chain IDs `a`/`b`. Entity/type names are not substituted for
conventional catalytic beta numbering. 1PE, K, Mg, Cl, waters and modified
cysteines YCM/6V1 remain in the original. “Native” does not mean chemically
pristine. No deposited inhibitor drug is listed.

The 20S core is not a full 26S proteasome. No 19S regulatory particle,
ubiquitin-tagged substrate, ATP-driven unfolding or degradation trajectory is
present. The lesson distinguishes core proteolysis from regulatory functions,
without an absolute claim that ubiquitin can never interact with an isolated
core. Sources: Schrader et al., Science 353:594–598, 5 August 2016,
https://doi.org/10.1126/science.aaf8993; Schweitzer et al., PNAS 113:7816–7821,
https://doi.org/10.1073/pnas.1608050113; RCSB entry and PDB-101 plain context.

## D37 attachment: 3N0I

Original 943,473-byte CIF, SHA-256
`7c8298c57b85e993b5d008972f0d7168c07dbd69c5363d218b39050be34105c8`.
X-ray diffraction, 1.65 Å; retrieved revision 2.1, 6 September 2023. Assembly 1
uses identity coordinates already in the deposit. Three protein chains A/B/C and
one bound branched hexasaccharide D are supplied. The glycan contains BGC, GAL,
NGA, GAL, SIA, SIA, with 88 coordinate rows. Three Zn ions and 527 water rows
remain in the source.

The recombinant construct covers Q64823 residues 177–365 plus GAMGS expression
tag, expressed in E. coli BL21(DE3)pLysS. It is an isolated fiber-knob/head
fragment, not a full fiber or virion. No capsid, DNA polymer, receptor protein,
cell membrane, entry or replication trajectory is present.

Nilsson et al., published online 12 December 2010, Nature Medicine 17:105–109
(2011), https://doi.org/10.1038/nm.2267, supports the attachment interaction.
Its cellular-receptor interpretation concerns a GD1a glycan motif carried on
glycoproteins, rather than proving the GD1a lipid ganglioside itself is the
receptor. Ismail et al. (2016), https://doi.org/10.1128/JVI.01010-16, supports
the limit that glycan binding alone does not explain corneal tropism. Lee et al.
(2020), https://doi.org/10.1167/iovs.61.10.50, supplies separate cell-specific
entry evidence; its restricted-licence artwork is not copied.

CDC/ICTV place D37 among types associated with epidemic keratoconjunctivitis at
the eye surface. The lesson remains separate from normal retinal/rod anatomy.
ICTV's Adenoviridae report, updated through May 2026 and checked 21 October,
describes non-enveloped icosahedral virions with linear dsDNA genomes. That
family context neither generalizes D37 attachment to every adenovirus nor adds
a capsid/genome to this coordinate file. No diagnostic or treatment instruction.

## Implementation and verification

Context, Experimental 3D and Sources sections have two explanation levels and
source links. Mol* 5.7.0 and coordinate files load only when 3D opens. Leaving
that section/entry removes the iframe and disposes its viewer. Existing 6CMO
uses its earlier independent page.

Thirty-two exact chain/glycan targets are whitelisted by entry. Parent/iframe
messages require matching origin, source window, entry and known focus ID.
Selectors are derived from original author-chain mappings. Unknown IDs, cross-
entry targets and arbitrary file/URL inputs cannot choose a molecular asset.
Copied URLs retain entry/section/known focus, not arbitrary camera or atom picks.
The frame's reset clears parent focus. No AI service or remote runtime PDB fetch.

Independent original-CIF parsing checks hashes, finite coordinates, source
constructs, sequences/modelled counts, chain/entity maps, missing residues,
identity operators and glycan composition. Molecular checks pass 420 routes,
32 valid focus commands and 42 invalid/cross-entry command rejections. These
are source/data/command checks, not Mol* rendering or browser/device acceptance.
No new molecular rendering was inspected; final representations remain G21/G22.
All independent scientific, actual browser/Mac/iPad and earlier gates stay open.
