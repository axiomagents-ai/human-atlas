# Human Atlas — research prototype 0.57.0

[Browse all 60 saved revisions and their Git tags](VERSIONS.md).

## Segmental bronchi source audit and visual study · 0.57.0

The offline edition adds 20 exact airway surfaces and two separate cartilage objects, preserving all 68 original arrays, mixed UInt32/UInt16 indices, materials and source hierarchy. Three original diagrams and six guided steps distinguish source labels, a separate study’s nomenclature, receiving lung regions and selected tissue references. Four new questions remain drafts. This source inventory is not a universal human segment count.

Independent source comparison passes 1,843 assertions. Shared-loader CPU checks pass 92 routes, 2,024 visibility cases, 44 actual triangle picks and 92 frames. All 198 previous study marks and 148 answers are preserved by explicit progress compatibility; current-edition backup roundtrip checks pass. There are now 39 tours, 204 steps, 152 draft questions and 60 local models. Existing anatomy/media quality remains unchanged.

The main-bronchi and lobar-bronchi local pages also correct import-map names that referred to nonexistent renderer files. Static source and package checks cover the bundled dependencies. Actual browser, GPU, device, accessibility, learner and scientific acceptance remain open; no phase or medical approval is claimed. See [the source and verification record](docs/phase-5-segmental-bronchi.md).

Next: pulmonary trunk and left/right pulmonary arteries, pairing a bounded source audit with a separate visual/tissue lesson.

## Lobar bronchi source audit and visual study · 0.56.0

29 October 2026. Two bounded milestones are combined: seven exact source surfaces, then three original diagrams with six guided steps and four draft questions. Five surfaces carry left upper/lower and right upper/middle/lower lobar-bronchus names; two separate cartilage objects are grouped by side. The selected HRA female assembly preserves 102,390 positions/normals and 52,697 ordered UInt16 triangles. All 23 original arrays are exact: POSITION/NORMAL/indices for seven surfaces, COLOR_0 only on cartilage950/968. Materials87/90/92, extras and the 15-node filtered hierarchy remain unchanged. All meshes are leaves. Separate cartilage and lobar-bronchus containers do not assign cartilage to individual lobes. Generic cartilage labels and the middle-lobar label omit side; sideBasis retains exact source names and left948/right966 ancestry. The picker adds explicit source-branch context without altering those original labels.

Source packet: 31 members, 9,206,425 bytes; manifest SHA256 e42147fad57134e53eb81af5df83d8006da54d0816143f2a6aacb60d7a7a4a2d. Selected GLB: 4,401,084 bytes, SHA256 bd9f63b56fabda5b601f921a19c27a0d11e8b52acad31a0ac30b00e7a8af8b7c. Independent original comparison passes 513 assertions/23 arrays. Every physical member is below8MiB; no chunks or reduction needed. Left/right cartilage indexed components10,676/14,604 versus exact-coordinate13/14, with exact-coordinate boundary edges528/844, no nonmanifold edges or float32 zero-area triangles. These are numerical descriptions, not ring/plate counts, biological holes, joins, completeness or nonintersection. No repair, welding, smoothing, simplification, reindexing, rescaling, mirroring or registration. Shared-loader CPU checks pass32routes/224surface visibility cases/14actual triangle picks/32frames, compare all original arrays and verify separate containers plus absent colours. No browser/GPU claim.

Four primary cards: UAMS bounded secondary/lobar names (right upper/middle/lower; left upper/lower), Histology Guide humanMH139 H&E UMN selected bronchial tissues, Columbia intrapulmonary plate context, and Leeds branch order with regional qualifications. Reference packet12members/138,427bytes, manifest SHA256261e91d0510ce7cac9e508d1e853cf9afa922c6572d6b4c7745efa8edfda2376. New ordinary UAMS200 retained; older HG/Columbia200 and Leeds403 receipts retain original timestamps/hashes without repeated denied requests. All five current primary web pages verified. UAMS fixed segment counts and incorrect inferior-lobe lingula wording are excluded; teaching navigation is not a full wall map, and blanket epithelial/goblet claims are not universalized. No publisher artwork/passages copied.

Three original unscaled diagrams compare five lobar names, selected intrapulmonary tissue contexts, and separate source containers. All three local librsvg/cairo rasters visually inspected; full-size SVG links supplied. These are not browser screenshots. No lung-lobe geometry/boundaries, per-lobe cartilage distribution, uniform tissue type, complete tree/wall/cell inventory, registered section, measured transition, motion, airflow, clearance, patency or clinical interpretation is reconstructed.

Exact pre-update0.55 learning snapshot:254,626bytes, SHA25652dd346edfe8c8eaeae54c6dd8374f7ce24de42dfd364354821098cb04eea59b, from clean pushed commitcbc8f1935ad2bb08f1bc35c78f3d0225c9fcac4f. Every prior tour/question/source remains unchanged. Explicit0.42/0.46/0.48/0.51/0.53/0.54/0.55 browser-progress compatibility preserves192old marks/144answers and filters unknowns. Totals38tours/198steps/148questions/1685correction contexts/51modules. Current39-entry backup covers19exact local lesson/diagram pins, fingerprint81a81de633f57ff393dc2c6138ed44fa73f8c55bfe49268c7c5f4e01da868bda. Pure-state roundtrip preserves all prior/new progress. Older exported backups require matching editions; export before updating, keep old folders, stop old launcher, close other tabs and retain browser/profile/port.

All978protected asset/source/vendor files,51hostedGLBs and58prior localGLBs remain byte-identical; lobar bronchi is the59thlocalGLB. Atlas menu50entries, female overview11/50. G69/G70 and all70gates remain open; reviewers null, acceptedPhases empty, medicalApproval false. Existing browser approval-review usage-limit block remains unresolved; no workaround attempted. Actual browser/GPU/Mac/iPad/keyboard/storage/download/clipboard, accessibility, learner, independent scientific and update/backup acceptance remain open. Custom audience revision5 preserved.

Next: bounded segmental-bronchial source/reference audit from exact retained tertiary/segmental labels and separate segmental cartilage objects. Qualify branch naming/ancestry and specimen variation without fixed universal segment counts, tissue registration or function claims.

## Main bronchi source audit and regional tissue study · 0.55.0

29 October 2026. Two bounded milestones are combined: four exact female HRA source surfaces (right main bronchus944/cartilage945, left main bronchus946/cartilage947), then three original unscaled diagrams, six guided steps and four draft questions. The source preserves66,460positions/normals and33,865ordered UInt16triangles. All14arrays are byte-identical: all four have POSITION/NORMAL/indices, while COLOR_0 is present only on cartilage945/947. None is manufactured for944/946. Materials87/88/89 preserve original values including cartilage emissiveFactor. Both bronchus meshes remain parents of their cartilage children in937→942→943→944/946→945/947; unrelated tracheal and lobar/segmental branches stay excluded. Reusing the trachea viewer’s material-based visibility, geometry-only framing and hidden-surface picking filter keeps children independently selectable without flattening source hierarchy.

The source packet22members/5,986,932bytes has manifestSHA25685a2e72b4d1c0199aee2053cd011e702c85db5c50d8a9ca04778e0bab60e9a43. Exact selectedGLB2,859,608bytes SHA256647953d1d88d55e9c84a68b9f711fa4288e06deda97e58b48c33e0fb2bcfe809; independent checker passes303assertions. All physical members fit below8MiB. Right/left bronchus indexed boundaries48/53 remain unrepaired. Right cartilage has8926indexed/eight exact-coordinate components; left7563indexed/seven exact-coordinate components and seven exact-coordinate nonmanifold edges. No zero-area float32triangles detected. Components are not cartilage ring/plate counts. No simplification, reindexing, repair, welding, smoothing, mirroring, rescaling or registration. CPU loader checks pass20canonical routes/80surfacevisibilitycases/eight actualtriangle picks/20frames and compare every original array plus absent colours. These are not browser/GPU or scientific acceptance.

Four primary reference cards,12members/111,911bytes, manifestSHA2561081030f2ec6967e6ce3147f7b068ec4d5f804b6b610abd84d127f50552d24f5. DigitalHistology supplies an extrapulmonary main-bronchus context and a distinct intrapulmonary plate comparison, crediting a UMich slide without a donor/species claim. HistologyGuide humanMH139 H&E UMN supplies selected lung/bronchiolar contexts, not a complete layer map; its branch labels are not assigned wholesale to HRA. Columbia distinguishes intrapulmonary plates and bronchioles lacking cartilage/glands, with regional epithelial variation. Leeds supports main→secondary→tertiary order; its blanket tertiary epithelial/no-goblet-all-bronchioles claims are excluded. Four direct200source bodies retained; earlierLeeds403 retained without retry and normalized web content verified. No artwork/passages copied.

Three original diagrams distinguish four source identities, selected extrapulmonary lining/gland contexts and regional support/bronchiole comparisons. All three local librsvg/cairo rasters visually inspected, with full-size SVG links; these are not browser screenshots. No uniform whole-main-bronchus typing, registered cut, complete wall/tree/cell inventory, measured transition, ring/plate counts, airflow, clearance, patency, motion or clinical assessment. Reference regional/species limits remain beside the lesson.

Exact pre-update0.54learning snapshot243,986bytes SHA2561bf876b3c04b6be12fffacbbc54f6ca2ee4823bdf313b20c12b60c75c4ffc845, from clean pushed commit5f426c2a134fd019b9aa2c10b77d4df0af410d43. All prior tours/questions/sources remain unchanged. Explicit0.42/0.46/0.48/0.51/0.53/0.54browser-progress compatibility preserves186prior marks/140answers, filters unknowns and normalizes to0.55. Totals37tours/192steps/144questions/1679correctioncontexts/50modules. Current39-entry backups cover15exact local lesson/diagram sources, fingerprint9031398b9f002bec955434c5d267252348273536e83f5fdce165eca94d51745d; pure-state roundtrip preserves old/new progress. Older exported backups require matching editions. Export before updating, retain old folders, stop old launcher, close other tabs and retain browser/profile/port.

Review-targetJSON is now compactly serialized with every field/target retained, keeping hosted headroom without reducing anatomy or media. All978protectedasset/source/vendorfiles,51hostedGLBs and57priorofflineGLBs remain byte-identical; exactmain-bronchi is the58thlocalGLB. Atlasmenu49entries, femaleoverview11/50. G67/G68 and all68gates stayopen; reviewersnull, acceptedPhasesempty, medicalApprovalfalse. Existing browser approval-review usage-limit block is unresolved; no workaround attempted. Actual browser/GPU/Mac/iPad/keyboard/storage/download/clipboard, accessibility, learner, independent scientific and update/backup acceptance remain open. Customaudiencerevision5 preserved.

Next: bounded lobar-bronchial source/reference audit using retained leftupper/lower and rightupper/middle/lower labels plus separately labelled lobar cartilage, keeping exact source distinct from tissue/function.

## Trachea source audit and tissue study · 0.54.0

29 October 2026. Two bounded milestones are combined: three exact female HRA source surfaces (trachea939, cartilage940, carina941), then three original unscaled tissue diagrams with six guided steps and four draft questions. The local 3D preserves13,988positions/normals/vertex colours and27,720ordered UInt16triangles, two original materials and the937→938→939→940/941hierarchy. A mesh is also a parent: separate material visibility and filtered ray picking let cartilage/carina remain selectable without flattening the source. CPU checks pass16routes/48surfacevisibilitycases/6actualtriangle picks/16frames; all12loaded arrays are byte-identical. No browser/WebGL claim.

The source packet has20members/1,507,843bytes, manifestSHA2567a0362e2906d246b548b81bca436f974b539a5dc17a066d8b2d605476ca67e1a. SelectedGLB730,252bytes SHA256c128753be1bc038613cf22996831117ed7f090e16ecd9a0577882ebed4ab0e2a; producer plus independent checker passes247assertions. The source selection was recreated after the temporary workspace reset; generator/container metadata differs from the lost unreleased draft, while original arrays/materials/hierarchy match. Every source member is below8MiB. Original cartilage topology retains33indexed/18exact-coordinate components and six float32zero-area triangles; these are not cartilage ring counts, biological holes or completeness. No repairs, smoothing, welding, reduction, mirroring or registration.

Four primary reference cards retain human/general-teaching/terminology distinctions and acquisition receipts:11members/81,542bytes, manifestSHA25642624d8cd0173259c99e8f70e3e4952da3dac8d4e9bf80309a0904d5901ce6e1. HistologyGuide humanMH136 supplies selected lining/support contexts; Leeds explicitly separates submucosal glands (direct403, web content verified); Columbia’s human paragraph remains distinct from its bat micrograph; NCI definition is web-verified while direct200shell is non-source. Three original diagrams compare lining cells/BM/LP, separate gland/cartilage/smooth-muscle swatches, and generic carina terminology. Local librsvg/cairo rasters were visually inspected, not browser screenshots. No copied artwork/passages, complete wall/cell inventory, registered histology, motion, clearance, patency or clinical assessment.

The exact0.53learning snapshot306,678bytes SHA2566ec7603fc36c3c318d0e20a0850d322549b3edf8648572143563830d8f7455d1 is retained from clean pushed764a3d2ddaf3125d5dd9ca6ea6cc61d99d5b22d0. Every older tour/question/source remains semantically identical; current learningJSON is serialized compactly without reducing anatomy/media. Explicit0.42/0.46/0.48/0.51/0.53browser-progress compatibility preserves180oldmarks/136oldanswers and filters unknowns. Totals36tours/186steps/140questions,1673correctioncontexts/49modules. Eleven exact local lesson/diagram pins feed the current39-entry backup fingerprint2ec1a8e6e36a59a8ee48dbff537556bf4e5ea4b643dfa34b767d8ecfe3fbdc67. Pure-state roundtrip preserves all old/new marks and answers. Older exported backups require their matching edition; export before updating, keep old folders, stop the old launcher, close other atlas tabs and retain the browser/profile/port.

All51hosted/56priorofflineGLBs and978protectedsource/asset/vendorfiles remain unchanged; the57thlocalGLB is trachea. Atlasmenu48entries; femaleoverview11/50. G65/G66 and all66gates stayopen, reviewersnull, acceptedPhasesempty, medicalApprovalfalse. Existing browser approval-review usage-limit block is unresolved; no workaround attempted. Actual browser/GPU/Mac/iPad/keyboard/storage/download/clipboard, accessibility, learner, independent scientific and update/backup acceptance remain open. Customaudiencerevision5 preserved.

Next: bounded main-bronchial source/reference audit from retained exact942branch labels, with source geometry separate from tissue/function and full-quality offline growth.

## Larynx tissue concepts and guided study · 0.53.0

29 October2026. Two implementation steps are combined in this release: three original unscaled SVG concept diagrams (cartilage contexts, epiglottic support/selected coverings, selected true-vocal-fold tissues), then a six-step guided route/four draft self-check questions. The tissue drawings are independent of the seven retained HRA cartilage surfaces; there is no source-registered histology, complete layer stack, measured tissue map, uniform arytenoid type, universal epithelial map, phonation/swallowing motion or clinical assessment. References retain human specimen/retrieval qualifications. No publisher artwork or passages copied. All three local librsvg/cairo rasters were inspected; vector links permit opening full size. These are not browser screenshots.

Local lesson navigation links into the existing progress key, first-unmarked resume and six targeted correction contexts. The hosted catalogue keeps explicit downloadable availability and avoids missing local-diagram links. Three source records are appended to shared learning; every older tour/question/source remains unchanged. The complete0.51learning snapshot has295,161bytes, SHA2563f66c1866bea3a6cb110a505ec5106645cc2beebc81fc94e933176e5d3925fea, from clean pushed commitc4d2a66458c76bd4c7b66df99ee11b633756a473. Explicit0.42/0.46/0.48/0.51browser-progress compatibility preserves174oldmarks/132oldanswers, filters unknowns and normalizes to0.53. Totals35tours/180steps/136questions/1667correctioncontexts/48modules. Current backups cover the39same storage entries, with seven exact local lesson/diagram source pins and fingerprint3a469439e1a91e1c5c529beeaf62e5fdebbdd12b222d20e8c11a761675add3d9. Older exported backups require their matching edition; no general file migration. Export before updating, keep old folders, stop old launcher, close other atlas tabs and use the same browser/profile/port.

All51hosted/56offlineGLBs and protected source payloads remain unchanged. Atlas menu47entries, female overview11/50. G63/G64 and all64gates remain open, reviewers null, acceptedPhases empty, medicalApproval false. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. Actual browser/GPU/Mac/iPad/keyboard/storage/download/clipboard, accessibility, learner, independent scientific and update/backup acceptance remain open. Custom audience revision5 preserved.

