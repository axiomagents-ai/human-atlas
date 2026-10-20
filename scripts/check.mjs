import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { execFileSync } from 'node:child_process';
import { parseView, encodeView, matchesQuery, canPublish } from '../dist/state.js';
import { layers, rodParts, stages, parsePath, encodePath, normalisePath } from '../dist/pathway-data.js';
import { retinaSVG, rodSVG } from '../dist/pathway-visuals.js';
import { normaliseLowerSelection, selectedLandmark } from '../dist/lower-body.js';
import { coverageCounts, isModelled, modelSelectionId, normaliseBodyView, switchReference, regionalAlternative } from '../dist/coverage.js';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
const readJSON=p=>JSON.parse(fs.readFileSync(path.join(dist,p),'utf8'));
const structures=readJSON('data/structures.json');
const eye=readJSON('data/eye.json');
const lower=readJSON('data/lower-body.json');
const lowerEvidence=readJSON('data/lower-body-evidence.json');
const assets=readJSON('data/assets.json');
const provenance=readJSON('data/provenance.json');
const gates=readJSON('data/review-register.json');
const sources=readJSON('data/sources.json');
const ids=new Set([...structures,...eye,...lower].map(r=>r.id));
assert.equal(structures.length,50,'The initial candidate inventory is exactly 50 entries');
assert.equal(ids.size,structures.length+eye.length+lower.length,'Stable IDs must be unique across scales');
assert.equal(structures.filter(r=>r.available.male).length,50);
assert.equal(structures.filter(r=>r.available.female).length,11);
assert.equal(eye.length,9);
assert.equal(gates.medical_approval,false);
assert.equal(gates.reviewer_appointments.length,0);
assert(structures.every(r=>!canPublish(r)),'No unreviewed educational packet can be published');
assert(structures.every(r=>r.expertReviewer===null&&r.expertReviewedAt===null));
assert(structures.every(r=>r.sourceConcept&&r.maleSourceMeshes?.length&&r.summary));
const sourceIds=new Set(sources.map(s=>s.id));
structures.forEach(r=>assert(sourceIds.has(r.reference),'Every content reference resolves: '+r.id));
assert(structures.find(r=>r.id==='lumbar').femaleNote.includes('six'));
['left-femur','right-femur','left-tibia','right-tibia','left-fibula','right-fibula'].forEach(id=>assert.equal(structures.find(r=>r.id===id).available.female,false,'Partial knee meshes must not masquerade as whole long bones'));
assert(matchesQuery(structures.find(r=>r.id==='left-clavicle'),'collarbone'));
assert(matchesQuery(structures.find(r=>r.id==='atlas'),'C1'));
assert(!matchesQuery(structures.find(r=>r.id==='left-clavicle'),'right collarbone'));
for(const body of ['male','female'])for(const layer of ['skin','skeleton']){
 const state={body,layer,scene:'body',selected:'atlas'};
 assert.deepEqual(parseView(encodeView(state),ids),state);
}
assert.deepEqual(parseView('#body=invalid&layer=nonsense&structure=not-a-structure',ids),{body:'male',layer:'skeleton',scene:'body',selected:null});
assert.equal(parseView('#scene=eye&structure=eye-retina',ids).selected,'eye-retina');

