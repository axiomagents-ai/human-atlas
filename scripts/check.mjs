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
import { normaliseBonesSelection, bonesForView, overviewForBone } from '../dist/male-bones.js';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
const readJSON=p=>JSON.parse(fs.readFileSync(path.join(dist,p),'utf8'));
const structures=readJSON('data/structures.json');
const eye=readJSON('data/eye.json');
const lower=readJSON('data/lower-body.json');
const lowerEvidence=readJSON('data/lower-body-evidence.json');
const bones=readJSON('data/male-bones.json');
const thigh=readJSON('data/thigh.json');
const limb=readJSON('data/limb.json');
const shoulder=readJSON('data/shoulder.json');
const upper=readJSON('data/upper.json');
const joints=readJSON('data/joints.json');
const urinary=readJSON('data/urinary.json');
const heart=readJSON('data/heart.json');
const lungs=readJSON('data/lungs.json');
const liver=readJSON('data/liver.json');
const pancreas=readJSON('data/pancreas.json');
const intestine=readJSON('data/intestine.json');
const colon=readJSON('data/colon.json');
const thymus=readJSON('data/thymus.json');
const lymph=readJSON('data/lymph.json');
const brain=readJSON('data/brain.json');
const spinal=readJSON('data/spinal.json');
const uterus=readJSON('data/uterus.json');
const ovary=readJSON('data/ovary.json');
const testis=readJSON('data/testis.json');
const epididymis=readJSON('data/epididymis.json');
const deferens=readJSON('data/deferens.json');
const seminal=readJSON('data/seminal.json');
const prostate=readJSON('data/prostate.json');
const urethra=readJSON('data/urethra.json');
const vagina=readJSON('data/vagina.json');
const sternum=readJSON('data/sternum.json');
const pituitary=readJSON('data/pituitary.json');
const adrenal=readJSON('data/adrenal.json');
const spleen=readJSON('data/spleen.json');
const biliary=readJSON('data/biliary.json');
const stomach=readJSON('data/stomach.json');
const bonesEvidence=readJSON('data/male-bones-evidence.json');
const bonesSourceCheck=readJSON('data/male-bones-source-check.json');
const knee=readJSON('data/knee.json');
const assets=readJSON('data/assets.json');
const provenance=readJSON('data/provenance.json');
const gates=readJSON('data/review-register.json');
const phaseStatus=readJSON('data/phase-status.json');
const release=JSON.parse(fs.readFileSync(path.join(root,'package.json'),'utf8')).version;
assert.equal(gates.release,release);assert.equal(phaseStatus.release,release);
assert.deepEqual(phaseStatus.acceptedPhases,[],'A private implementation milestone is not phase acceptance');
assert.equal(phaseStatus.medicalApproval,false);
assert.equal(gates.gates.find(g=>g.id==='G11').state,'open');
assert.equal(gates.gates.find(g=>g.id==='G12').state,'open');
const sources=readJSON('data/sources.json');
const ids=new Set([...structures,...eye,...lower,...bones,...knee,...thigh,...limb,...shoulder,...upper,...joints,...urinary,...heart,...lungs,...liver,...pancreas,...intestine,...colon,...stomach,...biliary,...spleen,...lymph,...thymus,...adrenal,...pituitary,...brain,...spinal,...uterus,...ovary,...testis,...epididymis,...deferens,...seminal,...prostate,...urethra,...vagina,...sternum].map(r=>r.id));
assert.equal(structures.length,50,'The initial candidate inventory is exactly 50 entries');
assert.equal(ids.size,structures.length+eye.length+lower.length+bones.length+knee.length+thigh.length+limb.length+shoulder.length+upper.length+joints.length+urinary.length+heart.length+lungs.length+liver.length+pancreas.length+intestine.length+colon.length+stomach.length+biliary.length+spleen.length+lymph.length+thymus.length+adrenal.length+pituitary.length+brain.length+spinal.length+uterus.length+ovary.length+testis.length+epididymis.length+deferens.length+seminal.length+prostate.length+urethra.length+vagina.length+sternum.length,'Stable IDs must be unique across scales');
assert.equal(structures.filter(r=>r.available.male).length,50);
assert.equal(structures.filter(r=>r.available.female).length,11);
assert.equal(eye.length,9);
assert.equal(gates.medical_approval,false);
assert.equal(gates.reviewer_appointments.length,0);
assert(structures.every(r=>!canPublish(r)),'No unreviewed educational packet can be published');
assert(structures.every(r=>r.expertReviewer===null&&r.expertReviewedAt===null));
assert(structures.every(r=>r.sourceConcept&&r.maleSourceMeshes?.length&&r.summary));
const sourceIds=new Set(sources.map(s=>s.id));
assert.equal(bones.length,201);
assert.equal(bonesEvidence.reviewStatus,'draft');
assert.equal(bonesEvidence.expertReviewer,null);
assert.equal(bonesSourceCheck.status,'passed');
assert.equal(bonesSourceCheck.assetSHA256,bonesEvidence.asset.sha256);
assert.equal(bonesSourceCheck.sourceArchiveSHA256,bonesEvidence.inputs.find(d=>d.file.endsWith('.zip')).sha256);
assert.equal(bonesSourceCheck.entries,bones.length);
assert.equal(bonesSourceCheck.trianglesCompared,bones.reduce((n,r)=>n+r.triangles,0));
assert.equal(bonesSourceCheck.verticesCompared,bones.reduce((n,r)=>n+r.vertices,0));
assert.equal(bonesSourceCheck.medicalApproval,false);assert.equal(bonesSourceCheck.browserTested,false);
assert.equal(bonesEvidence.counts.sternumPartEntries,3);
assert.equal(bonesEvidence.duplicateGeometry.length,1);
assert.equal(bonesEvidence.duplicateGeometry[0].excluded,'FJ3201');
assert.deepEqual(bonesEvidence.missingSourceMeshes.map(m=>m.fileId),['FJ3266','FJ3270','FJ3372','FJ3376']);
function sourceTable(name){
 const lines=fs.readFileSync(path.join(dist,'sources/bp3d-detail',name),'utf8').trim().split(/\r?\n/);
 const keys=lines.shift().split('\t');
 return lines.map(line=>Object.fromEntries(line.split('\t').map((value,i)=>[keys[i],value])));
}
const isaEntries=sourceTable('isa_element_parts.txt');
const partEntries=sourceTable('partof_element_parts.txt');
const boneClass=new Set(isaEntries.filter(r=>r['concept id']==='FMA5018').map(r=>r['element file id']));
const allCatalogue=new Set(),allRetained=new Set();
for(const record of bones){
 assert.equal(record.reviewStatus,'draft');assert.equal(record.expertReviewer,null);assert.equal(record.expertReviewedAt,null);assert(!canPublish(record));
 record.sources.forEach(id=>assert(sourceIds.has(id)));
 assert.equal(record.sourceMeshes.length,1);
 assert(record.positionSHA256.length===64&&record.indexSHA256.length===64);
 const identityRows=(bonesEvidence.identityExceptions.some(x=>x.concept===record.sourceConcept)?partEntries:isaEntries).filter(r=>r['concept id']===record.sourceConcept);
 assert(identityRows.length>0&&identityRows.every(r=>r.name===record.sourceName),'Exact primary identity and name resolve');
 assert.deepEqual(new Set(identityRows.map(r=>r['element file id'])),new Set(record.catalogueSourceMeshes),'Catalogue membership matches primary metadata');
 for(const fid of record.catalogueSourceMeshes){
  assert(!allCatalogue.has(fid),'One source payload owner, never a second group mesh');allCatalogue.add(fid);
  if(record.category==='Sternum part')assert(['FMA7486','FMA7487','FMA7488'].includes(record.sourceConcept));
  else assert(boneClass.has(fid),'Bone membership comes from IS-A, not PART-OF containment');
 }
 for(const fid of record.sourceMeshes){assert(!allRetained.has(fid));allRetained.add(fid);}
 if(record.overviewId){
  const parent=structures.find(r=>r.id===record.overviewId);assert(parent);
  assert(record.catalogueSourceMeshes.every(fid=>parent.maleSourceMeshes.includes(fid)),'Overview links reflect actual mesh ownership');
 }
 const view={body:'male',layer:'skeleton',scene:'bones',selected:record.id};
 assert.deepEqual(normaliseBonesSelection(parseView(encodeView(view),ids),bones),view,'Every individual bone retains its own URL');
 if(record.overviewId){
  const scoped={...view,group:record.overviewId};
  assert.deepEqual(normaliseBonesSelection(parseView(encodeView(scoped),ids),bones),scoped);
  assert(bonesForView(scoped,bones).some(r=>r.id===record.id));
 }
 const overview=overviewForBone(record);
 assert.deepEqual(normaliseBodyView(parseView(encodeView(overview),ids),structures),overview,'Detailed entry returns to stable overview ID');
}
assert.equal(allCatalogue.size,202);assert.equal(allRetained.size,201);
assert.equal(bones.filter(r=>r.category==='Vertebra').length,24);
assert.equal(bones.filter(r=>r.category==='Rib').length,24);
for(const side of ['left','right']){
 assert.equal(bones.filter(r=>r.overviewId===side+'-hand').length,27,'Eight carpals, five metacarpals and fourteen phalanges per hand');
 assert.equal(bones.filter(r=>r.overviewId===side+'-foot').length,26,'Seven tarsals, five metatarsals and fourteen phalanges per foot');
 assert.equal(bones.filter(r=>r.side===side&&r.category==='Rib').length,12);
}
assert(matchesQuery(bones.find(r=>r.sourceConcept==='FMA12525'),'C7'));
assert(matchesQuery(bones.find(r=>r.sourceConcept==='FMA24436'),'left scaphoid'));
assert(!matchesQuery(bones.find(r=>r.sourceConcept==='FMA24436'),'right scaphoid'));
assert.equal(normaliseBonesSelection(parseView('#scene=bones&body=female&layer=skin&structure=lower-femurr&group=not-a-group&landmark=RFmGT',ids),bones).selected,null);
const wrongScope=normaliseBonesSelection({body:'male',layer:'skeleton',scene:'bones',selected:'bone-fma24436',group:'right-foot'},bones);
assert(!wrongScope.group,'A mismatched scope cannot conceal the selected bone');
assert.equal(normaliseBodyView({body:'male',layer:'skeleton',scene:'body',selected:'bone-fma24436'},structures).selected,null,'Detailed IDs never become overview mesh IDs');
for(const input of bonesEvidence.inputs.filter(d=>d.file.endsWith('.txt'))){
 const bytes=fs.readFileSync(path.join(dist,'sources/bp3d-detail',input.file));
 assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'),input.sha256);
}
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
 if(asset.file==='assets/male-bones.glb'){
  assert.equal(modelIds.length,bones.length);
  for(const record of bones){
   const node=json.nodes.find(n=>n.name===record.id);
   assert(node&&!['translation','rotation','scale','matrix'].some(key=>key in node));
   assert.equal(node.extras.source_concept,record.sourceConcept);
   const p=json.meshes[node.mesh].primitives[0];
   const position=json.accessors[p.attributes.POSITION],normal=json.accessors[p.attributes.NORMAL],indices=json.accessors[p.indices];
   assert.equal(position.count,record.vertices);assert.equal(normal.count,record.vertices);assert.equal(indices.count,record.triangles*3);
   for(const [a,stride,expected] of [[position,12,record.positionSHA256],[indices,4,record.indexSHA256]]){
    const v=json.bufferViews[a.bufferView];assert(!v.byteStride);
    const start=binStart+(v.byteOffset||0)+(a.byteOffset||0);
    const payload=bytes.subarray(start,start+a.count*stride);
    assert.equal(crypto.createHash('sha256').update(payload).digest('hex'),expected,'Imported positions/topology retain their audited source payload');
   }
   const v=json.bufferViews[position.bufferView];const start=binStart+(v.byteOffset||0);
   const min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity];
   for(let i=0;i<position.count;i++)for(let axis=0;axis<3;axis++){
    const n=bytes.readFloatLE(start+i*12+axis*4);assert(Number.isFinite(n));min[axis]=Math.min(min[axis],n);max[axis]=Math.max(max[axis],n);
   }
   assert.deepEqual([min,max],record.bounds,'Declared bounds match every actual position');
  }
 }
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
execFileSync(process.execPath,[path.join(root,'scripts/check-knee-source.mjs')],{stdio:'inherit'});
execFileSync(process.execPath,[path.join(root,'scripts/check-knee.mjs')],{stdio:'inherit'});
execFileSync(process.execPath,[path.join(root,'scripts/check-knee-viewer.mjs')],{stdio:'inherit'});
for(const f of ['app.js','state.js','viewer.js','lower-body.js','coverage.js','male-bones.js','knee.js','pathway-data.js','pathway-visuals.js','pathway.js','molecule.js'])execFileSync(process.execPath,['--check',path.join(dist,f)]);
const html=fs.readFileSync(path.join(dist,'index.html'),'utf8');
const htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(new Set(htmlIds).size,htmlIds.length,'HTML IDs are unique');
const routes=new Set();
for(const file of ['index.html','app.js','lower-body.js','coverage.js','male-bones.js','knee.js','pathway.js','molecule.html']){
 const content=fs.readFileSync(path.join(dist,file),'utf8');
 for(const m of content.matchAll(/(?:src|href)="([^"$]+)"/g)){
  const p=m[1];if(!/^(https?:|#|data:)/.test(p))routes.add(p);
 }
}
for(const route of routes)assert(fs.existsSync(path.join(dist,route)),'Local route exists: '+route);
const report={status:'passed',checks:[`${ids.size} unique structure IDs across body, eye, lower-body, individual-bone, knee, thigh and separate Open3DModel references`,'50 male / 11 female entries','No unreviewed content passes release predicate','No female knee fragments mapped as complete long bones','Source and review references resolve','Search aliases and invalid/deep-link handling','GLB hashes, finite bounds and all triangle indices','One skeletal mesh per candidate selection','All local asset links and JavaScript syntax','17 sourced pathway records and matching SVG selection targets','Retinal layer order and pathway route validation','Unmodified microscopy and molecular asset checksums','6CMO atom count, finite coordinates, chain mapping, modelled residue count and absence of retinal','63 lower-body source meshes with all 200046 triangles retained','29 landmark pins match actual source vertices in the GLB','20 withheld source labels and rejection of cross-bone landmark links','100 whole-body entry/reference combinations preserve stable identity and canonical layer','Missing geometry yields no selected mesh; coverage matches actual GLB identifiers','Ten same-side separate-reference correspondences and coverage input hashes','201 source-identified individual entries: exact metadata, IS-A bone membership and explicit sternum-part exceptions','24 vertebrae, 24 ribs, 27 hand bones and 26 foot bones per side','Every individual-entry and scoped-group URL returns to its stable overview identifier','Actual GLB position/index payloads, source hashes and one-owner/no-duplicate invariants','Eight regional knee objects retain all 8662 source positions/normals and 16900 triangles; twelve annotations withheld','128 knee selection/tissue-subset URLs; hide/reveal, all-hidden state and cross-scene rejection','Actual Three.js CPU: 128 mesh visibility and 16 ray-picking cases; reset/isolation preserve hidden groups; not browser/WebGL testing'],objectCounts,anatomyBytes:assets.reduce((n,a)=>n+a.bytes,0),pathwayBytes:pathwayAssets.reduce((n,a)=>n+a.bytes,0),limitations:['Not a browser interaction test','Not a medical approval','Not a Mac/iPad performance benchmark']};
fs.mkdirSync(path.join(root,'tmp'),{recursive:true});fs.writeFileSync(path.join(root,'tmp/check-report.json'),JSON.stringify(report,null,2)+'\n');
console.log(JSON.stringify(report,null,2));

execFileSync(process.execPath,[path.join(root,'scripts/check-thigh.mjs')],{stdio:'inherit'});

execFileSync(process.execPath,[path.join(root,'scripts/check-limb.mjs')],{stdio:'inherit'});

execFileSync(process.execPath,[path.join(root,'scripts/check-bone-tissue.mjs')],{stdio:'inherit'});

execFileSync(process.execPath,[path.join(root,'scripts/check-shoulder.mjs')],{stdio:'inherit'});

execFileSync(process.execPath,[path.join(root,'scripts/check-upper.mjs')],{stdio:'inherit'});

execFileSync(process.execPath,[path.join(root,'scripts/check-joints.mjs')],{stdio:'inherit'});

execFileSync('python',[path.join(root,'scripts/check-urinary-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-urinary.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-research-molecules.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-molecular.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-heart-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-heart.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-lungs-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-lungs.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-liver-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-liver.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-pancreas-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-pancreas.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-intestine-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-intestine.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-colon-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-colon.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-thyroid-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-thyroid.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-thymus-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-thymus.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-lymph-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-lymph.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-spleen-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-spleen.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-biliary-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-biliary.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-stomach-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-stomach.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-learning-review.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-adrenal-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-adrenal.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-pituitary-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-pituitary.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-brain-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-brain.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-spinal-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-spinal.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-uterus-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-uterus.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-ovary-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-ovary.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-testis-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-testis.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-epididymis-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-epididymis.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-deferens-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-deferens.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-seminal-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-seminal.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-prostate-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-prostate.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-urethra-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-urethra.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-sternum-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-sternum.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-vagina-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-vagina.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-female-coverage-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-female-coverage.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-esophagus-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-esophagus.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-oral-source.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-oral.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-offline-server.py')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-offline-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-salivary.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-salivary-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-salivary-tissue.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-dental.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-dental-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-dental-tissue.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-palate.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-palate-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-backup.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-runtime-retention.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-larynx.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-larynx-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-larynx-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-palate-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-trachea.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-trachea-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-trachea-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-larynx-study.py')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-trachea-study.py')],{stdio:'inherit',cwd:root});

execFileSync(process.execPath,[path.join(root,'scripts/check-main-bronchi.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-main-bronchi-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-main-bronchi-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-main-bronchi-study.py')],{stdio:'inherit',cwd:root});

execFileSync(process.execPath,[path.join(root,'scripts/check-lobar-bronchi.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-lobar-bronchi-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-lobar-bronchi-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python',[path.join(root,'scripts/check-lobar-bronchi-study.py')],{stdio:'inherit',cwd:root});

execFileSync(process.execPath,[path.join(root,'scripts/check-segmental-bronchi.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-segmental-bronchi-viewer.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-segmental-bronchi-learning.mjs')],{stdio:'inherit',cwd:root});
execFileSync('python3',[path.join(root,'scripts/check-segmental-bronchi-study.py')],{stdio:'inherit',cwd:root});

execFileSync(process.execPath,[path.join(root,'scripts/prepare-release.mjs')],{stdio:'inherit',cwd:root});
execFileSync(process.execPath,[path.join(root,'scripts/check-release.mjs')],{stdio:'inherit',cwd:root});