Next: bounded tracheal source/reference audit from retained exact labels, preserving source geometry separately from tissue/function concepts and full-quality offline growth.

## Laryngeal cartilage source checkpoint · 0.52.0

29 October2026. Seven exact female HRA surfaces retain paired arytenoid929/930 and corniculate935/936 labels, epiglottic931, cricoid932 and thyroid933 cartilage. SelectedGLB464,844bytes SHA2563bc878a60860573c266de7f43f54adbd903272827ebc95808fe7e487f1890e3b preserves8,761positions, normals, COLOR_0 and17,491orderedUInt16triangles, original material86 cartilage_mat, hierarchy and extras. Source technical epiglotic spelling remains intact. No reduction, repair, welding, smoothing, mirroring or new registration. Cricoid retains nine indexed boundary edges, without biological-opening inference. No cuneiform object, complete larynx, vocal-fold tissues, joints, registered microscopy, speech/swallowing motion, airway patency or clinical assessment inferred.

The source packet36members/999,515bytes has manifestSHA2562d602ad0856a9f232a667741da744b97e5c08b1c22fd3eb2ffda4f1c96f04006. All29binarymembers (28attribute/index arrays plus selectedGLB) fit below8MiB without chunking. Separate original-versus-selection verification passes537assertions, including exact arrays/types/material/hierarchy and indexed/exact-coordinate topology. Four primary references retain acquisition/specimen/licence qualifications;14members/1,194,030bytes, manifestSHA256130b8272bb02da81e34fdb90212c03f4ab70b64b3519c38d788e5d7c6f4df984. Michigan supplies names only; its blanket hyaline statement is excluded. Original-author Histology Guide pages identify human UMN epiglottis and larynx specimens with regional epithelia. Sato2025 supports regional arytenoid elastic cartilage, not a whole-mesh type map. DirectPMCfullarticle succeeded while web-open returned a challenge, retained distinctly without bypass. No publisher artwork or passages deployed.

The hosted larynx.html source register adds identity/search and separate reference comparison. Local3D supports one/all-seven selection, orbit/zoom, source±Z framing, keyboard source list, canonical links and exact source download. A larynx-only opt-in preserves vertex-colour attributes through the real shared loader; teaching materials/colours stay separate. Default behaviour for existing viewers is unchanged. CPU checks pass32routes/224visibility cases/14actualtriangle picks/32frames and compare all28arrays after the real shared-load path. Two local CPU projections were visually inspected in docs/qa/larynx-source-projections.png; these are not browser screenshots or scientific approval.

The runtime inventory is serialized compactly with every field/hash retained, preserving all978protectedasset/source/vendor files and all51hostedGLBs. The exact larynx source is the56thofflineGLB; all55prior local models remain included unchanged. No anatomy/media quality reduction for hosting. Core learning/review-target content stays0.51.0;34tours/174steps/132questions/1661correctioncontexts/47modules and39backupentries retain fingerprintc1536683b46cdc5a4272c419f1efd6f6ebb6fceac70ff34154507f8e580e8cf4. Atlasmenu47entries;femaleoverview11/50. New source-only update introduces no study-state format change.

G62 and all62gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. Actual browser/GPU/Mac/iPad/keyboard/download/clipboard, accessibility, learner, scientific and update/backup acceptance remain open. Custom audience revision5 preserved.

Next: bounded original laryngeal tissue concepts and guided learning from retained primary references. Keep cartilage regions, epiglottic mucosa and vocal-fold epithelium/ligament/muscle distinct. Additive progress changes require an exact0.51learning snapshot and compatibility proof; current source-only release does not bump it.

## Palate progress and backup integration · 0.51.0

29 October 2026. The six-step local palate supplement is now a shared guided route with four draft multiple-choice questions, stored in the existing learning key. Selecting a route resumes at its first unmarked step; explicit step links remain explicit. Cross-tab storage events refresh displayed learning progress. The downloadable package marks its learn/review pages as offline; the hosted catalogue identifies local-only diagrams and directs visitors to offline-edition details rather than missing files. Hosted users can read/answer the text questions; diagram-review marking requires the local edition. Six targeted correction contexts preserve their actual local href and offline availability in exported, unsubmitted packets.

The source snapshot before this additive update is retained at docs/source-archive/learning-0.48-before-palate/learning.json, SHA256 6ad72d480519ba5b792f108e45f98ea9a3719df216f8f6ca878065421879c2b5. All 33 old tours, 168 steps, 128 questions and every old source record remain unchanged. Explicit progress compatibility now accepts 0.42.0/0.46.0/0.48.0 and normalizes known marks/answers to 0.51.0; unknown versions/IDs remain filtered. Totals: 34 tours, 174 steps, 132 draft questions, 1661 correction contexts across 47 modules. The 39 backup entries remain unchanged in scope; the new edition fingerprint includes the three local lesson/diagram source hashes. Matching current-edition export/restore covers all six new marks and four answers. Older exported backups still require their matching edition; no general migration. Export before updating, retain old folders, stop the old launcher and keep the same browser/profile/port; close other atlas tabs.

All 51 hosted and 55 offline GLBs and protected source assets remain unchanged. No geometry or media reduction for hosting. The two original SVG diagrams retain the prior local raster QA; this milestone changes learning/navigation, not the drawings. The user reported launching 0.50 via launch.py successfully on their Mac; record this as one launcher observation, not full Mac/WebGL/browser/device/learner/accessibility acceptance. The earlier browser approval-review usage-limit block remains unresolved; no workaround is attempted. Browser, clipboard/download and actual localStorage/device QA remain unverified. Scientific acceptance is open, all 61 gates open, reviewers null, acceptedPhases empty, medicalApproval false. Current custom audience revision5 preserved.

Next: bounded larynx source/reference audit using retained exact source labels, while keeping source geometry distinct from tissue and phonation concepts. Preserve full-quality offline growth and all earlier external acceptance blockers.

## Local palate tissue supplement · 0.50.0

28 October 2026. The downloadable edition adds two original unscaled SVG concept diagrams, six linked study steps and four answer disclosures. The lesson distinguishes oral epithelium/connective support, regional lining/masticatory contexts, hard-palate support, soft-palate mucosa versus core and labial-frenum terminology. No source-registered cuts, measured proportions, universal keratinization/submucosa, gland counts, motion or clinical restriction inference. The support panels abstract intervening tissue details, not a complete layer stack. Primary-reference acquisition/specimen qualifications remain linked beside each step. No publisher artwork/passages copied.

This is a local supplement, not a new shared learning-catalogue module. No persistence, saved views, new correction contexts or global progress migration are introduced; learning remains 0.48.0 and existing 33 tours/168 steps/128 questions, 1655 contexts/46 modules, 39 backup entries and fingerprint remain unchanged. All 51 hosted and 55 offline GLBs and prior source packets are retained. The hosted palate register points to the downloadable supplement; no assets were reduced to fit hosting. Browser/device, learner, accessibility and scientific acceptance remain open, all 60 gates open, reviewers null, acceptedPhases empty, medicalApproval false. Custom audience revision5 preserved.

Next: integrate offline-only learning supplements into the shared catalogue and backup/review workflow with explicit hosted/local availability and append-only progress compatibility. Keep full-quality offline growth; do not remove content or reduce geometry for the hosted cap.

## Palate source checkpoint · 0.49.0

28 October2026. Six exact female HRA surfaces retain buccal mucosa504, upper/lower lip frenula506/507, mouthfloor508, hardpalate519 and soft-palate mucosa521. The22,581,984-byte selectedGLB preserves755,789positions, normals and376,619orderedtriangles, originalUInt32/UInt16indices, hierarchy/extras and material values including originalBLENDtransparency. No geometry reduction, welding, repair or independent registration. It is the55thofflineGLB; all54previouslocal and51hostedGLBs remain unchanged.

The compact hosted palate.html register adds six identities/search and a separate qualified primary-reference comparison. The local viewer supports one/all-six selection, source±Zframing, orbit/zoom and canonical links. A hard-palate surface label is not independently typed as a bone or mucosal layer; soft-palate mucosa does not supply the whole muscular/glandular palate. Lipfrenula are not clinical restriction assessments. No registered histology, uniform regional keratinization/submucosa, complete mouth, joins, nonintersection or functional swallowing/speech claim. Source material names/alpha values remain metadata, with separate teaching display materials.

The13-member physical packet has19,417,063bytes, manifestSHAcadfc870be070400aca4b0a05c9633993078ad70489c5802f61f2aa5da09ece9. Nineteenbinarypayloads retain exact arrays/GLB in3losslessparts of at most8MiB. The25-member logical packet has47,682,816bytes, manifestSHA1ca2f14bf9f2b5dc7921d03f5f570ceae6b75521856d2722cc41b4a383630aab. An independent original-versus-selection parser passes121assertions/18arrays and source metadata/material/type/hierarchy checks. Source-index seams/exact-coordinate topology remain numerical qualifications, without runtime welding or biological completeness claims.

Four primary references distinguish exactLeeds/NLMsuccess from indexedUMNtext after503/502failures and Kuehn1990abstract-level verification viaPubMedwebtext. DirectPubMedHTTP200was a challenge, retained as non-source content. No bypass or copied artwork/passages. Reference packet10members/210,521bytes, manifestSHA86d17b5a2b2db8e8881f152f0be926204515d456485e0cb3740427eefb7c5f3b.

SeparateThree.jsCPUchecks pass28routes/168visibilitycases/12actualtrianglepicks/28frames with all18arrays/types compared. These do not establish browser/GPU/device/scientific acceptance. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. G60 and all60gates stay open, reviewers null, acceptedPhases empty and medicalApproval false. Learning/review-target content stays0.48.0;39storageentries and current backup fingerprint remain compatible. Totals33tours/168steps/128questions/1655contexts/46modules;46menuentries;femaleoverview11/50. Current custom audience revision5 preserved.

Next: bounded original palate/oral-lining tissue concepts and guided learning, separate from source geometry, with retained primary reference qualifications.


## Dental tissue checkpoint · 0.48.0

28 October2026. Two original unscaled SVGdiagrams add12selectable concepts: a generic single-root tooth with enamel/crown, cementum/root, dentin and soft pulp distinctions plus a preparation callout; and separately identified root-support and gingival-mucosa enlargements. Periodontal ligament is connective tissue between root cementum and alveolar bone, distinct from gingival lamina propria. No tooth numbering, source-registered tissue cuts, fixed proportions, complete apical/canal anatomy, universal gingival keratinization or diagnostic model. The main example shows enamel present; McGill's preparation-related enamel gap is a separate qualification. No external artwork or prose passages copied.

Stage/part/level selection, keyboard diagram targets, previous/next, canonical links, saved views, source support and correction drafts follow existing conventions. Sixguidedsteps/fourdraftquestions bring totals to33tours/168steps/128questions;12newtargets bring1655correctioncontexts/46modules.45atlas-menuentries. All51hosted/54offlineGLBs and lossless dental-source retention remain unchanged. Female overview11/50.

Learning/review-target content advances0.48.0. Explicit append-only compatibility preserves existing0.42.0/0.46.0browser marks/answers; the full pre-update0.46.0learning snapshot proves every old tour/question/source unchanged. Unknown versions remain filtered. New backups include32saved-view modules, sixbookmarkcollections and learning,39entries total. Imports still require exact source fingerprint/current learning envelope; older exported files require their matching edition, without general migration. Keep old folders and export before updating.

Both diagrams were inspected as local librsvg/cairo rasters; state/XML/route/source checks are separate from browser interaction. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. G59 and all59gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. Current custom audience revision5 preserved. Actual browser/Mac/iPad, accessibility, learner, update/backup and independent scientific acceptance remain open.

Next: bounded palate and oral-lining source/reference audit in the retained mouth assembly, keeping full-quality assets offline and tissue concepts separate.


## Dental source checkpoint · 0.47.0

28 October 2026. Four grouped female HRA source objects retain upper/lower gingiva510/511 and lower/upper teeth523/524. The exact60,406,864-byte selectedGLB preserves2,062,129positions, normals and912,467orderedtriangles, originalUInt32indices for510/511/523 andUInt16for524, hierarchy/extras and original material values. No simplification, welding, repair, tooth separation or independent registration. This54thofflineGLB preserves all53previouslocalGLBs and51hostedGLBs unchanged; source quality is not reduced for the hosted cap.

The hosted dental.html register adds four exact group identities/search and a separate primary tissue comparison. The local viewer adds selection, all-four visibility, source±Zframing, orbit/zoom and canonical links. There is no per-tooth identity, numbering, verified tooth count, complete dentition or segmented enamel/dentin/pulp/cementum/periodontal attachment apparatus. Original ginviva spelling and lung_mat/Eyeball_mat source material strings remain metadata, not anatomy. Colours are display choices. Actual detailed lower-gingiva target-device performance remains open.

The original19-member logical packet has128,333,030bytes and manifestSHAf42b60884fbfaf334256c43236b04e5148d6be22b10bff7d03412a762718b1e5. Repository synchronization rejected the large unpacked member, so13binarymembers are stored losslessly in6gzip/tar parts of at most8MiB; physical manifestSHA41139751942571c4ecb571b3c679f2538e0e2339e61baad80cc5e65f8b78c83d. Every original byte is reconstructed and checked; the downloadable GLB stays one full-quality file. An independent original/selection parser passes82assertions across12arrays and checks source types/material/hierarchy and indexed graph topology. Exact-coordinate teeth components are not verified tooth counts; lower gingiva has source nonmanifold/open-edge characteristics and is not repaired. No triangle-intersection or biological-join claim. Four primary reference cards retain exactHTTP200responses, specimen/encoding and preparation caveats;10reference members/202,502bytes, manifestSHA2b10b60bf8de8ee41a52de00fa37258d8c1b2039991f6b66274545ae7f2e9f3a. No copied external artwork or prose passages deployed.

Separate Three.jsCPUchecks pass20routes/80visibilitycases/8actualtrianglepicks/20frames, comparing all12attribute/index arrays and original index types. These are not browser/GPU/device/scientific acceptance. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. G58 and all58gates stay open, reviewers null, acceptedPhases empty and medicalApproval false. Learning/review-target content remains0.46.0; backup fingerprint and all38storage entries remain compatible. Totals remain32tours/162steps/124questions/1643correctioncontexts/45modules;44menuentries;femaleoverview11/50. Current custom audience revision5 preserved.

Next: bounded original tooth/gingival tissue concepts and guided learning, separate from source geometry, grounded in the retained primary references.


## Salivary tissue checkpoint · 0.46.0

28 October 2026. Three original unscaled SVG diagrams add 13 selectable tissue concepts: a selected branched endpiece/duct relationship, secretory-endpiece cross-section with an explicitly separate mucous-cell example, and a new striated-duct epithelial-cell enlargement. Myoepithelial support lies outside secretory cells but inside basal lamina; mitochondria lie in basal cytoplasm between selected membrane infoldings. Geometry, cell/branch/organelle counts, sizes and spacing are illustrative. No copied microscopy, fixed ratios, demilune artifact model, flow/transport measurements or registration inside the six source surfaces is supplied.

Canonical routes, stage/part/level selection, keyboard diagram targets, concept previous/next, saved views, source links and correction drafts follow the atlas conventions. Six guided steps and four draft questions bring totals to32tours/162steps/124questions;13newtargets bring1643correction contexts across45modules.43atlas-menu entries. The backup inventory now covers38storage entries, including31saved-view modules and six bookmark collections plus learning. All51hosted/53offlineGLBs remain unchanged.

Learning/review-target content advances to0.46.0. Existing0.42.0browser marks/answers are retained under an explicit append-only compatibility rule, independently proven against the complete retained pre-update learning snapshot. Unknown versions are still filtered. Backup imports retain exact-fingerprint guards: earlier exported files require the matching old edition, and no general cross-version backup migration is claimed. Export a backup before updating and keep the old folder. New backups cover the new saved views.

The three diagrams were inspected as local librsvg/cairo rasters; state/XML/source/route checks are separate from actual browser behaviour. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. G57 and all57gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. Current custom audience revision5 is preserved. Actual browser, Mac/iPad, accessibility, learner, update/backup and independent scientific acceptance remain open.

Next: bounded dental and gingival source/reference audit in the retained mouth assembly, using retained candidates first and keeping full-quality source assets for offline growth.


## Major salivary source checkpoint · 0.45.0