// A missing source mesh must remain findable without becoming a selected mesh.
assert.deepEqual(coverageCounts(structures,'female'),{modelled:11,missing:39,total:50});
assert.deepEqual(coverageCounts(structures,'male'),{modelled:50,missing:0,total:50});
const coverageEvidence=readJSON('data/coverage-evidence.json');
assert.equal(coverageEvidence.reviewStatus,'draft');
assert.equal(coverageEvidence.expertReviewer,null);
assert.equal(coverageEvidence.expertReviewedAt,null);
assert.deepEqual(coverageEvidence.coverage.female,coverageCounts(structures,'female'));
assert.deepEqual(coverageEvidence.coverage.male,coverageCounts(structures,'male'));
assert.deepEqual(coverageEvidence.missingFemaleIds,structures.filter(r=>!r.available.female).map(r=>r.id));
for(const input of coverageEvidence.inputSnapshots){
 const bytes=fs.readFileSync(path.join(dist,input.file));
 assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),input.sha256,'Coverage evidence matches the actual pinned input');
}
for(const record of structures)for(const body of ['male','female']){
 const view=normaliseBodyView(parseView(encodeView({body,scene:'body',layer:'skin',selected:record.id}),ids),structures);
 assert.equal(view.selected,record.id,'Missing entries retain their stable deep-link identity');
 assert.equal(view.layer,record.layer);
 assert.equal(modelSelectionId(view,structures),record.available[body]?record.id:null,'Missing coverage never selects substitute geometry');
 const other=switchReference(view,body==='male'?'female':'male',structures);
 const returned=switchReference(other,body,structures);
 assert.deepEqual(returned,view,'Switching reference preserves same named whole-body entry and layer');
 assert(isModelled(view,record)===record.available[body]);
}
assert.equal(normaliseBodyView({body:'female',layer:'skin',scene:'body',selected:'lower-femurr',landmark:'RFmGT'},structures).selected,null);
assert.equal(switchReference({body:'female',layer:'skeleton',scene:'eye',selected:'eye-retina'},'male',structures).selected,null,'Regional IDs cannot leak into a whole-body reference');
assert.equal(switchReference({body:'female',layer:'skeleton',scene:'lower-body',selected:'lower-femurr'},'male',structures).selected,null);
assert.equal(regionalAlternative(structures.find(r=>r.id==='sacrum'),lower),null,'A source group is not automatically equated with an individual bone');
const referenceLinks=structures.flatMap(r=>{
 const target=regionalAlternative(r,lower);
 return target?[{entry:r.id,target:target.id,side:r.side}]:[];
});
assert.deepEqual(coverageEvidence.regionalLinks,referenceLinks);
assert.equal(referenceLinks.length,10);
assert.equal(regionalAlternative(structures.find(r=>r.id==='left-femur'),lower).id,'lower-femurl');
assert.equal(regionalAlternative(structures.find(r=>r.id==='right-femur'),lower.filter(r=>r.id!=='lower-femurr')),null);

assert.equal(lower.length,63);
assert.equal(lower.flatMap(r=>r.landmarks).length,29);
assert.equal(lowerEvidence.landmarkAudit.filter(p=>!p.published).length,20);
assert.equal(lower.reduce((n,r)=>n+r.triangles,0),lowerEvidence.sourceTriangles);
assert.equal(lowerEvidence.sourceTriangles,200046,'No source triangles are removed in this reference');
assert.equal(lowerEvidence.expertReviewer,null);
for(const record of lower){
 assert(!canPublish(record));assert.equal(record.expertReviewer,null);
 record.sources.forEach(id=>assert(sourceIds.has(id)));
 assert(record.vertices>0&&record.triangles>0);
 if(record.side==='left')assert.equal(record.sourceSide,'mirrored from right');
 for(const p of record.landmarks){
  assert(p.position.length===3&&p.position.every(Number.isFinite));
  assert(p.sourceVertexIndex1Based>0&&p.sourceVertexIndex1Based<=record.vertices);
  assert(p.published&&!canPublish(p));
  assert(p.evidence&&p.label);
  const value={body:'female',layer:'skeleton',scene:'lower-body',selected:record.id,landmark:p.id};
  assert.deepEqual(normaliseLowerSelection(parseView(encodeView(value),ids),lower),value);
  assert.equal(selectedLandmark(value,lower).id,p.id);
 }
}
const invalidLower=normaliseLowerSelection(parseView('#body=male&layer=skin&scene=lower-body&structure=lower-femurr&landmark=LFmGT',ids),lower);
assert.deepEqual(invalidLower,{body:'female',layer:'skeleton',scene:'lower-body',selected:'lower-femurr'});
assert.equal(normaliseLowerSelection(parseView('#scene=lower-body&structure=atlas',ids),lower).selected,null);
for(const code of ['RFbMM','LFbMM']){
 const point=lowerEvidence.landmarkAudit.find(p=>p.id===code);
 assert(!point.published&&point.withheldReason.includes('Misleading'));
 assert(!lower.flatMap(r=>r.landmarks).some(p=>p.id===code));
}

