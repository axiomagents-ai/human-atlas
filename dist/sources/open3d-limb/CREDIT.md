# Open3DModel selected right lower-limb geometry

Derived from Open3DModel, Open3D project; Jan Kooloos (RadboudUMC), Eungyeol Lee
(LUMC), Evie Vereecke (KU Leuven), Koos-Jaap van Zwieten (Hasselt University)
and colleagues. Additional source credits include George J.R. Maat, Daniël
Jansma and Emily Lowes; see the provider's complete credits.

- Source item: https://anatomytool.org/content/open3dmodel-lower-limb-english-labels
- Construction: https://anatomytool.org/open3dmodel-about
- Source files: https://anatomytool.org/open3dmodel-create
- Licence: Creative Commons Attribution-ShareAlike 4.0 International,
  https://creativecommons.org/licenses/by-sa/4.0/

The derivative geometry in `assets/open3d-limb.glb`, the editable selected OBJ,
and the retained compressed geometry packets are distributed under CC BY-SA
4.0. This attribution and licence accompany any shared adaptation of these
model assets. The source licence does not cover all Human Atlas software.

Human Atlas changes: selected 38 right-sided objects from the byte-pinned
publisher web export, decoded Draco compression offline, omitted source
textures/UVs/materials, assigned new stable selection identifiers and plain
teaching colours. Every decoded source position, normal and ordered triangle
is retained. The editable OBJ uses decoded coordinates and triangles; no
mirror, donor registration, remeshing or independent object displacement.
The source web export already has compression/quantization limits.

No original texture image, full textured source GLB or GPL viewer code is
redistributed. The compressed packets contain mesh attributes and no images.
The exact source bytes and transformations are recorded in the evidence file.
Upstream anatomical review is credited; it is not Human Atlas medical approval.