27 October 2026. Six explicitly named female HRA gland surfaces are audited: bilateral parotid, submandibular and sublingual. The exact 4,060,040-byte selected GLB preserves 79,452 positions, normals, tangents, UVs, 39,470 ordered UInt16 triangles, original hierarchy/extras and material values. Reference indices/offsets are relocated only; no simplification, welding, repair, rescaling or new anatomical registration. Full-quality source assets are included in the offline edition as a 53rd GLB; all 51 hosted and 52 previous offline GLBs remain unchanged.

The hosted salivary.html page adds six source identities/search and a separate primary histology reference comparison. The local edition adds source selection, all-six visibility, source±Z framing, orbit/zoom and canonical links. No new persistent storage, lessons/questions, correction contexts, microscopic geometry, named ducts, secretory simulation, complete-mouth or population reference is claimed. Source-index seams and exact-coordinate topology remain distinct; neither proves biological joins, nonintersection, patency or completeness. See docs/phase-5-salivary-sources.md.

The retained source packet has 38 members/8,442,622 bytes with manifest SHA ec484be9ead56a8f0ebd4597fd25d1c78d218ce7139f4eb5872dfb1dc411bb25; independent original-versus-selection checking passes 157 assertions across all 30 attribute/index arrays. Four primary reference cards distinguish human specimens from the legacy Columbia nonhuman slide context. Exact publisher responses, failed DOI retrieval and no-copied-artwork qualifications remain in the 15-member reference packet, manifest SHA 12c744ed3c3e8c62eea27919387502e6fb5f87d9a9d17dd3e51abd34d7c18b37.

Separate Three.js CPU checks pass 28 routes/168 visibility cases/12 actual triangle picks/28 frames, with all four attributes and index types checked. These are not browser/GPU/device/scientific acceptance. The earlier browser approval-review usage-limit block remains unresolved; no workaround is attempted. G56 and all 56 gates stay open, reviewers null, acceptedPhases empty and medicalApproval false. Learning/review-target content remains 0.42.0, preserving same-source backup compatibility and study marks. Totals remain 31 tours/156 steps/120 questions and 1630 correction contexts/44 modules; female overview11/50;42 atlas-menu entries. Current custom audience policy revision5 preserved; owner offline download is not public distribution or a signed native app.

Next: bounded original salivary tissue concepts and guided study, grounded in retained primary sources, separate from source surfaces. Actual browser/device/update/migration and scientific acceptance stay open.


## Study backup checkpoint · 0.44.0

27 October 2026. One study-backup page exports and restores 37 explicitly inventoried storage entries: same-version marks/answers, 30 saved-view modules and six bookmark collections. JSON stays local. Previewed merge preserves existing answer conflicts; replace touches only included lists. All imported IDs and canonical routes are checked by the existing source records and state parsers. Unknown keys, malformed entries, changed learning/source fingerprints, oversized files and stale previews are rejected before writes. Storage failure rolls back changed entries where storage remains writable; a before-restore download is prepared. Close other study tabs and verify downloads were saved.

The version/source fingerprint includes learning, source/evidence records and parser dependencies; infrastructure-only app release changes keep learning at 0.42.0. Hosted and local copies may transfer manually if compatible. No correction drafts, arbitrary storage, account sync, preferences, camera orbit or automatic migration/updater are included. Keep an exported backup and the old atlas folder, extract updates separately and reuse the same browser/profile/port. See docs/phase-9-study-backup.md.

Pure-state checks cover all 37 entries, malformed/incompatible input, merge/replace, stale previews, unrelated storage and quota rollback. No browser download/import, clipboard, actual Mac/Windows/iPad, GPU, accessibility or scientific acceptance is claimed. Earlier browser approval-review usage-limit block remains unresolved; no workaround attempted. G55 and all 55 gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. All 51 hosted and 52 offline GLBs remain exact; anatomy, 31 tours/156 steps/120 questions and 1630 correction contexts/44 modules are unchanged. Public audience is preserved.

Next: salivary-gland source/reference audit for full-quality offline anatomy growth. Browser/device/update/migration acceptance remains open.




## Portable offline checkpoint · 0.43.0

27 October2026. The first portable offline engineering prototype bundles the existing atlas, all51models and the exact full-quality tongue source as a52ndlocalGLB. A Python3.10+ read-only loopback launcher serves bundled assets with a local-only app connection policy. It requires an installed Python runtime and modern browser/WebGL2; it is not a signed/native app and has no actualMac/Windows/iPad acceptance. All source geometry and attribution remain unchanged. See docs/phase-9-offline-foundation.md.

The new local tongue view maps5original source objects without geometry edits, with source visibility/orbit/zoom/framing and canonical local links. Independent checks pass52HTTPcontract cases,24routes/120actualThree.jsCPUvisibility cases/10picks/24frames, and ZIP/hash/launcher-verify-only proof. All1511atlasresources in the initial working-tree proof were served byte-identically over actualPythonloopbackHTTP; this is not browser traffic, GPU/Mol*, OSlaunch or scientific acceptance. Final delivery is rebuilt from the pushed clean source and reverified, preserving one owner-download identity.

The offline package retains41licence/credit records and localCIFs/figures/diagrams/source records. Optional citations/full-original/validation links still need internet. Mol* contains remote defaults despite local-only wrappers, so the server enforcesconnect-srcself; no complete browser execution/traffic claim is made. Earlier browser approval-review usage-limit block remains unresolved and no alternate browser workaround is attempted.

G54 and all54gates remain open; reviewers null, acceptedPhases empty, medicalApproval false. Female overview11/50,31tours/156steps/120questions and1630contexts/44modules stay unchanged;41menuentries. Learning/review-target content remains0.42.0 to preserve same-version local progress. Hosted-origin progress does not transfer to the local origin; no backup/account sync is implemented. Current public Site policyrevision4 is preserved; the downloadable prototype is an owner copy, with public app distribution and signing still open.

Next: bounded offline progress/saved-view export and restore, with version/source and update guards. Actual target-device/browser tests remain human acceptance work; salivary glands remain the next anatomy study.

## Tongue checkpoint · 0.42.0

27 October2026. The bounded tongue study adds five audited female HRA source objects and thirteen separate original mucosal/papillary/taste-bud concepts. All555960positions/normals and276246orderedtriangles are preserved in the full16646736-byte selectedsourceGLB, without simplification. Full geometry remains outside hosted runtime for the future offline edition. Ten source-axis projections provide the hosted anatomy view; no newinteractive3D, complete mouth or microscopic registration is claimed. All51previousruntimeGLBs remain unchanged.

The28-member source packet is retained under docs/source-archive/hra-oral, manifestSHA8519b20c95759bdeb244bc370fb510b2b7f055c53d2533eba61c23070bf87d3c. Its independent originalGLB parser compares all source arrays, material/index types, metadata/transforms and indexed/exact-coordinate topology. Source patch components are not papilla population counts; shared positions are not proven joins, and intersections were not tested. Exact publisher responses, cached/indexed primary text and failed requests remain distinguished in the11-member reference packet. No external art or passages deployed.

Sixstudy steps/fourdraftquestions bring totals to31tours/156steps/120questions;1630correctioncontexts across44modules;40menuentries. Learning/review-target content advances0.42.0 under the existing older-version progress reset policy. G53 and all53gates remain open, reviewers null, acceptedPhases empty, medicalApproval false. Female overview stays11/50 and public policyrevision4 is preserved. Downloadable/offline delivery remains the long-term direction; no desktop app is built yet.

The original diagrams and source projections were inspected as local rasters; source/static/route checks are separate from browser verification. Earlier cloud-browser access was blocked by automatic approval review due to usage limit; no recovery evidence or alternate workaround. No0.42browser interaction, screenshot, clipboard/bookmark/download or device acceptance is claimed. See docs/phase-5-oral.md and data/oral-browser-check.json.

Next: first bounded downloadable/offline atlas foundation and local asset/launcher proof. The hosted cap now constrains full-quality additions, so preserve the current preview and use the future local edition for growth. Salivary glands remain the next anatomy expansion after that foundation; no storage-only or geometry-degrading workaround.

## Esophagus checkpoint · 0.41.0

27 October 2026. The dedicated esophagus study reuses the exact existing BodyParts3D FJ2563/FMA7131 surface and unchanged same-source stomach context. Thirteen original, unscaled wall and epithelial concepts distinguish the mucosal components, submucosal glands/ducts, regional muscle composition, outer covering, stratified epithelial cells and extracellular basal support. No new3Dgeometry, source microscopy, lumen patency or clinical model. All51priorGLBs remain unchanged;3visibility-matched offline projections are separate fallback images.

The independent source audit verifies all1237positions/normals and2388ordered triangles, original identity fields and exact-source-coordinate seam analysis without runtime welding. FJ2563 has4indexed components/72boundary edges; exact-coordinate analysis yields1component/0boundary edges/Euler2, not a reconstructed lumen or anatomical-completeness finding. Seven primary reference responses and11manifest members are retained and checked; no external art or passages copied. See docs/phase-5-esophagus.md.

Six guided steps/four draft questions bring totals to30tours/150steps/116questions and1612correctioncontexts across43modules;39menuentries. Learning/review-target content now0.41.0; the existing policy clears older-version local learning marks/answers. G52 and all52gates remain open, reviewers null, acceptedPhases empty, medicalApproval false. Female overview stays11/50. Future downloadable/offline direction is preserved; completeness and visual quality remain primary. No desktop application has been implemented.

Browser access was blocked by automatic approval review because of the usage limit. No browser workaround was attempted. Both originalSVGdiagrams and source projections passed local raster inspection; CPU source/route/visibility/picking checks do not establish browser, actual3D/device, accessibility, learner or scientific acceptance. The scoped blocked record is data/esophagus-browser-check.json. Public audience policyrevision4 is preserved.

Next: bounded oral cavity and tongue source/reference audit, then only source-supported separate tissue learning concepts. Preserve earlier source qualifications, all full assets and independent review gates.

## Source retention checkpoint · 0.40.0

26 October 2026. A bounded cleanup removes three unused deployment copies: stomach and biliary isa_element_parts.txt, and the thymus hra-tree.json. Their 2,757,403 gross bytes remain byte-identical in the existing shared runtime collection and in docs/source-archive/runtime-retention-v0.40 at their original relative paths. This is reversible source retention, without changing geometry, teaching media, molecular files, editable downloads or attribution. All 51 runtime GLBs remain byte-identical.

The two metadata tables share the exact old BodyParts3D snapshot in sources/bp3d-detail; its SHA256 is ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761. The shared tree in sources/thyroid-coverage has SHA256 01365974785c6705e9d4681beb905f72572ab48abac33f7a0656bf22afa90fc2. Preserve these exact snapshots, rather than substituting newer files with the same names. Source records retain original filename/hash and add explicit runtimeFile/archiveFile/retentionRecord fields. Two prepare scripts no longer create redundant copies; source parsing, identity checks and geometry conversion are unchanged.

The reproducible prepare-runtime-retention.py script is idempotent and rejects differing source bytes. The independent checker verifies full archive/shared byte equality, unchanged original metadata identity, 978 protected asset/source/vendor files totaling258651053bytes, all51modelhashes and638staticHTMLlinks. Complete before/after source records, the0.39runtime inventory and audit report are retained outside deployment. Later release/package receipts measure net savings after metadata costs; gross duplicate bytes are not presented as exact net savings.

Supported browser QA verifies the source-location map and existing gastric study with2sourceentries. Browser completion of exploratory large metadata downloads could not be confirmed; a large raw text view stalled the browser accessibility API. Those exploratory controls were removed, leaving only the small, tested location-map link in the final source card. Existing editable/source downloads remain unchanged. Screenshot: docs/qa/runtime-retention-browser.jpg. Actual3D/Mac/iPad, accessibility, learner, independent scientific and hosted rollback/restore acceptance remain open.

Learning and correction-target content remain at version0.39.0 because this release changes no lessons or targets. Keeping the learning content version stable preserves existing local study marks and practice answers.

G51 is open; all51gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. Totals remain29tours/144steps/112questions/1597correctioncontexts/42modules/38menuentries. Female whole-body coverage remains11/50. Current public access policyrevision4 is preserved.

Pascal clarified during this milestone that the final atlas should be downloadable for local/offline use and download size is not a primary concern. Prioritize completeness and visual quality, keep originals and reusable assets for that edition, and treat the current website as a hosted research preview. No downloadable desktop application is implemented yet. Do not continue storage-only milestones: next is a bounded esophagus source/tissue learning study using the already retained FJ2563/FMA7131 sample, with source/reference audits and separate original wall/epithelial concepts before learning tasks. Existing source qualifications and scientific/device gates stay open.

## Product direction confirmed · 26 October 2026

Pascal clarified that the eventual atlas should be downloadable and usable locally, rather than constrained to a website. Download size is not a primary concern. Prioritize completeness and visual quality; retain originals and reusable study assets for offline packaging. The current hosted Site is a research preview with its own delivery cap. A downloadable/offline application has not yet been built. Finish the small, reversible duplicate-retention change already underway, then resume anatomy and learning features; do not make further storage-only work the next milestone.

## Female source inventory checkpoint · 0.39.0

26 October 2026. The new female-coverage.html page audits all 50 curriculum entries. Search, five coverage filters, body regions, exact source fields and links to the atlas keep three findings distinct: 11 entries mapped in the pinned overview, seven gaps with qualified related candidates, and 32 gaps without a named candidate in this bounded current-assembly search. It adds no geometry. Female whole-body coverage stays 11/50 and all 51 runtime GLBs remain byte-identical.

The retained HRA united-female v1.10 assembly has 1,160 nodes and 956 meshes. Skeletal root 1003 contains 96 nodes and 81 mesh objects; lower-limb root 1099 contains 61 nodes and 52 mesh objects. These are source object counts, not bone counts. The seven qualified gap rows are sternum and bilateral femur/tibia/fibula. Knee-region objects do not establish complete long bones. Current iliac compact/trabecular tissues are excluded related evidence; the older hip mappings retain their original ilium/ischium/pubis components. Identityless geometry is not classified by shape, and no anatomical absence is claimed.

Current source names count seven cervical, twelve thoracic and six lumbar vertebral objects. The sixth lumbar bone lacks its supplied label and ontology identity; its nucleus has a label but lacks an ontology identity. The sixth-disc name uses generic UBERON:0007255, which does not establish ordinal specificity. The current crosswalk does not fill the missing identities. Adjacent FMA:16037 and the C1 term were checked; the broader C1 label has atlas/C1 synonyms. The usual teaching pattern and separate primary variation study do not identify the HRA donor or validate numbering. No renumbering, diagnosis, variation assignment or sex-wide six-lumbar claim.

Only the 33,963-byte inventory is deployed from the sealed source packet, at dist/sources/female-skeleton-inventory/inventory.json. Its SHA256 is 339c70d95293eb432b2c6101a2cad67263452eb5c05290d08a71430f1588d10c. The 25-member archive, catalogue, retained inputs and reproducible audit are under docs/source-archive/female-skeleton-inventory; manifest SHA256 is 1f6bda6ba58dbc2091d10eb44e4133ee3c02815029466b77ae48432781b38b7a. The full original and exact JSON chunk were reverified against the earlier retained chunks. Replaying with archived inputs regenerates the packet byte-identically after global release/provenance changes. Use audit.py --repo <repo> --out <outside-repo> --retained-inputs <packet>/archive/retained-inputs.

The older full original GLB/source arrays are absent from the bounded retained inputs. Its comparison uses the pinned register, importer, metadata/manifests and packaged runtime JSON. No old per-node extras, old full-original revalidation or old/new array equality are claimed. Current skin node 6 transforms remain unapplied. Four primary reference cards and 29 raw/receipt members are retained under docs/source-archive/female-lumbar-identity; manifest SHA256 is d51f0bef4c3eaf29217118a6d22c509f1120b22df1361a529298c5f0539abb40. The PMC 203 challenge is distinct from successful Europe PMC full XML. No copied artwork or passages.

Independent checks verify all 50 rows, 41 source field links, source hierarchy, lumbar fields, ontology scope and 51 prior GLB hashes. There are 11,475 canonical route/filter cases and 50 atlas selection/link guards. Browser checks cover all filter counts, search/region controls, source records, empty/outside-filter states, keyboard navigation, clipboard/reload, help, menu/card navigation and the actual coverage-gap return link. A wrapped link had an unreliable hit target; a shorter label and 40px inline-flex area fixed it. The selected correction form stayed blank; no report was prepared or submitted. Screenshot: docs/qa/female-coverage-browser.jpg.

Totals remain 29 tours, 144 steps, 112 questions, 1,597 correction contexts and 42 modules; the atlas menu has 38 entries. G50/A48 are open; all 50 gates remain open, reviewers null, acceptedPhases empty and medicalApproval false. Actual 3D/Mac/iPad, accessibility, learner, independent scientific and operational acceptance remain open. Preserve the current public audience at policy revision 4; this milestone changes no access policy.