function glb(file){
 const bytes=fs.readFileSync(path.join(dist,file));
 assert.equal(bytes.toString('utf8',0,4),'glTF');assert.equal(bytes.readUInt32LE(4),2);assert.equal(bytes.readUInt32LE(8),bytes.length);
 const jsonSize=bytes.readUInt32LE(12);
 return {json:JSON.parse(bytes.toString('utf8',20,20+jsonSize)),bytes,binStart:28+jsonSize};
}
const objectCounts={},modelIdsByFile={};
for(const asset of assets){
 const {json,bytes,binStart}=glb(asset.file);
 assert.equal(bytes.length,asset.bytes);assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),asset.sha256);
 assert(bytes.length<25*1024*1024,'Static asset must remain below hosting object limit');
 const modelIds=json.nodes.filter(n=>n.mesh!==undefined).map(n=>n.name);
 modelIdsByFile[asset.file]=new Set(modelIds);
 assert.equal(new Set(modelIds).size,modelIds.length,'No duplicate picking identifiers');
 assert(modelIds.every(id=>ids.has(id)||id==='context-skeleton'),'All mesh IDs must resolve');
 objectCounts[asset.file]=modelIds.length;
 for(const m of json.meshes){for(const p of m.primitives){
  const a=json.accessors[p.attributes.POSITION];
  assert(a.count>0&&a.min.every(Number.isFinite)&&a.max.every(Number.isFinite));
  assert(a.max.every((n,i)=>n>=a.min[i]));
  const index=json.accessors[p.indices];
  assert.equal(index.count%3,0);
  const v=json.bufferViews[index.bufferView];const start=binStart+(v.byteOffset||0)+(index.byteOffset||0);
  const stride=index.componentType===5125?4:2;
  assert(start+index.count*stride<=bytes.length);
  for(let i=0;i<index.count;i++){
   const n=stride===4?bytes.readUInt32LE(start+i*stride):bytes.readUInt16LE(start+i*stride);
   assert(n<a.count,'All triangle indices are valid');
  }
 }}
 if(asset.file==='assets/male-skeleton.glb'){
  assert.equal(modelIds.filter(id=>id!=='context-skeleton').length,49);
  const used=new Set();structures.filter(r=>r.layer==='skeleton').forEach(r=>r.maleSourceMeshes.forEach(id=>{assert(!used.has(id),'Each skeletal source mesh belongs to only one candidate selection');used.add(id);}));
 }
 if(asset.file==='assets/female-skeleton.glb')assert.equal(modelIds.length,10);
 if(asset.file==='assets/female-lower-body.glb'){
  assert.equal(modelIds.length,63);
  for(const record of lower){
   const node=json.nodes.find(n=>n.name===record.id);
   const primitive=json.meshes[node.mesh].primitives[0];
   const a=json.accessors[primitive.attributes.POSITION];
   assert.equal(a.count,record.vertices);
   assert.equal(json.accessors[primitive.indices].count,record.triangles*3);
   const view=json.bufferViews[a.bufferView];
   const start=binStart+(view.byteOffset||0)+(a.byteOffset||0);
   const stride=view.byteStride||12;
   for(const pin of record.landmarks){
    for(let axis=0;axis<3;axis++){
     const n=bytes.readFloatLE(start+(pin.sourceVertexIndex1Based-1)*stride+axis*4);
     assert(Math.abs(n-pin.position[axis])<1e-7,'A landmark pin is the actual imported source vertex');
    }
   }
  }
 }
}
for(const body of ['male','female'])for(const record of structures){
 const view={body,scene:'body',layer:record.layer,selected:record.id};
 const selected=modelSelectionId(view,structures);
 const meshIds=modelIdsByFile[`assets/${body}-${record.layer}.glb`];
 assert.equal(meshIds.has(record.id),record.available[body],'Coverage flag matches actual selectable geometry');
 assert(selected===null||meshIds.has(selected),'Every selected model identifier exists in the active asset');
}
assert(provenance.downloads.every(d=>d.sha256?.length===64&&d.bytes>0&&d.url.startsWith('https://')));
assert(provenance.upstreamCommit.length===40);

