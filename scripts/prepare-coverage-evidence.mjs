// Reproduce the coverage packet from retained manifests; no geometry is changed.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { coverageCounts, regionalAlternative } from '../dist/coverage.js';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
const read=file=>JSON.parse(fs.readFileSync(path.join(dist,file),'utf8'));
const write=(file,value)=>fs.writeFileSync(path.join(dist,file),JSON.stringify(value,null,2)+'\n');
const structures=read('data/structures.json'),lower=read('data/lower-body.json');
const sources=read('data/sources.json');
const terminology={
  id:'terminology',title:'OpenStax · Anatomical terminology',
  url:'https://openstax.org/books/anatomy-and-physiology-2e/pages/1-6-anatomical-terminology',
  section:'Anatomy and Physiology 2e, 1.6 · Anatomical position and directional terms',
  use:'Factual cross-reference for body-relative left and right; no text or images reproduced',
  accessed:'2026-10-20'
};
const previous=sources.findIndex(s=>s.id==='terminology');
if(previous<0)sources.push(terminology);else sources[previous]=terminology;
write('data/sources.json',sources);
const snapshotFiles=['data/structures.json','data/lower-body.json','data/lower-body-evidence.json',
  'data/assets.json','data/provenance.json','sources/3d-vh-f-united.md','data/sources.json'];
const evidence={
  version:'0.3.1',accessed:'2026-10-20',reviewStatus:'draft',expertReviewer:null,expertReviewedAt:null,
  scope:'Phase 1 source-aware navigation. Coverage counts apply only to the 50-entry curriculum and pinned packaged references, not to all HRA releases or the number of human bones.',
  coverage:{male:coverageCounts(structures,'male'),female:coverageCounts(structures,'female')},
  missingFemaleIds:structures.filter(r=>!r.available.female).map(r=>r.id),
  regionalLinks:structures.flatMap(r=>{
    const target=regionalAlternative(r,lower);
    return target?[{entry:r.id,target:target.id,side:r.side}]:[];
  }),
  referenceLinkMeaning:'A matching named structure and side in a separately identified source. This is a semantic navigation link, not a spatial registration, a same-donor correspondence or geometrical interchangeability.',
  transformations:'No geometry, source coordinates, mesh labels, microscopy or molecular payloads changed. Search, missing-coverage pages, reference switching and links were added. Existing source transformations remain in their original evidence records.',
  claims:[
    {id:'COV01',claim:'The pinned female whole-body scene maps 11 of 50 candidate entries; 39 have no mapped geometry here.',
      evidence:['data/structures.json','data/assets.json','assets/female-skeleton.glb','assets/female-skin.glb'],
      verification:'Availability checked against actual GLB picking identifiers. This is an implementation coverage audit, not a medical claim that a bone is absent.'},
    {id:'COV02',claim:'Left and right are relative to the reference body, including when changing views.',sources:['terminology'],
      section:'1.6 · Anatomical position and directional terms; Figure 1.13 description',checked:'2026-10-20'},
    {id:'COV03',claim:'The regional links distinguish hip bone, femur, patella, tibia and fibula and preserve side.',sources:['pelvis','leg'],
      evidence:['data/structures.json','data/lower-body.json'],
      section:'OpenStax 2e 8.3 · Hip bone; 8.4 · Femur, Patella, Tibia, Fibula',checked:'2026-10-20',
      limitation:'Matching metadata and terminology do not independently approve the final geometry or laterality.'},
    {id:'COV04',claim:'BMFToolkit is a separate symmetrized female lower-body reconstruction, not a replacement registered onto HRA.',sources:['bmf2018','bmftoolkit','hra'],
      evidence:['data/lower-body-evidence.json','sources/BMFToolkit-README.txt','sources/3d-vh-f-united.md'],
      verification:'Existing pinned source packet retained. Author transformations and limitations remain unchanged; no independent expert approval.'}
  ],
  freshAuthorityChecks:[
    {url:terminology.url,accessed:'2026-10-20',result:'Retrieved authoritative text; reference-body directional terminology verified.'},
    {url:'https://openstax.org/books/anatomy-and-physiology-2e/pages/8-3-the-pelvic-girdle-and-pelvis',accessed:'2026-10-20',result:'Retrieved authoritative hip-bone reference.'},
    {url:'https://openstax.org/books/anatomy-and-physiology-2e/pages/8-4-bones-of-the-lower-limb',accessed:'2026-10-20',result:'Retrieved authoritative distinctions between femur, patella, tibia and fibula.'},
    {url:'https://humanatlas.io/3d-reference-library',accessed:'2026-10-20',result:'Primary provider identifies separately versioned reference objects. The current portal release is not imported or equated with the pinned v1.3 scene.'}
  ],
  inputSnapshotRelease:JSON.parse(fs.readFileSync(path.join(root,'package.json'),'utf8')).version,
  inputSnapshotsAsOf:read('data/phase-status.json').asOf,
  inputSnapshots:snapshotFiles.map(file=>({file,sha256:crypto.createHash('sha256').update(fs.readFileSync(path.join(dist,file))).digest('hex')})),
  limitations:[
    'No additional anatomy is supplied by this milestone; the female whole-body coverage gap remains open.',
    'Independent scientific review, HRA lumbar numbering review, browser interaction and Mac/iPad acceptance remain open.',
    'Same-named references are not aligned, rescaled or presented as a single person.',
    'Source availability is separate from medical approval. All entries and links remain research drafts.'
  ]
};
write('data/coverage-evidence.json',evidence);
console.log(JSON.stringify({coverage:evidence.coverage,regionalLinks:evidence.regionalLinks.length}));