Next bounded milestone: audit runtime hosting budget and lossless delivery/source retention options before importing more anatomy. Preserve all 51 GLBs, current teaching features, source identities and attribution. Avoid paid infrastructure or model degradation, and keep the 256MiB expanded cap with 1MiB reserve. Earlier female coverage and scientific/device/operational blockers remain open.

## Sternum source-audit checkpoint · 0.38.0

26 October 2026. Two qualified objects from the retained HRA united-female v1.10 assembly are inspectable in a separate source audit. Source-labelled sternum node1004/mesh823 retains4265 positions/normals and8526 triangles; source-labelled manubrium1005/824 retains2520 and5036. All6785 Float32 positions/normals and13562 ordered triangles preserved, source UInt16 values widened to UInt32. Original COLOR_0 bytes remain in archive evidence and are omitted only from teaching display. No repair, welding, smoothing, decimation, mirroring, joining or registration into the older overview. New GLB327816bytes SHA7425872c458b33ef5b52a5c9bcfb4026ed8caaa878a25aa38db798d74e47bad1; all50 prior GLBs byte-identical,51 runtimeassets.

Both source surfaces are closed, connected, Euler2, with no nonmanifold/winding/degenerate/duplicate triangles. They share no exact positions/triangles, but132 trianglepairs intersect. Independently reproduced by a separating-axis algorithm distinct from the packet segment-triangle method. These are computational findings, not completeness, anatomical correctness, fusion or valid independentwholebone counts. No separately xiphoid-labelled object found in the bounded assembly search. Whole-sternum completeness remains unresolved; female overview stays11/50.

Original source1005 UBERON:2001553 resolves to a teleost/Weberian-ossicle/intercalarium context. It is preserved with identityUncertain/ontologyConflict and hidden by default. UBERON:0002205 manubrium of sternum/FMA7486 and0006820 body of sternum/FMA7487 are separate contextual terms, never silent mesh remaps. Five primary references and original wording retained; no copied artwork or textbook passages. Exact reference packet31member hashes verified, manifestc7b8b65a25882ff0c5555c52fcdb479b2d14939ac06957df77b05b772c38c0fb.

Source packet manifestc7be6c9bbf6f335c2f1fee6059192709d2a6d88f4a511163f6ec9222c0ae7974;95400bytes deploy evidence plus manifest,1343469bytes archive-only. Full374505632-byte originalSHA95f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422 reused from prior vagina sixgzipchunks, without another fullsource copy. Independent full-original decoder checks exact arrays, sourcefields/hierarchy/transforms, all raw accessor ranges including colors, topology, bounded discovery and source overlap. Portable packet and installed-layout audits regenerate byte-identically. Never overwrite immutable packet members.

Actual Three.js CPU checks:39 canonical routecases,3restorecases,2unavailable-referenceguards,2select/reveal,8meshvisibility,4trianglepicking and10framing cases. Supported browser verifies navigation, source fields, all3presets, search/hide/restore/allhidden, keyboard, detaildepth, saved/reloaded view, actual clipboard and selected correction context without preparing/submitting. Three samebounds orthographic fallbackimages keep evidence visible when WebGL fails; a clipped-container defect was found and fixed visually. Actual WebGL/Mac/iPad, accessibility, learner and independent scientific acceptance stay open. Browserproof: docs/qa/sternum-page-browser.jpg.

No new quiz or tissue lesson. Totals29tours/144steps/112questions,1597correctioncontexts across42modules,37actual atlasmenuentries. G49/A47open; all49gatesopen, reviewersnull, acceptedPhases empty, medicalApprovalfalse. This returns to Phase1 without accepting it or changing earlier phase blockers.

Current access observed public at policyrevision4, updated2026-10-26T07:46:40.969235+00:00 after the previous private publication. Preserve that existing audience; visible labels now say Research prototype. The app did not change access policy. Historical private-release notes remain history.

Next bounded milestone: inventory current-assembly female skeletal source availability against all50 overview entries and older pinned source, emphasizing part/tissue objects and unresolved lumbar6 metadata. Establish source evidence and external blockers before more geometry; keep51runtimeassets intact and respect the expanded256MiB hosting limit with1MiB reserve.

## Vagina checkpoint · 0.37.0

26 October 2026. One identified vaginal source object is selected from the current HRA united-female whole-body assembly v1.10 (published15June2026, DOI10.48539/HBM637.DWBM.744, CC BY4.0). The graph-processing date9June2026 remains distinct. These are assembly metadata; no dedicated vagina-model version/date/DOI/reviewer is invented. Upstream assembly reviewers have not approved Human Atlas.

Selected node437/mesh406 VH_F_vagina, label vagina, nonobsolete UBERON:0000996, anatomical_structure_of #VHFVagina, source_spatial_entity #VHFemaleOrgans. All4461 original Float32 positions/normals and8780 ordered triangles retained; source UInt16 indices widen to runtime UInt32. Selected node/ancestors426/0 have no transforms. No registration, rescaling, mirroring, repair, welding, smoothing, decimation, normal recomputation or joining. Runtime213700bytes SHA256728f59e24d793cbb31c74966965d25eb2485c76bda449439c3927708b8919d92. All49 prior GLBs unchanged;50 registered runtimeassets. Existing whole-body female coverage stays11/50.

Selected indexed/exact-coordinate topology agrees:138 boundaryedges,2components,Euler2, allpositionsunique; no nonmanifold/winding/degenerate/duplicate triangles. Components2353/2108vertices,4634/4146faces,70/68boundaries,Euler1each are not assigned inner/outer wall-layer identities. Unidentified source-name cervicovaginal_junction child438 is audited/excluded: source label/ontologyid/representation_of all "-", anatomical_structure_of #VHFUterus. It shares138 exact positions/boundaryedges and no triangles with selected437. Coincidence and sourcehierarchy do not resolve its identity or prove a patent cervicovaginal join. No neighboring objects are imported.

Full original374505632-byte assembly SHA25695f0c3d2f918582608692ca1139e8bdb18c147a16470e9ee9af8b276bd77c422 is losslessly retained as six ordered gzipchunks under docs/source-archive/hra-vagina/archive. Compressed181422861bytes SHA25603a8153e0b193cd9bb37276c23356d2c7bbb5a7dc8f9cba930d39d19402f29d7. Full originalJSON/exact accessor ranges, metadata, crosswalk and discovery snapshots remain archive-only. Deploy evidence199364bytes under dist/sources/hra-vagina. Six audit outputs reproduce byte-identically in packet and installed layouts, with complete compressed/uncompressed hashes and source-offset proof. Immutable deliverymanifest SHA256cb549a5e4e2ad8270e8a025885b4528a8f88c8dd2df16df5bfb58c97c61041ae; never overwrite CREDIT.md or manifestmembers. Separate reproduction receipt: docs/vagina-source-reproduction-receipt.json. New official whole-body discovery is evidence beyond earlier bounded standalone catalogue searches; do not relabel those older searches as fresh or universal absence.

Twelve separate original concepts show folded mucosa, lumen, nonkeratinized stratified squamous epithelium, selected basal/intermediate/nucleated superficial cells, polarity, extracellular basal lamina, lamina propria, vessels, smooth muscle and adventitia. Folded wall context and flat epithelial enlargement are separate unscaled representations. Selected cell groups are not exactly three strata or a fixed cell-layer count; superficial cells do not all reach basal lamina. Vessels stay outside the epithelial sheet. No intrinsic vaginal mucosal glands are drawn; cervical/vestibular glands remain separate. No source-registered tissue/cells, uniform thickness, measured hormonal response, pH/microbiome, contraction, pregnancy, disease or clinical assessment.

Eight academic references retain specimen qualifications: Basel humanH&E, Duke human250H&E/trichrome and separate cervical context, MH173 humanH&E explicitly lacks adventitia (other references support outercoat), UNSW teachingcontext withunspecifieddonor, Leeds general epithelial/basallamina context, UAMS separate greater vestibulargland identity. All8 rawfetches200; UNSW separate webopen403 remains distinguished from successfulraw/primarysearch. No third-party images/prose copied. Exact original reference packet/rawHTML retained outside runtime under docs/source-archive/vagina-references; manifest08d81d164f6c6889c4e9b43bc2e9a9a5827f87c2141abf0ec502638377d86a6f. See docs/vagina-reference-audit.md and vagina-reference-receipts.json.

Adds5 guidedtasks and4 draftquestions:29tours/144steps/112questions/1595correctioncontexts across41modules. Atlasmenu36actualentries. G48/A46open; all48gatesopen, reviewersnull, acceptedPhases empty, medicalApproval false, phase5partial. Earlier scientific/device/operational blockers remain open.

Independent complete-originalGLB decoder validates actual source P/N/index arrays, UInt16-to-UInt32 ordered-value equality, source identity/ancestor transforms, selected/excluded topology and138 shared boundaryedges/positions without patency inference. Actual Three.js CPU checks pass:53routecases,1restore,1unavailable-referenceguard,1select/reveal,2actualmeshvisibility,2actualtrianglepicking,5framecases,12SVGtargets. Browser verifies selected source fields/SHA/download/topology, search/hide/restore,12pointertargets, list/SVGkeyboard, detaildepth, saved/reloadedstate and actualclipboard canonicalURL. Selected lamina-propria correction context verified without preparing/submitting; all5lesson tasks and gland-context grading/sourcefeedback pass. Two source projections and wholewall/epithelial diagram visually inspected; plot-title clipping and unintended filled fibre paths corrected. WebGL2 cannotinitialize; actual browser3D/Mac/iPad, accessibility, learner and independent anatomy/histology/illustration acceptance stay open. Browser records: docs/qa/vagina-browser-observations-0.37.json and vagina-concept-browser.jpg.

Next runnable milestone returns to Phase1: bounded female sternum/manubrium source availability and geometry audit using this newly retained assembly. Nodes1004/mesh823 sternum and1005/mesh824 manubrium are candidates, with exact metadata recorded in docs/female-sternum-next-candidates.json. Establish whole-bone completeness versus part scope, hierarchy, actual overlaps/duplication, frame and topology before any new coverage. Do not duplicate aggregate/part geometry, treat knee fragments as whole long bones or claim complete female skeleton/resolved lumbar numbering. Keep originals outside runtime and recheck256MiB expanded hosting budget before import.

## Urethra checkpoint · 0.36.0

25 October 2026. Added a bounded urethra study with two historical standalone HRA release-container v1.2 source objects and twelve separate epithelial/supporting-tissue concepts. The file is not a current dedicated catalogue model v1.2. Dedicated model version, creation date, DOI and reviewer remain unavailable/null; library-level release citation and the publisher's global CC BY4.0 licence are retained.

Original VH_M_Urethra.glb:176,688bytes, SHA256 5cd26495cb6c674e04393ea3ed467c0ab29af870a591623f822b7e0adde4d62d, Git blob SHA1 a7ea134891dd3c09950fe4eb6c0e6d656f7aea42, immutable ccf-releases commit b036a91aaf7234f462b1249d4a5f4fb0e982f412. Runtime148,376bytes SHA256 3a6a0d9b6a13338142ad18fd7f136d6bffb0018c55cf07f674f5b4e3bfd78021. All3,609 original Float32 positions/normals and4,964 ordered triangles retained in #VHMaleOrgans coordinates. Runtime indices UInt32; original COLOR_0 omitted only from teaching display, retained in raw files. No source node/ancestor transforms, app registration, rescaling, mirroring, repair, welding, smoothing, decimation or joins. All48 prior runtime GLBs unchanged;49 total.

Node1/mesh0 VH_M_other_urethra (ur-male-1) has label, ontologyid and representation_of all "-". Its source name alone does not establish anatomical identity or regional extent. Unidentified and hidden by default, separately inspectable:991vertices/1655triangles,327 boundary edges,2components,Euler0. Node2/mesh1 VH_M_prostatic_urethra (ur-male-2) is labelled prostatic urethra, nonobsolete UBERON:0001335:2618vertices/3309triangles,2057 boundaries,2components,Euler-65. Original material name ureter_mat3 is metadata, not ureter identity. Indexed/exact-coordinate topology agrees; no nonmanifold, winding, degenerate, duplicate/shared-position triangles. Open/disconnected surfaces remain unchanged and do not establish a complete tract, patent lumen or anatomical accuracy.

Historical release-v1.1 positions and normals differ on both objects; ordered indices and source colours match. No identical-geometry claim or realignment. Retained current bladder/pelvis crosswalks have no urethra-labelled rows: metadata availability evidence, not universal geometry absence. Audited BP3D generic urethra FJ3148/FMA19667 is not imported. Raw originals and large snapshots are versioned under docs/source-archive/hra-urethra; small evidence and portable audit under dist/sources/hra-urethra. Five offline outputs reproduce byte-identically in packet and installed layouts. Immutable source delivery manifest SHA256 1fb39a0461e75288b5c728df8deebaca59d50a3e99dca58b51be8d665100a099; never overwrite CREDIT.md or manifest members. Teaching reference manifest41da58a4c2b7e3fead176668bd589ef04c8c480e5d25d893a5ee397d101d6c6b.

Twelve original concepts distinguish urethra/ureter route context, reference/regional variation, urothelial, columnar/pseudostratified and nonkeratinized stratified-squamous examples, lumen, polarity, basal lamina, supporting lamina propria, vessels, distinct smooth/striated muscle examples and mucous glands. Three separate epithelial strips are not a continuous source-registered map or a universal proximal-to-distal sequence for both sexes. Stratified superficial cells sit above deeper cells and do not all touch basal lamina. Vascular symbols remain outside the epithelial sheet. No fixed layer counts, cell ratios, source glands/cells, complete vascular/nerve inventory, functional sphincter, measured voiding/transport, disease or clinical model.

Eight primary/academic references retain specimen limits: Carlile female primary study16women19–82 without cohort percentages or universal extent; Columbia historical Human-or-Rabbit penile specimen is ambiguous; Karam muscle study is ten human male fetal specimens, not an adult reconstruction. Iowa State manual explicitly supports the selected nonkeratinized example. Yale raw503 is distinguished from successful primary search retrieval; PubMed raw203 challenges are not successful abstract downloads. No copied micrographs or third-party illustrations. See urethra-reference-audit.md and urethra-reference-receipts.json.

Adds5 guided steps and4 draft questions:28 tours/139steps/108questions/1578 correction contexts across40modules. Atlas menu35 actual entries. G47/A45 open; all47 gates open, reviewers null, acceptedPhases empty, medicalApproval false, phase5 partial. Corrected an older coverage-page learning summary to actual28/139/108. Earlier scientific/device/operational blockers remain open.

Independent source GLB parser and actual Three.js CPU checks pass:74 route cases,2 restore,2 unavailable-reference guards,2 source select/reveal,8 actual mesh-visibility,4 actual triangle-picking,10 frame cases and12 SVG targets. Supported cloud Chrome verifies both source records/download/SHA/topology, search, hide/reveal/restore and both presets, all12 SVG pointer targets, list/SVG keyboard, detailed explanation, saved/reloaded state and actual clipboard canonical link. Selected squamous correction context is verified without preparing/submitting a report. All5 lesson tasks and squamous-question grading/source feedback pass. Four source projections plus upper/middle/lower diagram inspected; narrow source-projection ticks corrected. WebGL2 cannot initialize: browser3D, actual Mac/iPad, accessibility, learner and independent anatomy/histology/illustration acceptance remain open. Browser evidence: docs/qa/urethra-browser-observations-0.36.json, urethra-page-browser.jpg and urethra-concept-browser.jpg.

Next runnable milestone: bounded vagina availability/geometry audit using retained catalogues/tables first. Establish actual reference coverage, identities, provenance, frames, topology and missing structures before separate mucosal/epithelial concepts. No source joins to uterus or other modules, patent joined lumens, uniform epithelial thickness, measured hormonal response, disease or clinical interpretation. Keep raw originals outside runtime and recheck the256MiB expanded hosting limit.

## Prostate checkpoint · 0.35.0

25 October 2026. Authentic current HRA prostate v1.2 (15 June2024, DOI10.48539/HBM545.CTNV.442) supplies18 source mesh objects. Bounded core selection retains14 objects:8 bilateral zone/stroma surfaces, apex/base, identified generic prostate-duct object, one unidentified source-name-only object, prostatic utricle and verumontanum. Four neighboring vas-deferens/seminal-vesicle/ejaculatory-duct objects are audited and excluded. Current source frame #VHMaleOrgans remains separate from the BodyParts3D modules; source placements are not applied. Default view contains13 identified objects; all14 selectable. There are9 distinct resolved source ontology concepts, not13 distinct concepts.