// The new pathway uses separate source records and must not silently inherit approval.
const pathwayAssets=readJSON('data/pathway-assets.json');
const evidence=readJSON('data/pathway-evidence.json');
for(const record of [...layers,...rodParts]){
 assert.equal(record.reviewStatus,'draft');assert.equal(record.expertReviewer,null);assert(!canPublish(record));
 record.sources.forEach(id=>assert(sourceIds.has(id),'Claim reference resolves: '+id));
 if(record.next)assert(stages.some(s=>s.id===record.next));
}
assert.deepEqual(layers.map(l=>l.id),['rpe','segments','elm','onl','opl','inl','ipl','gcl','nfl','ilm'],'The teaching map runs from the RPE side toward vitreous');
for(let i=1;i<layers.length;i++)assert.equal(layers[i].y,layers[i-1].y+layers[i-1].h,'Layer bands are contiguous and ordered');
for(const stage of stages)for(const mode of ['map','microscopy','study','model']){
 const value=normalisePath({stage:stage.id,mode,part:stage.id==='rod'?'mitochondria':'onl'});
 assert.deepEqual(parsePath(encodePath(value)),value,'Deep links preserve valid selections and representations');
}
assert.deepEqual(parsePath('#path=vision&stage=unknown&mode=bad&part=%3Cscript%3E'),{stage:'retina',part:'segments',mode:'map'});
assert.equal(parsePath('#path=vision&stage=rod&part=onl').part,'outer-segment','A tissue label cannot become a cell compartment by accident');
for(const [records,svg] of [[layers,retinaSVG()],[rodParts,rodSVG()]]){
 const targets=[...svg.matchAll(/data-part="([^"]+)"/g)].map(m=>m[1]);
 assert.deepEqual(new Set(targets),new Set(records.map(r=>r.id)),'Every clickable drawing part has one content record');
 assert.equal(targets.length,new Set(targets).size);
}
for(const asset of pathwayAssets){
 const bytes=fs.readFileSync(path.join(dist,asset.file));
 assert.equal(bytes.length,asset.bytes);assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),asset.sha256);
 assert(asset.bytes<25*1024*1024);assert(asset.license&&asset.credit&&asset.originalUnchanged);
 assert(sourceIds.has(asset.source));
}
// Validate the actual scientific payload, including author/label chain correspondence.
const cif=fs.readFileSync(path.join(dist,'assets/pathway/6cmo.cif'),'utf8');
const atomFields=[...cif.matchAll(/^_atom_site\.(\S+)\s*$/gm)].map(m=>m[1]);
const atoms=cif.split('\n').filter(l=>/^(ATOM|HETATM)\s/.test(l)).map(l=>l.trim().split(/\s+/));
const col=name=>atomFields.indexOf(name);
assert(atomFields.length>15);assert.equal(atoms.length,evidence.molecule.modelledAtoms);
atoms.forEach(row=>{
 assert.equal(row.length,atomFields.length);
 for(const field of ['Cartn_x','Cartn_y','Cartn_z'])assert(Number.isFinite(Number(row[col(field)])));
});
const residues=new Set(atoms.filter(a=>a[col('group_PDB')]==='ATOM').map(a=>a[col('label_asym_id')]+':'+a[col('label_seq_id')]));
assert.equal(residues.size,evidence.molecule.modelledPolymerResidues);
for(const c of evidence.molecule.chains){
 const rows=atoms.filter(a=>a[col('label_asym_id')]===c.label);
 assert(rows.length>0);assert(rows.every(a=>a[col('auth_asym_id')]===c.author));
}
assert(!atoms.some(a=>['RET','RAL'].includes(a[col('label_comp_id')])),'Never imply this entry contains modelled retinal');
assert.equal(evidence.expertReviewer,null);assert.equal(evidence.reviewStatus,'draft');
assert.equal(evidence.molecule.depositedPolymerResidues-evidence.molecule.modelledPolymerResidues,evidence.molecule.missingPolymerResidues);
for(const f of ['app.js','state.js','viewer.js','lower-body.js','coverage.js','pathway-data.js','pathway-visuals.js','pathway.js','molecule.js'])execFileSync(process.execPath,['--check',path.join(dist,f)]);
const html=fs.readFileSync(path.join(dist,'index.html'),'utf8');
const htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(new Set(htmlIds).size,htmlIds.length,'HTML IDs are unique');
const routes=new Set();
for(const file of ['index.html','app.js','lower-body.js','coverage.js','pathway.js','molecule.html']){
 const content=fs.readFileSync(path.join(dist,file),'utf8');
 for(const m of content.matchAll(/(?:src|href)="([^"$]+)"/g)){
  const p=m[1];if(!/^(https?:|#|data:)/.test(p))routes.add(p);
 }
}
for(const route of routes)assert(fs.existsSync(path.join(dist,route)),'Local route exists: '+route);
const report={status:'passed',checks:['122 unique structure IDs across body, eye and lower-body references','50 male / 11 female entries','No unreviewed content passes release predicate','No female knee fragments mapped as complete long bones','Source and review references resolve','Search aliases and invalid/deep-link handling','GLB hashes, finite bounds and all triangle indices','One skeletal mesh per candidate selection','All local asset links and JavaScript syntax','17 sourced pathway records and matching SVG selection targets','Retinal layer order and pathway route validation','Unmodified microscopy and molecular asset checksums','6CMO atom count, finite coordinates, chain mapping, modelled residue count and absence of retinal','63 lower-body source meshes with all 200046 triangles retained','29 landmark pins match actual source vertices in the GLB','20 withheld source labels and rejection of cross-bone landmark links','100 whole-body entry/reference combinations preserve stable identity and canonical layer','Missing geometry yields no selected mesh; coverage matches actual GLB identifiers','Ten same-side separate-reference correspondences and coverage input hashes'],objectCounts,anatomyBytes:assets.reduce((n,a)=>n+a.bytes,0),pathwayBytes:pathwayAssets.reduce((n,a)=>n+a.bytes,0),limitations:['Not a browser interaction test','Not a medical approval','Not a Mac/iPad performance benchmark']};
fs.mkdirSync(path.join(root,'tmp'),{recursive:true});fs.writeFileSync(path.join(root,'tmp/check-report.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));