All70,351 original Float32 positions/normals and140,231 ordered triangle values retained; runtime indices UInt32. No selected node/ancestor transforms, app registration, rescaling, mirroring, repair, welding, smoothing, decimation or anatomical joining. Node9 source COLOR_0 is retained in raw original and omitted from runtime teaching colours. Normals are not recomputed. All47 earlier runtime GLBs remain byte-identical; total48 registered3D assets.

Current GLB4,086,520bytes SHA b456bf89571b8ad46f7c01941cdc45d6c2176c1554849755b009819231142321. Historical v1.1 GLB4,086,328bytes SHA ec1023e0a1b81f71865872bb720404abc7bb6378a54ac71fa9f24579b097f48a. All14 selected P/N/ordered-index arrays match exactly. Current metadata corrects FMA representation IRIs and the excluded seminal-vesicle label; only excluded vas nodes3/4 change arrays and carry rotation/scale100. No transform baking is performed. Current crosswalk removes a historical phantom prostatic-urethra row; neither original GLB has a urethra mesh. Current metadata/graph/crosswalk, historical records,15 exact nonobsolete OLS replies, complete source hierarchy and primitive audit are retained.

Source node12 (VH_M_prostate_duct_L) still has ontologyid and representation_of "-" and no current crosswalk row. It is explicitly unidentified, hidden by default and separately inspectable; no identity inferred from the right source object. Both duct objects have15 disconnected surface components and Euler0, not a verified single patent tube. Selected source-index/exact-coordinate boundary counts total423: verumontanum126, apex84, base179, central-right16/left18. Nonmanifold/winding/degenerate/duplicate-position/shared selected triangles are zero. Open patches and disconnected components remain unchanged and do not establish anatomical accuracy, tissue volumes or luminal patency.

Original current/historical GLBs and large retained tree are versioned under docs/source-archive/hra-prostate, outside runtime. Small source evidence and portable audit under dist/sources/hra-prostate. Five audit outputs reproduce byte-identically offline in source and installed layouts. Final immutable delivery manifest SHA9ca392c40810df8f6835516bb758dec46e01dd7e1ee07112fa1774ed55eb558b; reproduction receipt ec9157c93c3572e46de68b4a3a1e6339c9c5f33bbd2f8db74037527b825f90c9. Never overwrite packet CREDIT.md or other manifest members. Current source CC BY4.0; upstream reviewer credit does not approve this app.

Twelve separate original normal-tissue concepts distinguish tubuloalveolar gland/lumen, variable glandular epithelium, luminal secretory and basal cells, polarity, extracellular basal lamina, fibromuscular stroma and its connective/smooth-muscle components, excretory duct concept and qualitative secretion. Selected basal cells lie under/between luminal cells; no mandatory luminal-cell basal contact or continuous basal-cell sheet. Basal cells are not stromal muscle or salivary-type myoepithelial cells. The upper gland profile and separate duct have a concept-only dotted connector. No microscopic source registration, histological zone map, fixed cell ratios, full cell inventory, measured secretion/contraction, disease, PSA, fertility or clinical model. Primary University of Toronto study links to verified PubMed abstract1691595; original PMC raw203/web qualification remains in receipts. Yale raw503 is distinct from successful primary web retrieval.

Adds5 guided steps and4 draft questions:27 tours /134 steps /104 questions /1560 correction contexts across39 modules. Atlas menu34 actual entries. G46/A44 open; all46 gates open, reviewers null, acceptedPhases empty, medicalApproval false, phase5 partial. Earlier scientific/device/operational blockers remain open.

Independent source parser/GLB decoder, metadata/current-historical comparison and actual Three.js CPU checks pass:2934 route cases,14 unavailable-reference guards,448 actual mesh visibility,28 actual triangle-picking and78 frame cases. Supported Chrome verifies all14 source selections,6 presets, unidentified raw fields/current download/SHA, open-patch qualification, search/hide/restore,12 SVG pointer targets, list/SVG keyboard, detail depth, saved/reloaded state, actual clipboard canonical URL, selected correction context without submission,5 lesson tasks, basal-cell question grading/source feedback and atlas/coverage-card navigation. Six source projections and upper/lower diagram visually inspected; subplot ticks and gland/title spacing corrected. Actual WebGL2 cannot initialize; browser3D, actual Mac/iPad, accessibility, learner and independent anatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded urethra availability/geometry audit using retained catalogues/tables first. Establish actual reference coverage, identities, frames, topology and missing structures before separate regional epithelial concepts. No invented joins to other modules, source patency, universal epithelial lining, measured voiding/transport, disease or clinical interpretation. Continue to keep new raw originals outside runtime and check the256MiB expanded hosting budget before packaging.

## Paired ductus deferens and seminal vesicle checkpoint · 0.34.0

25 October 2026. Pascal explicitly asked to combine the next two milestones. The next planned ductus deferens study is paired with the closely related seminal vesicle study in one private release. Future “continue” requests default to one bounded milestone unless the user specifies otherwise.

Four exact BodyParts3D4.0 IS-A99 side-specific surfaces: deferens left FJ3135/FMA19236 (863 positions/normals,1110 triangles), right FJ3140/FMA19235 (787/944); seminal left FJ3137/FMA19388 (244/370), right FJ3143/FMA19387 (235/360). Total2129 positions/normals and2784 ordered triangles. Generic FMA19234 and FMA19386 aggregates are excluded; six exact nonobsolete FMA terms verified. Original full headers, licence, identity tables and raw files retained. Header volume/bounds are metadata, not app measurements.

Positions=(x,z,-y)*0.001 then Float32; normals=(nx,nz,-ny) then Float32 without recomputation; original ordered UInt32 faces. No runtime weld, repair, smoothing, further reduction, mirroring, source joins or app registration. Both modules pin the same45-asset0.33 baseline; all45 earlier GLBs remain unchanged. There are47 registered runtime3D assets.

Deferens indexed boundaries624/592, components32/48, Euler−4/19. Exact-coordinate analysis only:555/472 unique vertices, one component each, zero boundary/nonmanifold/winding edges, Euler0 each. Coarse one-handle surfaces do not identify internal lumens or prove patency. Seminal indexed boundaries126/132, components3/1, Euler−4/−11; coordinate analysis187/182 unique vertices, one component, zero boundaries/nonmanifold/winding, Euler2 each. Zero degenerate/duplicate-position/shared cross-side triangles; no anatomical accuracy inferred. Runtime seam vertices/normals remain untouched.

Retained HRA2292-path/88-catalogue evidence is dated24October, searched locally for each new organ without repeating remote searches or claiming25October freshness. Full retained142903898-byte official ZIP SHA40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e and2234 member CRCs reverified25October. Full ZIP excluded from project payload. Raw originals/large tables under docs/source-archive/bp3d-deferens and bp3d-seminal; small immutable source evidence and portable audit under dist/sources. Offline audit reproduction passes byte-identically after import. Current CC BY4.0 and original legacy CC BY-SA2.1 Japan notices explicit. Do not overwrite packet CREDIT.md or any immutable manifest item.

Ductus12 concepts distinguish folded mucosa, lumen, pseudostratified principal/basal cells, nonmotile actin stereocilia, basal lamina, lamina propria, selected shaft inner-longitudinal/middle-circular/outer-longitudinal muscle plan and adventitia. Regional variation remains explicit. Seminal12 concepts distinguish complex folds/apparent profiles, variable simple/pseudostratified columnar lining, secretory/basal cells, polarity, basal lamina, lamina propria, muscle/adventitia, lumen and qualitative fluid contribution. Apparent cavities are not independent glands/alveoli; seminal vesicle is not sperm-production/storage tissue. Generic diagrams have no source registration, fixed cell ratios, measured secretion/transport/contraction, verified joins/patency or fertility/clinical model. Duke/SIU non-human specimens remain qualified. Yale raw-fetch failures are distinct from successful primary web retrieval.

Adds10 guided steps and8 draft questions. Totals26 tours /129 steps /100 questions /1530 correction contexts across38 modules. Atlas navigation has33 actual entries. G44/G45 and A42/A43 open; all45 gates open, reviewers null, acceptedPhases empty, medicalApproval false, phase5 partial.

Independent source parser/GLB decoder and actual Three.js CPU checks pass per module:87 routes,2 unavailable-reference guards,8 mesh-visibility,4 triangle-picking and10 frame cases. Supported Chrome verifies both identities/raw hashes/archive links, source presets/search/hide/restore,24 total pointer targets, list/SVG keyboard, detail depth, saved/reloaded state, actual clipboard canonical URLs, selected correction contexts without submission,10 guided tasks and one new question’s grading/source feedback per module. Eight offline projections and upper/lower SVG views inspected; caption/label/subplot-title issues corrected. Actual WebGL2 cannot initialize. No actual browser3D/Mac/iPad, accessibility, learner or independent scientific acceptance.

Next runnable milestone: bounded prostate availability/geometry audit using retained catalogues/tables first. Establish source identities, reference provenance, frames, topology and gaps before separate glandular/stromal concepts. Do not infer source histology, zonal boundaries, patent joined ducts, measured secretion, disease or clinical interpretation.

## Epididymis checkpoint · 0.33.0

Checkpoint 24 October 2026. Two BodyParts3D4.0 IS-A99 surfaces retain exact identities: left FJ3136/FMA18257 (184 source positions/normals, 238 triangles) and right FJ3141/FMA18256 (115 positions/normals, 76 triangles). Generic FMA18255/BP8142 aggregates those same two elements and is not duplicated. Three exact nonobsolete FMA terms, full original OBJ headers, table mappings, current publisher licence and source provenance are retained. Source header bounds/volume strings remain metadata, not app measurements.

The source audit reuses the retained bounded HRA catalogue/repository availability evidence instead of repeating the same search. The retained full official IS-A99 ZIP hash40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e and all2,234 member CRCs are reverified; exact selected members match retained originals. The142,903,898byte ZIP stays outside the project payload. Selected raw OBJs and large tables are versioned under docs/source-archive/bp3d-epididymis; small evidence, metadata, licence and offline audit are in dist/sources/bp3d-epididymis. Current CC BY4.0 and legacy OBJ CC BY-SA2.1 Japan notices remain explicit.

All299 source positions/normals and314 ordered triangles survive documented conversion: positions=(x,z,-y)*0.001 then Float32, normals=(nx,nz,-ny) then Float32 without recomputation, ordered UInt32 indices. No runtime welding, repair, further reduction, smoothing, mirroring, clipping, source joining or app registration. All44 earlier runtime GLBs are unchanged.

Source-index normal seams produce114left/112right boundary edges,11/21 components and Euler8/21, with all184/115source vertices used. Exact-coordinate welding for analysis only yields121/38 unique positions, one component each, zero boundaries/nonmanifold/winding conflicts and Euler2/0. The coarse right one-handle surface is not an identified internal epididymal duct or proof of patency. Zero degenerates, duplicate-position faces and shared cross-object faces do not establish anatomical accuracy, histology or functional connections. Original seam vertices/normals/triangles remain intact; the right feature and source interpretation require independent review.

Twelve separate original concepts distinguish one coiled duct, section-plane profiles, pseudostratified epithelium, principal/basal cells, nonmotile actin stereocilia, epithelial polarity, basal lamina, external muscle/stroma, lumen and sperm symbols. Principal cells retain basal and luminal contact; short basal cells end below lumen. Different nuclear heights, separate basal-cell domes and visible principal basal feet preserve the selected relationships. Long apical microvilli have no beating arrows. Muscle and vascular/stromal symbols stay outside epithelial basal lamina. The circular section is a separate generic profile, not a traced source correspondence or a universal head/body/tail map. No fixed ratios, source sperm counts, measured maturation/transport, complete duct continuity, puberty state or fertility model.

Adds five guided steps and four draft questions. Totals:24 tours /119 steps /92 questions /1,494 correction contexts across36 modules. G43/A41 open; all43 gates open with reviewers null, acceptedPhases empty and medicalApproval false. Phase5 remains partial.

Independent source conversion/identity/topology and actual Three.js CPU checks pass:87 route cases, two unavailable-reference guards, eight mesh visibility, four triangle-picking and ten frame cases. Supported Chrome verifies actual source fields/archive/hash, right feature qualification, source presets/search/hide/reveal/restore, all12 SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, clipboard canonical link, actual selected correction context, five lesson tasks, atlas navigation and a new question's grading/source feedback. Diagram and four offline source projections visually inspected. WebGL2 cannot initialize here; actual browser3D/device, accessibility, learner and independent reproductive anatomy/histology/illustration acceptance remain open.

The inherited initial reference value in the existing male-only testis viewer is corrected to male; its source geometry is unchanged and its existing regression checks remain required.

Next runnable milestone: bounded ductus deferens availability/geometry audit using retained catalogues and identity tables first. Establish identities, laterality, frames, topology and gaps before separate epithelial/wall concepts. No invented duct joins, patency, measured transport/contractility, fertility or source histology.

## Testis checkpoint · 0.32.0

Checkpoint 24 October 2026. Two BodyParts3D 4.0 IS-A99 testis surfaces are supplied: left FJ3138/FMA7212 (107 vertices, 210 triangles) and right FJ3142/FMA7211 (108 vertices, 212 triangles). The generic FMA7210/BP8579 aggregate maps to those same two elements and is not duplicated. Three exact nonobsolete FMA terms, complete raw headers, source identities and current/earlier table mappings are retained. The current identity table changed globally, but these selected mappings remain identical; other modules' tables are unchanged.

The source audit checks all 2,292 pinned/current HRA repository paths and the 88-entry current official catalogue without a testis model. This is a bounded availability result, not a universal absence claim. The official BodyParts3D archive is 142,903,898 bytes, complete SHA25640665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e, with all 2,234 member CRCs verified. Independently range-extracted selected members match the complete archive. The large ZIP is excluded from the project payload; exact raw selected OBJs, table snapshots, licence, metadata and verification receipts are retained. Current publisher CC BY4.0 and original legacy CC BY-SA2.1 Japan notices remain explicit.

All 215 source positions/normals and 422 ordered triangles are retained through documented conversion: positions=(x,z,-y)*0.001 then Float32; normals=(nx,nz,-ny) then Float32 without recomputation. No further reduction, repair, smoothing, welding, mirroring, clipping or app registration. Source reduction and the constructed adult male anatomical reference remain qualified. Both indexed and coordinate-welded topology checks are closed connected genus-zero surfaces with zero boundary/nonmanifold/winding/degenerate/duplicate/shared-position faces. These properties do not establish anatomical accuracy, histology, tissue volumes or function. Raw header bounds/volume strings are source metadata, not app measurements. All 43 earlier runtime GLBs remain byte-identical.

Twelve original, separate concepts distinguish capsule, seminiferous tubule, basal lamina, peritubular myoid cell, Sertoli support, Sertoli-Sertoli junction, spermatogonium, selected primary spermatocyte, spermatid, lumen, interstitium and Leydig cell. The epithelial strip shows continuous adjacent Sertoli cells, separate germ cells in interface pockets, a short direct Sertoli contact above the distinct basal lamina, and myoid symbols outside. Vascular/Leydig symbols remain interstitial. Selected germ-cell positions are not a uniform radial conveyor, a complete stage series, all-primary-stages adluminal rule, fixed cell ratio or source registration. No sperm output, puberty state, measured hormones, fertility assessment or connected patent duct system is supplied.

Adds five guided steps and four draft questions. Totals: 23 tours / 114 steps / 88 questions / 1,476 correction contexts across 35 modules. G42/A40 open; all 42 gates open, reviewers null, acceptedPhases empty and medicalApproval false. Phase 5 remains partial.

Independent source conversion/identity and actual Three.js CPU checks pass: 87 route cases, two unavailable-reference guards, eight mesh visibility, four triangle-picking and ten frame cases. Supported Chrome verifies actual source fields/archive link, search, presets, hide/reveal/restore, all twelve SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, clipboard canonical URL, selected correction context, lesson/atlas navigation and the new junction question's grading/source feedback. Source checksum overflow was observed and corrected; panel scroll/client widths now match. Upper/lower concepts and four offline source projections visually inspected. WebGL2 cannot initialize here; actual browser3D/device, accessibility, learner and independent reproductive anatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded BodyParts3D epididymis source audit, establishing actual geometry, identities, specimen/reference provenance, frames, topology and missing structures before separate epithelial/cell concepts. Reuse the retained HRA absence evidence unless new information appears. No invented duct joins, patency, sperm maturation rates, measured transport, fertility or source microscopic registration.

## Ovary checkpoint · 0.31.0

Checkpoint 24 October 2026. Two HRA Visible Human Female whole-ovary surfaces retain all 421 Float32 positions/normals and 834 ordered triangle values in their original coordinates. Source labels FMA:7214 left and FMA:7213 right are retained; four raw nonobsolete OLS terms independently verify those identities and current UBERON counterparts. No app registration, repair, rescaling, mirroring, smoothing, decimation or inferred internal structures. All 42 earlier runtime GLBs remain byte-identical.

Immutable historical model v1.1 pins (6 May 2022, v2.0 metadata linking v1.2-container geometry, CC BY 4.0) remain the imported source. Current official v1.3 files have exactly the same positions, normals and ordered indices; only exporter and node metadata differ. Current raw files, crosswalks, graph/placement metadata, discovery and availability receipts are retained. Current placements are not applied. Both original source-index and exact-position topology checks find closed connected genus-zero surfaces, no boundaries, nonmanifold edges, degenerates, duplicate faces or shared position-only triangles. Computational integrity does not establish anatomical accuracy.

Twelve original, separate concepts distinguish cortex, medulla, stroma, a follicle, oocyte, granulosa, zona pellucida, follicular basal boundary, inner/outer theca, antrum and cumulus. The regional transition is indistinct; the cortex also has blood supply. One generic antral relationship example shows a supported oocyte connected to the granulosa wall, an extracellular coat distinct from the basal boundary, and vascular symbols outside that boundary. No fixed cell ratios, measured layer widths, source follicles/counts, reserve, meiotic state, stage series, cycle calendar, hormone/ovulation model, fertility or pregnancy prediction.

Adds five guided steps and four draft questions. Totals: 22 tours / 109 steps / 84 questions / 1,458 correction contexts across 34 modules. G41/A39 remain open; all 41 gates open with reviewers null, acceptedPhases empty and medicalApproval false. Phase 5 remains partial.

Independent source-byte/identity and actual Three.js CPU checks pass: 87 route cases, two unavailable-reference guards, eight mesh visibility, four triangle-picking and ten frame cases. Supported Chrome verifies source identities/download links, search, hide/reveal/restore, source presets, all twelve SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, clipboard canonical URL, actual selected correction context, lesson/atlas navigation and one new question's grading/source feedback. Tissue/follicle layout and four offline source projections visually inspected. WebGL2 cannot initialize here; actual browser3D/device, accessibility, learner and reproductive anatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded testis source audit, establishing geometry, specimen/reference provenance, source identities, frames, topology and missing structures before separate seminiferous/cell concepts. No invented sperm counts, fertility assessment, hormone measurements, puberty staging or microscopic registration.

## Uterus and uterine-tube checkpoint · 0.30.0

Checkpoint 24 October 2026; primary source packet retrieved 23 October. Eighteen HRA objects retain their original geometry: ten in the uterus file and four in each left/right tube file. Seventeen have nonobsolete source ontology identities, including source-labelled ampulla, isthmus, fimbria and infundibulum on each side. One uterus-file object has no label or ontology/representation ID. Its original node name remains traceable, but it is displayed as unidentified and excluded from the default assembly. The default shows16 labelled objects, keeping the anterior and posterior source walls as alternatives. Selecting either wall switches the displayed variant; both original geometries remain intact. A separate preset or explicit selection allows inspection without assigning an invented anatomical identity.

The uterus catalogue title/file/extras identify a female reference, while its description says Visible Human Male. This conflict remains prominent and unresolved. Tube metadata identifies Visible Human Female. No donor-sex, pregnancy, menstrual-state or population comparison is claimed. The generic abdominal-ostium object retains its original source identity without a side, a functional opening or a lumen-patency claim; its anatomical role and placement require independent interpretation.

All 38,458 Float32 positions/normals and 73,235 ordered triangle values are preserved in original coordinates. No source node transforms exist and all mesh source_spatial_entity fields name #VHFemaleOrgans. The assembly applies no registration, anatomical joining, rescaling, mirroring, repair, welding or decimation. Source materials/colours are replaced for teaching; display root recentering does not alter stored geometry. All 41 previous runtime GLBs remain unchanged. Source-index boundaries total3,569; exact-position welding for analysis leaves1,663, with0 nonmanifold edges, degenerates, duplicate-oriented-PN triangles or exact cross-object PN overlaps. Some wall boundaries are coordinate seams. A position-only audit, ignoring normal/winding differences, finds234 shared triangles between anterior/posterior source walls and one duplicate inside the anterior object. Exclusive wall views prevent both walls displaying together; no source triangles are removed or repaired. Remaining open surfaces do not establish closed volumes, connected lumens or functional transport.

HRA v2.0 metadata links v1.2-container GLBs, modelv1.1 dated6May2022, explicitly CC BY4.0. Pinned Git/CDN byte identity, raw metadata, source hierarchy/catalogues,17 raw ontology replies, provenance and portable audit are retained. Full originals live in docs/source-archive/hra-uterus in the versioned project; the app links the correct pinned original by sourceFile. This bounded historical packet is not a claim to import the latest portal models.

Twelve separate original concepts distinguish endometrium, surface epithelium, gland, stroma, functional/basal regions, myometrium, an endocervical mucus example, tubal folds, ciliated and secretory cells, and tube smooth muscle. Functional/basal regions use qualitative shading without a universal sharp boundary. The wall, cervical example and tube-lining profile remain separate. No complete serosal coat, fixed cell proportions, cycle calendar, hormone model, pregnancy simulation, measured transport, patent connected organ lumens or registered microscopy is supplied. On desktop, the explanation panel now remains visible while lower diagram targets are explored; actual device acceptance remains open.

Adds five guided steps and four questions:21 tours /104 steps /80 draft questions /1,440 correction contexts across33 modules. G40/A38 open; all40 review gates open with reviewers null. acceptedPhases empty, medicalApproval false and phase5 remains partial.

Independent source-byte/identity/topology and actual Three.js CPU checks pass:3,093 route cases,18 unavailable-reference guards,576 mesh-visibility cases,36 triangle-picking cases and82 frame cases. Supported Chrome checks unresolved identity/default exclusion, three source download links, ampulla search/hide/restore, cervical reveal, exclusive wall switches and saved/reloaded wall choice without a selected object, all12 SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, clipboard URL, actual selected correction context, lesson and atlas navigation. Upper/lower diagram and six offline projections visually inspected. WebGL2 cannot initialize here; actual browser3D/device, accessibility, learner and reproductive anatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded ovary source audit, establishing geometry, reference/specimen provenance, laterality, source identities, frames and missing structures before separate follicular/cell concepts. No invented follicle counts, cycle staging, ovarian reserve, pregnancy model, registration or clinical interpretation.

## Spinal-cord checkpoint · 0.29.0

All 29 female and 30 male HRA spinal-cord segment surfaces are now selectable. The female reference has C1–C8, T1–T12, L1–L5 and S1–S4; male additionally has S5. Female S5 and both coccygeal segments remain unavailable. Cord segments are not vertebral levels. Female metadata describes six lumbar vertebrae; no sixth lumbar cord segment is inferred. Original source names and node order, including ordinal aliases and a typographic variant, are retained; the list uses natural segment order.

The import preserves all 156,286 Float32 positions/normals and 305,270 ordered triangle values in separate original frames. Source colours/materials are replaced for teaching, with no repair, decimation, rescaling, mirroring or registration to other modules. Source-index and exact-position-welded boundaries remain 5,672 female / 1,624 male; there are no nonmanifold edges, degenerates, duplicate-oriented-PN triangles or exact cross-object PN overlaps. Open segment surfaces are not watertight tissue volumes or functional neural circuits. Reference resolution differs markedly and does not establish sex differences. All 39 earlier runtime GLBs remain unchanged.

HRA v2.0 catalogue metadata explicitly links v1.2-container source GLBs, spinal-cord model v1.0, dated 6 May 2022, CC BY4.0. Official CDN bytes match pinned Git sources. All 59 representation URIs agree with their source ontology IDs; 30 UBERON terms are nonobsolete. Raw GLBs live in docs/source-archive/hra-spinal in the versioned project; metadata, catalogues, source audit, raw ontology replies, provenance and byte-identity receipts are retained in the web packet. Pinned source download links remain visible. These files are separate source references, not aligned to the app skeleton or brain.

The separate original 12-part concept distinguishes inner gray matter, surrounding white matter, dorsal/ventral horns, ependymal canal lining, sensory dorsal-root entry, ganglion somata, ventral motor exit, mixed spinal nerve, interneurons and ascending/descending directions. The sensory soma sits on a side branch within the ganglion symbol, and mixed-nerve sensory/motor axons remain distinct. No compulsory dorsal-horn synapse, complete reflex, named tract boundaries, measured activity, source lumen patency or clinical localisation is inferred. No tissue, roots, ganglia, nerves or meninges are separately segmented by the gross source.

Adds five guided steps and four questions: 20 tours / 99 steps / 76 draft questions / 1,406 correction contexts across 32 modules. G39/A37 are open; all 39 gates remain open with reviewers null. acceptedPhases remains empty, medicalApproval false, phase5 partial.

Independent source-byte/identity/topology and actual Three.js CPU checks pass: 4,986 route cases, 59 reference switches, 944 mesh-visibility cases, 118 triangle-picking cases and 123 frame cases. Supported Chrome checks source identity, C1 switching, missing female S5, search/hide/restore, sacral preset, all 12 SVG targets, list/SVG keyboard, detail depth, saved/reloaded state, clipboard URL, actual selected correction context and lesson entry. Upper/middle/lower diagram and four offline source projections visually inspected. WebGL2 cannot initialize in this browser, so actual browser3D/device, accessibility, learner and independent neuroanatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded reproductive/pelvic source audit beginning with uterus/uterine-tube coverage, identities, specimen/reference provenance, frames and missing structures before separate tissue concepts. No invented tubes, lumen patency, cycles, pregnancy simulation, registration or clinical interpretation.

## Brain checkpoint · 0.28.0

Twenty selected HRA/Allen atlas objects per body reference,40 total. Five bilateral cortical regions (precentral, postcentral, superior frontal, superior temporal and cuneus) and bilateral putamen, hypothalamic, corpus-callosum, pontine-tegmentum and superior-colliculus objects. This is20/283 source meshes per file, without complete-brain, whole-lobe, cerebellum or complete-brainstem coverage.

These files derive from one Allen half-brain atlas mirrored and resized upstream for Visible Human body references. They are not independent male/female donor brains, sex-difference evidence or registered to the separate pituitary/eye models. Generic labels remain qualified as left/right atlas objects, not two whole organs. Switching uses concept plus source side; all40 counterpart checks pass.

All119164 selected Float32 positions/normals and238312 ordered triangles retain exact source payloads and frames. Runtime indices UInt32, teaching materials changed; no app repair/decimation/mirroring/rescaling/registration. Source-index boundaries0, nonmanifold60/reference, including18 per tiny67-vertex hypothalamic object. Zero degenerates/duplicates/exact selected PN triangle overlaps. These counts do not establish tissue volume, neural connectivity or functional completeness. All37 prior GLBs unchanged.

Current HRA v2.0 metadata identifies Brainv1.3 (15Dec2023), explicitly CC BY4.0. Canonical downloads are byte-identical to older v1.3-container Allen-named GLBs. Historical modelv1.2 metadata cites Allen terms; both metadata generations and actual byte-identity/Gitblob proof are retained. Eleven nonobsolete ontology terms match all40 selected source-label/concept pairs. Four pontine representation fields use equivalent compact IDs rather than full URLs; original values remain intact. Full originals are retained in docs/source-archive/hra-brain in the versioned project; pinned upstream downloads are linked in the app. Hierarchy, selected/complete catalogues, raw OLS replies, pins and portable audit remain in dist/sources/hra-brain. This keeps the deployed payload below the host’s256MiB expanded limit.

Twelve original concepts distinguish cortical/deep gray matter, white matter, neuron soma/dendrite/axon, glia, CNS oligodendrocyte/myelin, axonal electrical signals, chemical synapses, variable postsynaptic response and circuit relationships. The neuron icon is illustrative, not a traced cell. No fixed proportions, measured voltages/conduction, complete circuit, one-region-one-function mapping or clinical localisation.

Adds five guided steps and four questions. Totals:19 tours /94 steps /72 draft questions /1331 correction contexts in31 modules. G38/A36 open; all38 review gates open, reviewers null, acceptedPhases empty, medicalApproval false. Phase5 remains partial.

Source comparison and actual Three.js CPU checks pass:606 route cases,40 reference switches,160 mesh visibility,80 triangle-picking and56 frame cases. Supported Chrome verifies two same-side source switches, reveal/search/hide/restore, all12 SVG targets, keyboard, saved/reloaded state, clipboard canonical link, selected correction context and lesson entry. Upper/middle/lower SVG and six offline projections visually inspected. WebGL cannot initialize here; actual browser3D/device, accessibility, learner and independent neuroanatomy/histology/illustration acceptance remain open.

Next runnable milestone: bounded spinal-cord source audit, with actual reference coverage, segment/structure identities and source frames established before separate neural tissue/route concepts. No invented reflex completeness, registration or clinical localisation.


## Pituitary checkpoint · 0.27.0

One unique male BodyParts3D4.0 IS-A99 source gland: FJ1796/FMA13889/BP4630. Female geometry and separately identified anterior/posterior tissues, pars, stalk, portal vessels, hypothalamic connections and cells are unavailable. PART-OF BP6711 is another representation record for the same gland concept/element, not a second mesh.

All 609 positions and normals and 1164 ordered triangles retained through documented (x,z,-y)/1000 position and (nx,nz,-ny) normal conversion, then Float32. No recomputation, repair, decimation or registration. The source has 46 index boundary edges and zero nonmanifold, repeated-index, zero-area or duplicate-oriented-PN triangles. Open boundaries preclude any app claim of a functional closed gland or measured tissue volume. All 36 prior GLBs unchanged.

Pinned/current HRA tree has no pituitary/hypophysis path; four BP3D tables and all2234 IS-A99 OBJ headers audited. FMA13889 is a nonobsolete Pituitary gland term. Original OBJ, archive membership receipt, metadata, OLS response, portable audit, publisher pages and source pins are retained in dist/sources/bp3d-pituitary. Current publisher CC BY4.0 linked; historical OBJ licence wording remains unchanged.

Twelve original concepts distinguish anterior glandular cells, hypothalamic portal regulation, posterior axons/terminals, pituicytes and five selected anterior cell-output pairings. Hypothalamic synthesis of oxytocin/vasopressin differs from posterior storage/release. No fixed cell proportions, exclusive nucleus-to-hormone mapping, universal activating hormone, measured endocrine dynamics, clinical assessment or source-registered microscopic tissue.

Adds five guided steps and four questions. Totals: 18 tours / 89 steps / 68 draft questions / 1275 correction contexts in 30 modules. G37/A35 open; all37 review gates open, reviewers null, acceptedPhases empty and medicalApproval false. Also corrects two adrenal evidence links to retained audit/availability files.

Source payload and actual Three.js CPU checks pass: 53 route cases, 2 mesh visibility, 2 triangle-picking and 5 frame cases. Supported Chrome verifies source identity, search/hide/restore, disabled female source, all12 SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, copied canonical URL, selected correction context and lesson entry. Upper/lower diagram and offline projections visually inspected. WebGL cannot initialize; actual browser3D/device, accessibility, learner and independent neuroendocrine/histology/illustration acceptance remain open.

Next runnable milestone: bounded brain source audit, verifying actual male/female reference coverage, regional identities and missing structures before implementing separate neural teaching concepts. Phase5 remains partial.


## Adrenal checkpoint · 0.26.0

Two unique male BodyParts3D 4.0 IS-A99 gland surfaces: left FJ3129/FMA15630 and right FJ3130/FMA15629. Female geometry is unavailable; generic FMA9604 aggregates these same two objects and is not imported again. No source capsule, cortex, medulla, zones, vessels, nerves or cells are segmented.

All 3149 positions and normals and 6290 ordered triangles retained. Positions transform (x,z,-y)/1000 to metres; normals (nx,nz,-ny), then Float32. No recomputation, repair, decimation or registration. Both source-index boundary/nonmanifold counts are zero; this does not establish functional closure or tissue volumes. All 35 prior GLBs unchanged. Original OBJ headers retain legacy CC BY-SA2.1 Japan wording; current publisher CC BY4.0 linked. Audit, ontology replies, source pins, metadata and original OBJ files are retained in dist/sources/bp3d-adrenal.

Twelve original interactive concepts distinguish cortical output classes from chromaffin catecholamines and blood destinations. ACTH/glucocorticoids, angiotensin II/potassium/aldosterone and sympathetic medullary input remain distinct. No measured hormone dynamics, fixed cell arrangement, clinical assessment or microscopic registration.

Adds five guided steps and four questions. Totals: 17 tours / 84 steps / 64 draft questions / 1258 correction contexts in 29 modules. G36/A34 remain open; all 36 review gates open, reviewers null, acceptedPhases empty and medicalApproval false.

Source payload comparison and actual Three.js CPU checks pass: 55 route cases, 4 visibility, 4 triangle-picking and 6 frame cases. Supported Chrome verifies two source selections, search/hide/restore, all 12 SVG targets, list/SVG keyboard, explanation depth, saved/reloaded state, copied canonical link, selected correction context and lesson entry. Upper/lower diagram and offline projections inspected. WebGL cannot initialize in this browser; no actual 3D/device, accessibility, learner or independent scientific acceptance.

Next runnable milestone: bounded pituitary source audit, with actual reference coverage and source identities established before teaching implementation. Phase 5 remains partial.



Concept-only module: female/male gland geometry unavailable in the bounded checked datasets. No gland, lobe, isthmus, parathyroid or microscopic mesh invented. All 35 existing GLBs remain unchanged. The source-coverage stage and both disabled reference controls remain visible; there is no Three.js/WebGL runtime for this module.

Absence audit checks 2292 paths in pinned/current HRA ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412, four BodyParts3D4.0 metadata tables and all 2234 original IS-A99 OBJ headers. Original archive rescan passed with pinned SHA25640665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e. Ten thyroid-related source objects are muscles/cartilage/arteries/ligament, never substituted. FMA:9603 and UBERON:0002046 are nonobsolete gland terms absent in the tables. This is not a claim that no model exists elsewhere; exact metadata, header excerpts, pins, ontology responses and portable audit are retained.

The original 12-target illustration distinguishes follicle/lining/lumen/colloid, follicular apical/basal polarity, thyroglobulin storage and T3/T4 release to blood, qualitative TSH stimulus, C-cell calcitonin and separate parathyroid chief-cell PTH. The illustrative follicle cell count is not anatomical calibration; no fixed C-cell ring, measured hormones/rates, clinical assessment or endocrine simulation. Institutional sources linked with no external images/passages copied.

Adds five guided steps and four questions. Totals: 16 tours, 79 steps, 60 questions, 1240 correction contexts across 28 modules. G35/A33 open; all 35 review gates open, reviewers null, acceptedPhases empty, medicalApproval false. Scientific and device acceptance remain unfinished.

Retained source-gap integrity, prior-asset hashes, 52 canonical/invalid route cases and all 12 SVG target identities pass. Supported Chrome verifies coverage/concept navigation, disabled source controls, no 3D viewer, all 12 pointer targets, keyboard, saved/reloaded state and selected parathyroid correction context. Clipboard falls back gracefully. Upper/lower layout inspected. This does not establish accessibility, actual Mac/iPad, learner or independent endocrine/histology acceptance.

Next runnable audit: bounded adrenal sources and separate cortex/medulla/endocrine concepts. Thyroid geometry remains blocked pending new source evidence; avoid repeating the same searches.



Two HRA lobe surfaces per female/male reference, with all 3334 positions/normals and 6594 ordered triangles preserved. All 33 prior GLBs unchanged. Visible Human provenance is linked, without population/sex-difference or cross-organ registration claims. Male right lobe has 60 source-index boundary edges; others 0. No nonmanifold edges, degenerates, duplicates or exact oriented position/normal triangle overlaps. Boundary counts do not establish functional closure or tissue volumes.

Source age and degree of involution are unspecified. Original cortex, medulla, vessels, stroma, thymocytes and Hassall corpuscles are absent as segmented geometry. Metadata headings identify v1.2; male data-link/citation text says v1.1 while its download URL uses v1.2. Female internal anatomical_structure_of retains #VHFThymusV1.1, male #VHMThymus. All originals and raw fields retained. Left/right UBERON terms are exactlabel/URI matches and nonobsolete. Male COLOR_0/UV/material attributes remain in originals; runtime omits them for teaching materials. CC BY4.0, pinned ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412 v1.3 container.

The original 12-target map separates tissue regions, thymocyte/epithelial populations, positive/negative selection, Hassall corpuscles, involution and entry/exit concepts. No mandatory one-location selection itinerary, fixed cell count, source-age inference, measured affinity/output, immune simulation or microscopic registration. Negative selection includes medulla and cortex-base context. The linked adult histology example and any source-article mouse illustration are distinct from the 3D sources; no external image or passage copied.

Adds 5 guided steps and 4 questions. Totals: 15 tours, 74 steps, 56 questions, 1224 correction contexts across 27 modules. G34/A32 open; all 34 review gates open, reviewers null, acceptedPhases empty and medicalApproval false.

Independent source/runtime comparison passes. Actual Three.js CPU: 110 routes, 8 mesh-visibility cases, 8 triangle-picking cases, 12 frame cases. Four offline projections visually inspected. Supported Chrome verifies all 12 pointer targets, keyboard, right-lobe reference switching, source-age/version limits, hide/restore, search, saved/reloaded state, exact clipboard URL and correction context. Upper/lower diagram layout inspected. WebGL could not start; actual 3D, Mac/iPad, accessibility, learner and independent scientific acceptance remain open.

Next runnable audit: bounded thyroid source module with separate follicular/endocrine concepts. Immune-system and phase 5 acceptance remain unfinished.



Seven objects per HRA catalogue female/male file: afferent vessel, capsule, follicle aggregate, efferent vessel, medulla, T-cell domain/paracortex and unresolved vascular aggregate. All 252530 positions/normals and 509326 ordered triangles preserve exact source payloads; all 31 prior GLBs unchanged. Source frames remain separate, without registration or donor-sex comparison.

Metadata cites NIH Ce3D research with mouse/human caveats. The cited primary paper documents mouse research; exact GLB-to-specimen mapping, age and human donor identity remain unverified. File names and body-reference fields do not establish human specimen provenance. The source Yao_blood_vasculature name conflicts with Lymph vasculature label and UBERON:0004536 preferred lymph-vasculature term. All fields retained. The aggregate is qualified as unresolved, omitted from default overview/internal presets and never selected as a counterpart after file switching.

Female medulla has 118 source-index nonmanifold edges and vascular aggregate 636. Male corresponding counts are zero. Boundaries remain explicit; zero boundaries do not establish functional closure, patency or measured tissue volume. No repairs/welding/movement. Male COLOR_0 and original UV/material attributes remain in original GLBs; runtime omits them for teaching colours. Original hierarchy, metadata, 7 nonobsolete ontology terms and primary Ce3D provenance are retained. All source objects remain single selections; no follicle/cell counts inferred.

Three source presets, group hide/restore, qualified switching, source identity, focus/isolation/framing and canonical saved views. Original 12-target map distinguishes afferent/sinus/efferent lymph routes from HEV blood-cell entry; follicles, paracortex and medullary cords remain tissue rather than a serial pipe. No fixed proportions, cell tracking, source tissue registration, measured flow or immune simulation. Four university teaching sources linked; no copied media/passages. HRA metadata v1.2 in pinned v1.3 container b036a91aaf7234f462b1249d4a5f4fb0e982f412, CC BY4.0.

Adds five guided steps and four questions. Totals: 14 tours, 69 steps, 52 questions, 1204 correction contexts across 26 modules. G33/A31 open; all 33 review gates open, reviewers null, acceptedPhases empty, medicalApproval false.

Independent original/runtime comparisons pass. Actual Three.js CPU: 870 routes, 224 mesh-visibility cases, 28 triangle picks and 78 framing cases. Six offline source projections inspected. Supported Chrome: all 12 SVG targets, keyboard, identity/provenance, unmatched vascular selection, identified follicle switch, internal preset, hide/restore, saved/reloaded state and correction context pass. Clipboard gracefully falls back. Two missing route arrowheads corrected and final loaded SVG inspected. WebGL could not start; actual 3D/device/accessibility/learner/scientific acceptance remain open.

Next runnable milestone: bounded thymus source audit, including specimen/age provenance and separate T-cell development/tolerance concepts. This does not complete the lymphatic/immune system.



Five surface patches per female/male HRA reference: gastric, diaphragmatic, colic, hilum and renal. All 13579 positions/normals and 25416 ordered triangles retain exact source payloads. All 29 prior GLBs remain unchanged. These open patches are not measured volumes; the hilum patch is not a vascular lumen. Original GLBs, hierarchy and metadata remain downloadable.

Pinned HRA ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412; linked organ metadata v1.2, 6 May 2022, CC BY4.0. Female anatomical_structure_of retains #VHFSpleenV1.1, male #VHMSpleen. Gastric/colic/renal surface labels map to preferred FMA impression terms, displayed together without relabelling source geometry. No nonmanifold source-index edges or exact oriented position/normal triangle overlaps; every patch has boundary edges. No repairs, welding, source movement, donor comparison or cross-organ registration.

The original 12-target diagram groups support, red-pulp filtering and white-pulp immune concepts. It distinguishes blood surveillance from lymph-node filtering, cords from sinus blood spaces, T-cell-rich PALS from B-cell follicles, and lymphoid tissue from lymph vessels. No fixed cell layout, marginal-zone ring, mandatory open/closed circulation, immune simulation or microscopic registration. Four primary university sources linked; no external image or passage copied.

Adds five guided steps and four questions. Totals: 13 tours, 64 steps, 48 questions, 1174 correction contexts across 25 modules. G32/A30 remain open. All 32 review gates open, reviewers null, acceptedPhases empty, medicalApproval false.

Independent source/runtime decoding, actual Three.js CPU visibility/picking/framing, links and route checks pass. Four offline source projections visually inspected. Supported Chrome verifies 12 SVG pointer targets, keyboard, source-reference switching, source/FMA labels, hide/restore, synonym search, saved/reloaded view, canonical clipboard URL and correction context. WebGL could not initialize; no 3D/device/accessibility/learner/scientific acceptance. Full-page capture timed out; viewport screenshot and lower diagram inspection succeeded.

Next runnable audit: bounded lymph-node or thymus source coverage and separate immune-tissue concepts. Spleen coverage does not complete the lymphatic/immune system.



Five unique male BodyParts3D 4.0 source surfaces: gallbladder, cystic duct, common hepatic duct, right hepatic duct and left hepatic duct. Female geometry and a separately identified common bile duct are absent. Generic aggregate concepts are not duplicated.

All 2585 positions and source normals and 5112 ordered triangles match original pinned OBJ bytes after documented axis/unit conversion. All 28 earlier GLBs remain unchanged. Boundary edges do not establish functional lumens, closure or junctions. Current publisher CC BY4.0 and unchanged legacy OBJ licence headers are both recorded.

The separate original 12-target SVG distinguishes liver bile production, usual variable duct routes, different cystic storage/release states and lining/concentration concepts. No registered microscopic tissue, measured transport, motility or pancreatic junction is invented. The Penn State transport specimen is dog; no image is reused or represented as human tissue.

Adds a five-step lesson and four questions. Atlas totals: 12 tours, 59 steps, 44 questions and 1148 correction contexts across 24 modules. All content remains draft, G31/A29 open, no reviewers appointed or accepted phases.

Independent OBJ/GLB comparison and actual Three.js CPU visibility/picking/framing pass. Supported Chrome preview verifies 12 SVG targets, keyboard, saved/reloaded state, lesson and fallback. Clipboard fails gracefully. WebGL fails here; actual 3D, Mac/iPad, accessibility, learner and scientific acceptance remain open.

Next runnable audit: bounded spleen/lymphatic source coverage and separate lymphoid concepts.


The first implementation of the 20 October 2026 production roadmap. The user's goal is a university-quality visual atlas, from whole body to molecular structures. This version starts the source audit and engineering foundation. It is **not a medically approved atlas or a completed Phase 1**.

## Included

- Male BodyParts3D stomach/esophagus study with female geometry explicitly unavailable; two reduced source surfaces, twelve separate gastric concepts and five guided steps. See `docs/phase-5-stomach.md`.

- Separate custom HRA large-intestine references with ten retained surfaces each, guarded male flexure overlap and an original 12-target colon-lining concept map. Five guided steps link source provenance to crypt/cell/spaces and qualitative water handling. See `docs/phase-5-colon.md`.

- Separate small-intestine references with 9 female / 10 male preserved source surfaces, qualified superior-duodenum and papilla identities, an original 12-target mucosal concept map and five-step study. See `docs/phase-5-intestine.md`.

- Separate pancreas references with five preserved source regions each, plus an original 12-target exocrine/endocrine relationship map and five-step guided lesson. Open source patches and the male-head topology issue remain explicit. See `docs/phase-5-pancreas.md`.

- Separate HRA liver studies with 26 source surfaces per reference, explicit missing segment identities and an exact-overlap display guard. An original 13-target diagram separates blood, bile, hepatocytes, Disse and liver immune/support cells.

- Separate HRA female/male lung and airway studies with 63/65 retained source selections, five lobe scopes, reveal controls and explicit conflicting/missing source identities. An original 11-target alveolar interface distinguishes ventilation, diffusion and perfusion.

- A separate female/male HRA heart study with 14 source selections each, source-preserving reveal controls and a 14-target adult circulation concept map. Papillary muscle/head interpretations, two male URI-field mismatches and absent vessel/conduction/dynamic geometry remain explicit.

- A separate female/male urinary organ study with 87/79 source selections, kidney-layer/collecting views and full source extents. Bladder-label conflicts and papilla file-organisation differences remain explicit.
- A kidney → nephron → filtration-interface pathway with 16 selectable schematic targets and two unchanged original human microscopy figures. MCD/control specimens, staining, scale and representation changes remain explicit.
- Original human 20S proteasome (5LE5) and adenovirus D37 knob/glycan (3N0I) experiments, with 32 exact chain targets, source constructs, missing residues and assembly limits. The infection topic stays separate from healthy anatomy.
- Eleven guided study routes (54 steps), 40 source-linked draft self-checks and local progress. A review/correction page exports local, explicitly unsubmitted packets for 1127 known contexts; no ticket service or AI backend is invented.

- A shoulder/pectoral-girdle joint study with 25 source selections across glenohumeral, acromioclavicular and sternoclavicular joints. Compare cartilage, labrum, discs, continuous capsules and selected ligaments; reveal the socket or discs without moving anatomy. Nine named annotation overlays are withheld.

- A separate original-right upper-limb nerve explorer: 13 plexus objects and 18 nerve/root/branch/continuation objects, with 16 same-source context objects. Plexus visibility, five-major-nerve, full-extent and deep-arm views preserve source grouping and complete geometry.
- A right shoulder/upper-arm explorer with 16 muscle, part and head entries (11 named muscles), five same-source bones, 11 selected arteries and eight selected veins. Includes vessel/artery/vein, rotator-cuff and deep-arm views, sibling-part links, hide/reveal, focus/isolation, search, bookmarks and persistent visibility links.
- A bone → tissue → osteocyte learning path: three original schematics with 15 selectable, source-linked targets, two explanation levels, browser-local saved views and reversible links to six existing femur reference entries.
- Two unchanged human research figures: femoral cortical THG/SHG microscopy (Genthial et al., 2017) and segmented lacuno-canalicular X-ray nano-CT renderings (Yu et al., 2020). Specimen/preparation changes, source colour, scale-caption ambiguity and voxel-size limits are explicit.
- Separate male BodyParts3D and female HRA reference scenes, retaining their own coordinates.
- Skin and skeleton views; 50 candidate entries on the male reference, 11 on the female reference.
- Rotation, zoom, camera reset, mesh selection, focus/isolate, name/synonym search, grouped keyboard list, sources, browser-local bookmarks and stable view links.
- An isolated left-eye sample with 9 source components and an explicitly illustrative clipping control.
- A coverage register, versioned provenance, checksums, optimization record and open review gates.
- Searchable missing entries in each whole-body reference, explicit gap pages, a modelled-only filter and selected-name preservation when switching reference bodies. Missing geometry never selects a substitute mesh.
- A lazy-loaded individual male skeletal scene with 201 source entries: individual vertebrae, ribs, hand and foot bones, plus explicitly distinguished sternum parts; source/group links, bookmarks, search, focus and isolation.
- A separate partial female left-knee sample with four regional bone objects, femoral cartilage, grouped menisci and two explicitly labelled attachment patches; tissue visibility and missing ligament geometry remain explicit.
- A linked eye → retinal tissue → rod cell → rhodopsin research-complex pathway, including 10 selectable retinal layers and 7 rod compartments.
- Original human confocal and electron microscopy figures, with preserved scale bars, attribution, species and specimen context.
- A rod schematic incorporating the accessory inner segment described by Lewis et al. (2025); the proposed mechanical-support role is explicitly distinguished from observation.
- A lazy-loaded Mol* Viewer for original PDB 6CMO coordinates. The engineered, mixed-species construct, Gi versus transducin distinction, missing retinal ligand and unmodelled residues are stated.

## Architecture

`colon.html` loads a separate 0.51 MB female or 0.84 MB male custom SBU-derived reference. All 28,163 positions/normals and 54,599 triangles are retained, with 25 earlier GLBs unchanged. Four exact partial male overlap pairs are display alternatives; models are not independent donor segmentations or measured sex differences. Actual 3D/device/expert acceptance remains open.

`intestine.html` loads one separate 1.07 MB female or 0.82 MB male reference. All 39,223 positions/normals and 77,276 triangles are preserved, with 23 earlier GLBs unchanged. No supplied centerline/marker meshes, microscopic geometry or measured motility are claimed. Actual WebGL, devices and expert acceptance remain open.

`liver.html` loads a separate 2.30 MB female or 1.50 MB male source. All 79,380 positions/normals and 153,672 triangles are preserved, with 19 earlier GLBs unchanged. Sixteen segment identities stay qualified; no Couinaud numbers, closed volumes, ducts or vessel geometry are invented. See `docs/phase-5-liver.md`. Chrome DOM/SVG/fallback inspection is scoped; actual WebGL and device acceptance remain open.

`lungs.html` loads one 9.09 MB female or 7.04 MB male reference, retaining all 337,302 selected positions/normals and 659,443 triangles. Four whole hilar aggregates are withheld; all originals and 17 earlier GLBs are preserved. Cell-interface geometry is schematic and separate. Chrome text/SVG/fallback inspection is scoped; WebGL could not start in the cloud preview. See `docs/phase-5-respiratory.md`.

`heart.html` loads one separate 2.09 MB female or 3.95 MB male heart reference. All 125,626 source positions/normals and 250,033 triangles are unchanged; the earlier 15 GLBs are preserved. Leaving anatomy disposes the 3D view. Eight route targets per reference have actual source counterparts; six targets remain concept-only. See `docs/phase-5-heart.md`.

`urinary.html` lazy-loads one HRA reference at a time: 6.35 MB female or 5.82 MB male, with 253,121 total unchanged source positions/normals and 495,377 triangles. Leaving the organ step disposes its geometry/renderer. The microscopic maps and human images are separate representations, not a registered scan. See `docs/phase-5-urinary.md`.

`molecular.html` uses the existing pinned Mol* renderer only when the experimental 3D step opens. Original 5LE5 and 3N0I coordinate files total 10.76 MB. Exact chain commands are whitelisted per entry; the previous 6CMO viewer remains unchanged. See `docs/phase-6-7-molecular.md`.

`learn.html` and `review.html` add browser-local study marks/practice and correction exports. Data carry release versions; old-version progress is invalidated. Reports are never submitted by this static app. Manual release inventory and correction/withdrawal procedures are in `docs/learning-and-operations.md`.

The new `joints.html` uses the same pinned Open3DModel frame as the nerve study. Its 1.29 MB GLB preserves all 27,358 decoded positions/normals and 50,718 ordered triangles. Three bone payloads match exactly, enabling explicit same-source navigation. Joint/tissue controls, reveal views, full extents, source-role audit, bookmarks and canonical visibility links retain the reference identity. All 12 earlier 3D asset hashes remain unchanged. See `docs/phase-3-shoulder-joints.md`.

The new `upper.html` opens an explicitly separate Open3DModel upper-limb reference. Its 4.16 MB GLB preserves all 90,844 decoded positions/normals and 161,312 ordered triangles from 47 selected objects. It does not overlay nerves onto BodyParts3D. Exact source group/continuation identities, 58 usual-anatomy links, attribution and full extents remain explicit. All earlier 3D assets retain their byte hashes. See `docs/phase-4-upper-nerves.md`.

The separate `shoulder.html` regional page reuses the existing anatomy camera/loader through a small viewer subclass. Its 3.26 MB source-derived GLB preserves all 72,112 source vertices and 124,890 ordered triangles. The earlier 21 selections remain unchanged; five bone payloads match the existing skeleton exactly. Two original packets retain one posterior circumflex humeral artery identity. Full superficial-vein extents, source classes and route limits remain explicit. See `docs/phase-4-shoulder-vessels.md`.

The standalone `bone.html` pathway loads no 3D engine. Its two research figures (1.97 MB total) load only in the evidence step. Original SVG teaching maps are separate from source pixels and are not registered onto the existing femur meshes. See `docs/phase-3-bone-tissue.md` and `dist/data/bone-tissue-evidence.json`.

Buildless, modular JavaScript with vendored Three.js r180 and Mol* Viewer 5.7.0. No AI or external CDN is needed for the packaged views at runtime. A shared structure ID model drives the anatomy list, selection, bookmarks and links. The pathway uses independently validated stage/part/representation links and loads microscopy and molecular assets only when needed. Review metadata is separate from availability. Production educational publication requires a named expert, timestamp and approved state. This prototype is hosted privately for project inspection.

The current JSON records can move into the roadmap's relational content store without changing stable IDs. The pathway deliberately connects distinct representations and specimens. The editable SVG maps are teaching schematics, not measured cell reconstructions. No generated microscopy, filled-in molecular coordinates or virus scene is present.

## Reproduce

The `dist/data/provenance.json` file lists exact source URLs, hashes and the pinned HRA repository commit. Download those sources to a scratch directory using each URL's basename and extract the HRA female united GLB. In that directory, save the provenance `downloads` array as `downloads.json`, and save an object containing `sha` equal to `upstreamCommit` as `ccf-tree.json`. Retain the downloaded metadata markdown files alongside the assets. Then run:

```sh
python scripts/prepare-assets.py /absolute/source-directory
python scripts/render-references.py
node scripts/check.mjs
```

Asset preparation requires Python, numpy, trimesh and fast-simplification. Reference projections use matplotlib, Pillow and shapely. The generated site itself has no install or build step. Serve `dist/` through a static HTTP server or the supported Sites preview workflow.

The Phase 2 packet is already packaged in `dist/`. To reproduce it, see `docs/phase-2-pilot.md`; run `prepare-pathway.py` after `prepare-assets.py` so its source records are retained. Diagram audit renders use CairoSVG as development tooling; the website itself renders SVG natively.

## Scientific and operational status

See `dist/data/review-register.json`, `dist/data/provenance.json`, `dist/data/pathway-evidence.json`, `docs/phase-0.md` and `docs/phase-2-pilot.md`. No medical reviewer has been engaged or has approved these derivatives. The upstream review record must not be treated as approval of this application. Mac/iPad performance and browser interaction have not yet been tested. The supported browser QA capability was unavailable; checks were limited to source/data/coordinate integrity and static diagram inspection. Bookmarks are local and are not a backed-up progress database.

## Source acknowledgements

BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. Official licence: https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html (checked 20 October 2026). Original OBJ comments carry an older licence notice; both observations are retained in provenance.

HRA / HuBMAP CCF 3D Reference Object Library (2022), Kristen Browne, Heidi Schlehlein, Bruce W. Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner. CC BY 4.0. Female united source DOI: https://doi.org/10.48539/HBM245.CNSG.248. Source metadata is included in `dist/sources/`. Geometry selection, simplification, material and normal changes are recorded per asset.

Three.js r180 is MIT-licensed; see `dist/vendor/LICENSE`. Linked reference texts support factual checking; their illustrations and passages are not reproduced.

Cowan et al. (2020), *Cell Types of the Human Retina and Its Organoids at Single-Cell Resolution*, Cell, DOI https://doi.org/10.1016/j.cell.2020.08.013. Original Figure 1 is included, © The Authors, CC BY 4.0. The viewport frames the adult-retina portion of panel H while preserving the labels and 25 µm scale bar. The full figure is available from its caption; other panels primarily concern organoids.

Lewis et al. (2025), *Unique ultrastructural organization of human rod photoreceptors*, Communications Biology 8, 63, DOI https://doi.org/10.1038/s42003-025-07473-6. Figures 1 and 2 are included unchanged, © The Authors, CC BY 4.0. Viewport framing of the human panels is identified in the UI; mouse comparison panels are never described as human. The app's original schematic is a simplified interpretation requiring independent review.

PDB 6CMO coordinates: Kang et al. (2018), DOI https://doi.org/10.2210/pdb6CMO/pdb; primary study https://doi.org/10.1038/s41586-018-0215-y. Coordinate data are CC0 1.0. Mol* contributors, MIT, see `dist/vendor/molstar/LICENSE`. Figure licence: https://creativecommons.org/licenses/by/4.0/. Full checksums and transformations are in `dist/data/pathway-assets.json`.

## Detailed female lower-body reference (0.3)

The sidebar opens a separately identified BMFToolkit reference with 63 selectable
source meshes and 29 source-vertex landmarks. All 200,046 supplied triangles are
retained. The source is symmetrized from right-side female CT bones; it is not
registered onto HRA, and it does not resolve the complete female skeleton gap.
Twenty ambiguous or custom source points are withheld, including misleading
fibular medial-malleolus labels. Provenance and discrepancies are in
`dist/data/lower-body-evidence.json` and `docs/phase-3-bones.md`.

The importer is `scripts/prepare-lower-body.py`; run it after the base and pathway
importers so all manifests retain this module. The CPU projection script is
`scripts/render-lower-body.py`. This is asset inspection, not browser QA.

## Phase-by-phase continuation

See `docs/continuation.md` for the ordered runnable queue and
`dist/data/phase-status.json` for current phase status. No phase has passed final
medical acceptance. Private research publication is distinct from production
release. Future work preserves the private audience and records actual evidence.

## Phase 1 navigation milestone (0.3.1)

All 50 candidate entries can now be searched in either whole-body reference;
the female scene still maps only 11. Gap pages identify the missing geometry
and offer separately labelled source references, including direct same-side
BMFToolkit links for the six missing female long-bone entries. Body switching
preserves the selected name without implying a shared specimen or registration.
See `docs/phase-1-navigation.md` and `dist/data/coverage-evidence.json`.

Reproduce the coverage evidence after the other importers with
`node scripts/prepare-coverage-evidence.mjs`, then `node scripts/check.mjs`.
The checker exercises all 100 body/entry combinations against actual model
identifiers and preserves all earlier molecular, mesh and landmark checks.
Browser interactions and Mac/iPad acceptance remain unverified; no independent
medical approval or phase acceptance has been obtained. The individual male
inventory below is now implemented; this records the earlier navigation checkpoint.

## Individual male skeletal inventory (0.4.0)

Open **Male skeleton · bones & sternum parts** in the sidebar. The 201 source
entries include 24 vertebrae, 24 ribs, 27 bones per hand and 26 per foot. This
is not a claim to a complete 206-bone atlas: three parts of one sternum count
separately, four foot sesamoid catalogue meshes are absent, and coccyx/ear
ossicles have no separate entries in this packet. No fine landmark pins or
joint soft tissues are invented.

The detailed scene retains every original nonduplicate vertex and ordered
triangle from the upstream reduced source after the same unit/axis conversion
as the overview. The duplicate hyoid payload is represented once and explicitly
audited. The old grouped overview and all female/eye assets are unchanged.
See `docs/phase-3-male-inventory.md` for exact sources, two little-toe metadata
exceptions, licence notices, transformations and reproducibility.

The separate original-source checker compared 283,091 vertices and 511,968
triangles. The full atlas checker also validates every individual/scoped route,
actual source identity/geometry ownership and prior modules. CPU asset
projections were inspected; browser/Safari/iPad testing and independent anatomy
review remain open. No phase is accepted. The following partial joint milestone
does not close the full joint-tissue requirement.

## Partial female left-knee sample (0.4.1)

Open **Female left knee · tissues & gaps** in the sidebar. The lazy-loaded HRA
sample retains eight objects: four regional bone meshes, femoral cartilage,
one grouped meniscus object and two source-named cruciate enthesis patches.
These patches are **not ligament bodies**; their upstream ontology and label
fields are blank. Twelve other overlapping annotations are withheld. All 8,662
source positions/normals and 16,900 ordered triangles are retained. The final
GLB is 417,556 bytes. No tissue completion, motion or registration is added.

Visibility is part of the view URL. Hiding a selected group clears selection;
selecting a hidden entry reveals its group. Knee framing and fitting all source
geometry change only the camera. Regional femur/tibia/fibula selections do not
change whole-body coverage. Bookmarks remain browser-local.

Kristen Browne and Heidi Schlehlein (2022), *3D Reference Organ for Knee, Female,
Left v1.1*, HuBMAP / NLM Visible Human Female, CC BY 4.0, DOI
https://doi.org/10.48539/HBM445.ZKHR.632. Exact GLB/metadata/vocabulary snapshots
and version distinctions are retained. Anatomy text was checked against AAOS
OrthoInfo on 20 October 2026. See `docs/phase-3-knee.md` and
`dist/data/knee-evidence.json`.

```sh
python scripts/prepare-knee.py /absolute/checkout/dist/sources/hra-knee
node scripts/check-knee-source.mjs
node scripts/prepare-coverage-evidence.mjs
node scripts/check.mjs
python scripts/render-knee.py
```

Exact source comparison, 128 selection/subset routes, actual Three.js CPU
visibility/ray-picking tests and prior-module regressions pass. CPU projections
were inspected. These are not browser, WebGL, Safari or iPad tests. No phase is
accepted and no expert approval exists.

Next unfinished joint requirement: accessible licensed complete ligament
geometry. ACL/PCL/MCL/LCL, tibial/patellar cartilage and other joint tissues
are absent. Open Knee(s) is promising, but its standard download route requires
unavailable SimTK login; no restriction was bypassed. Independent Phase 4 draft
work may proceed only with that earlier blocker recorded, per continuation.

## Selected right-thigh muscles (0.5.0)

Open **Male right thigh · muscles & bones** in the sidebar. A separate regional
page provides 14 muscle/head selections and five same-reference bones, group
visibility, individual hiding, a deep-anterior preset, search, isolation, local
bookmarks and selection/visibility links. The biceps femoris heads remain parts
of one muscle. No fibre, tendon-boundary, attachment or motion model is added.

See `docs/phase-4-thigh.md`, `data/thigh-evidence.json` and the source/CPU checks.
Every source vertex and triangle is retained. All five bone payloads must match
the existing detailed skeleton. Expert and browser/device acceptance remain open.
The completed 0.4.1 partial-knee checkpoint is also retained. No phase is accepted.


## Selected right-thigh vessels (0.6.0)

Open **Male right thigh · muscles, vessels & bones**. The same regional scene
now contains 31 selections: the retained 14 muscle/head entries and five bones,
plus five artery objects and seven vein objects. Vessels, Arteries and Veins
presets hide muscles and retain bone context. Named route links connect selected
continuations, drainage routes and one source-defined branch. The vascular tree
is partial; full original objects extend beyond thigh framing where supplied.

See `docs/phase-4-vessels.md`. All 80,468 positions and 144,750 ordered triangles
match the pinned original archive. Prior 19 regional payloads and earlier scenes
are retained. CPU checks cover 2,048 canonical routes, 1,984 mesh visibility
cases, 62 actual triangle/hidden picking cases and separate regional/full
framing. These are not browser, WebGL, scientific or real-device acceptance.
The next runnable bounded module is source-identified right-thigh major nerves.


## Separate right-sided nerves and knee tissues (0.7.0)

Open **Nerves & knee tissues · Open3DModel**. This is a separate adult teaching
reference with 38 selections: 12 nerve/segment/branch entries, five bones,
eight muscle/head entries, four vessels and nine knee-tissue objects. It is
not registered onto BodyParts3D, HRA or BMFToolkit. No mirror is applied.

The selected knee contains ACL, PCL and fibular collateral ligament bodies,
three cartilage objects, a capsule and two main meniscal objects. MCL/capsular
and meniscal-horn overlays remain withheld. Reveal ligaments hides the femur
and patella. Source comparison covers all 112,130 positions/normals and 199,278
ordered triangles; CPU checks cover 9,984 routes, 9,728 mesh-visibility cases
and 76 actual triangle/hidden-picking cases. No browser or medical acceptance.

Model derivatives and the editable untextured subset are CC BY-SA 4.0;
see `docs/phase-4-limb.md` and `dist/sources/open3d-limb/CREDIT.md`. Source images
and the upstream GPL viewer are not redistributed. The source web model uses
Draco quantization; no additional simplification is applied. Offline source
reproduction uses DracoPy 2.2.0; browser exploration has no Draco dependency.
