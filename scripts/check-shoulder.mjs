// Actual Three.js CPU geometry/state checks. No DOM, browser or WebGL.
import {registerHooks} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';
import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
import {GROUPS,MUSCLE_GROUPS,OVERVIEW_GROUPS,VIEWS,CUFF_IDS,normaliseShoulder,parseShoulder,encodeShoulder,recordVisible,setGroup,hideRecord,preset} from '../dist/shoulder-state.js';
import {canPublish,matchesQuery,parseView} from '../dist/state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist');
const read=p=>JSON.parse(fs.readFileSync(path.join(dist,'data',p+'.json'),'utf8')),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=read('shoulder'),evidence=read('shoulder-evidence'),report=read('shoulder-source-check'),sources=read('shoulder-sources'),bones=read('male-bones');
const other=['structures','eye','lower-body','male-bones','knee','thigh','limb'].flatMap(f=>read(f));
const ids=new Set([...other,...records].map(r=>r.id));assert.equal(ids.size,other.length+records.length);
assert.equal(records.length,40);assert.equal(new Set(records.flatMap(r=>r.sourceMeshes)).size,41);assert.equal(new Set(records.map(r=>r.positionSHA256+':'+r.indexSHA256)).size,40);
assert.deepEqual(Object.fromEntries(GROUPS.map(g=>[g,records.filter(r=>r.group===g).length])),{deltoid:3,cuff:4,anterior:4,posterior:4,other:1,bone:5,artery:11,vein:8});
assert.deepEqual(Object.fromEntries(['muscle','muscle part','muscle head','bone','artery','vein'].map(k=>[k,records.filter(r=>r.kind===k).length])),{muscle:8,'muscle part':3,'muscle head':5,bone:5,artery:11,vein:8});
assert.equal(new Set(records.filter(r=>r.parentMuscle).map(r=>r.parentMuscle)).size,11);
assert.deepEqual(new Set(records.filter(r=>r.group==='cuff').map(r=>r.id)),new Set(CUFF_IDS));
assert.equal(evidence.medicalApproval,false);assert.equal(evidence.browserTested,false);assert.equal(evidence.expertReviewer,null);assert.equal(report.status,'passed');assert.equal(report.assetSHA256,evidence.asset.sha256);assert.equal(report.sourceArchiveSHA256,evidence.inputs[0].sha256);
assert.equal(report.sourcePacketsCompared,41);assert.equal(report.priorPayloadsPreserved,21);
const baselineBytes=fs.readFileSync(path.join(dist,evidence.preservation.baseline));assert.equal(hash(baselineBytes),evidence.preservation.sha256);const baseline=JSON.parse(baselineBytes);assert.equal(baseline.entries.length,21);
for(const prior of baseline.entries){const current=records.find(r=>r.id===prior.id);for(const [key,value]of Object.entries(prior))assert.deepEqual(current[key],value,'Published 0.9 payload preserved: '+prior.id+'/'+key);}
const rows=fs.readFileSync(path.join(dist,'sources/bp3d-detail/isa_element_parts.txt'),'utf8').trim().split(/\r?\n/).map(l=>l.split('\t'));const keys=rows.shift();const table=rows.map(r=>Object.fromEntries(keys.map((k,i)=>[k,r[i]])));
let boneMatches=0;
for(const r of records){
 assert(!canPublish(r));assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);assert.equal(r.side,'right');assert(r.sources.every(id=>sources.some(s=>s.id===id)));
 const original=table.filter(t=>t['concept id']===r.sourceConcept);assert.equal(original.length,r.sourceConcept==='FMA22685'?2:1);assert(original.every(t=>t.name===r.sourceName));assert.deepEqual(original.map(t=>t['element file id']).sort(),r.sourceMeshes);
 const cls=r.kind==='bone'?'FMA5018':r.kind==='muscle part'?'FMA10474':r.kind==='muscle head'?'FMA85453':r.kind==='vein'?'FMA50723':r.kind==='artery'?(['FMA22655','FMA22691'].includes(r.sourceConcept)?'FMA3711':r.sourceConcept==='FMA66563'?'FMA30313':'FMA50720'):'FMA5022';assert.equal(r.sourceClass,cls);
 assert.deepEqual(r.sourceFiles.map(s=>s.fileId),r.sourceMeshes);let vertexOffset=0,triangleOffset=0;
 for(const s of r.sourceFiles){
  assert(table.some(t=>t['concept id']===r.sourceClass&&t.name===r.sourceClassName&&t['element file id']===s.fileId));
  assert.equal(hash(fs.readFileSync(path.join(dist,'sources/bp3d-shoulder',s.fileId+'.obj'))),s.sha256);
  assert.equal(s.vertexStart,vertexOffset);assert.equal(s.triangleStart,triangleOffset);vertexOffset+=s.vertices;triangleOffset+=s.triangles;
 }
 assert.equal(vertexOffset,r.vertices);assert.equal(triangleOffset,r.triangles);assert.equal(r.sourceSHA256,r.sourceFiles.length===1?r.sourceFiles[0].sha256:null);
 if(['artery','vein'].includes(r.group)){
  assert.equal(r.kind,r.group);assert(r.extentNote&&r.representationNote&&r.routeNote);assert.equal(r.parentMuscle,null);assert.deepEqual(r.relatedParts,[]);
  for(const link of r.routeLinks){assert(records.some(t=>t.id===link.target&&t.group===r.group));assert.notEqual(link.target,r.id);assert(['continues_as','usual_branch_of','has_selected_branch','usual_drains_to','communicates_with'].includes(link.relationship));assert(link.sources.every(id=>sources.some(s=>s.id===id)));}
 }
 for(const id of r.relatedParts){const related=records.find(x=>x.id===id);assert(related&&related.parentMuscle===r.parentMuscle&&related.id!==r.id);assert(related.relatedParts.includes(r.id));}
 if(r.kind==='bone'){
  const old=bones.find(b=>b.id===r.boneId);assert(old&&old.sourceConcept===r.sourceConcept);assert.equal(r.positionSHA256,old.positionSHA256);assert.equal(r.indexSHA256,old.indexSHA256);
  assert.equal(parseView('#body=male&layer=skeleton&scene=bones&structure='+r.boneId,ids).selected,r.boneId);boneMatches++;
 }
}
assert(matchesQuery(records.find(r=>r.sourceConcept==='FMA34680'),'anterior deltoid'));assert(matchesQuery(records.find(r=>r.sourceConcept==='FMA32544'),'SITS'));assert(!matchesQuery(records.find(r=>r.sourceConcept==='FMA32544'),'left supraspinatus'));
assert(matchesQuery(records.find(r=>r.sourceConcept==='FMA22696'),'profunda brachii'));assert(!matchesQuery(records.find(r=>r.sourceConcept==='FMA13325'),'left cephalic'));
assert.deepEqual(records.find(r=>r.sourceConcept==='FMA22685').sourceMeshes,['FJ2291','FJ2292']);
assert.equal(records.find(r=>r.sourceConcept==='FMA10698').routeLinks.length,0,'No skipped thyrocervical intermediate');
assert(records.find(r=>r.sourceConcept==='FMA22964').routeLinks.every(l=>l.relationship==='communicates_with'),'No median-cubital flow direction inferred');
let routeCases=0;
for(const view of VIEWS)for(let mask=0;mask<1<<GROUPS.length;mask++)for(const selected of [null,...records.map(r=>r.id)]){
 const s=normaliseShoulder({view,groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:records.map(r=>r.id),selected},records);
 assert.deepEqual(parseShoulder(encodeShoulder(s),records),s);routeCases++;
 const r=records.find(r=>r.id===selected);if(r){assert(recordVisible(r,s));assert(!recordVisible(r,hideRecord(s,r.id,records)));assert.equal(hideRecord(s,r.id,records).selected,null);assert(!recordVisible(r,setGroup(s,r.group,false,records)));}
}
for(const view of VIEWS)assert.deepEqual(parseShoulder('#view='+view,records),preset(view,records));
assert.deepEqual(preset('overview',records).groups,OVERVIEW_GROUPS);
for(const view of ['vessels','arteries','veins']){const s=preset(view,records);assert(!records.some(r=>MUSCLE_GROUPS.includes(r.group)&&recordVisible(r,s)));assert(s.groups.includes('bone'));assert.equal(s.groups.includes('artery'),view!=='veins');assert.equal(s.groups.includes('vein'),view!=='arteries');}
const oldLink=parseShoulder('#view=deep-anterior&groups=deltoid,cuff,anterior,posterior,other,bone&structure=shoulder-fma37668',records);assert.equal(oldLink.selected,'shoulder-fma37668');assert.deepEqual(oldLink.groups,OVERVIEW_GROUPS);
assert.equal(parseShoulder('#structure=thigh-fma45888',records).selected,null);assert.equal(parseShoulder('#structure=lower-femurr',records).selected,null);assert.deepEqual(parseShoulder('#groups=',records).groups,[]);
assert.equal(parseShoulder('#view=invalid&structure=%3Cscript%3E',records).view,'overview');
assert(!recordVisible(records.find(r=>r.sourceConcept==='FMA37684'),preset('deep-anterior',records)));assert(recordVisible(records.find(r=>r.sourceConcept==='FMA37668'),preset('deep-anterior',records)));
assert(!recordVisible(records.find(r=>r.sourceConcept==='FMA37697'),preset('deep-posterior',records)));assert(recordVisible(records.find(r=>r.sourceConcept==='FMA37695'),preset('deep-posterior',records)));
registerHooks({resolve(s,c,next){if(s==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};if(s.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',s.slice(13))).href,shortCircuit:true};return next(s,c);}});
const THREE=await import('three'),{GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js'),{ShoulderViewer}=await import('../dist/shoulder-viewer.js');
const bytes=fs.readFileSync(path.join(dist,evidence.asset.file));assert.equal(hash(bytes),evidence.asset.sha256);assert.equal(bytes.length,evidence.asset.bytes);
const loaded=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');
const viewer=Object.create(ShoulderViewer.prototype);viewer.root=loaded.scene;viewer.meshes=[];viewer.mode='shoulder';viewer.selected=null;viewer.isolated=false;viewer.cutaway=false;viewer.requestRender=()=>{};viewer.reportOrientation=()=>{};let framed;viewer.fitBox=b=>framed=b.clone();
viewer.root.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.userData.atlasId=m.userData.structure_id;viewer.meshes.push(m);}});assert.equal(viewer.meshes.length,40);
for(const m of viewer.meshes){
 const r=records.find(r=>r.id===m.userData.atlasId);assert(r);assert.equal(m.userData.source_concept,r.sourceConcept);assert.equal(m.userData.tissue_group,r.group);
 const p=m.geometry.attributes.position,n=m.geometry.attributes.normal,index=m.geometry.index;assert.equal(p.count,r.vertices);assert.equal(n.count,r.vertices);assert(p.array.every(Number.isFinite));assert(n.array.every(Number.isFinite));assert.equal(index.count,r.triangles*3);assert(index.array.every(i=>i>=0&&i<r.vertices));
 assert.equal(hash(Buffer.from(p.array.buffer,p.array.byteOffset,p.array.byteLength)),r.positionSHA256);assert.equal(hash(Buffer.from(index.array.buffer,index.array.byteOffset,index.array.byteLength)),r.indexSHA256);
}
let visibilityCases=0;
for(let mask=0;mask<1<<GROUPS.length;mask++){
 const s=normaliseShoulder({groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:[],selected:null},records);viewer.setView(s);
 for(const m of viewer.meshes){assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),s));visibilityCases++;}
 viewer.reset();for(const m of viewer.meshes)assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),s));
}
let frameCases=0;
for(const view of VIEWS){
 viewer.viewState=preset(view,records);viewer.frameStudy();assert(framed&&!framed.isEmpty());frameCases++;
 if(view==='cuff'){const expected=new THREE.Box3();viewer.meshes.filter(m=>m.userData.tissue_group==='cuff'||['FMA13322','FMA13395'].includes(m.userData.source_concept)).forEach(m=>expected.expandByObject(m));assert(framed.equals(expected));}
 if(['overview','vessels','arteries','veins'].includes(view)){const regional=new THREE.Box3();viewer.meshes.filter(m=>MUSCLE_GROUPS.includes(m.userData.tissue_group)).forEach(m=>regional.expandByObject(m));assert(framed.equals(regional),'Regional framing retains muscle bounds, regardless of full vessel extents');}
 if(view==='bones'){const boneBox=new THREE.Box3();viewer.meshes.filter(m=>m.userData.tissue_group==='bone').forEach(m=>boneBox.expandByObject(m));assert(framed.equals(boneBox));}
 viewer.frameStudy(true);const full=new THREE.Box3();viewer.meshes.forEach(m=>full.expandByObject(m));assert(framed.equals(full));frameCases++;
}
viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);viewer.controls={target:new THREE.Vector3()};viewer.pointer=new THREE.Vector2();viewer.raycaster=new THREE.Raycaster();viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};let hit=null;viewer.callbacks={onPick:id=>hit=id};let pickingCases=0;
for(const mesh of viewer.meshes)for(const packet of records.find(r=>r.id===mesh.userData.atlasId).sourceFiles){
 const id=mesh.userData.atlasId;viewer.setView(normaliseShoulder({selected:id,groups:GROUPS,hidden:[],view:'overview'},records));viewer.isolate(true);assert.deepEqual(viewer.meshes.filter(m=>m.visible),[mesh]);
 const p=mesh.geometry.attributes.position,idx=mesh.geometry.index;let center,normal;
 for(let o=packet.triangleStart*3;o<(packet.triangleStart+packet.triangles)*3;o+=3){const pts=[0,1,2].map(i=>new THREE.Vector3().fromBufferAttribute(p,idx.getX(o+i)));normal=pts[1].clone().sub(pts[0]).cross(pts[2].clone().sub(pts[0]));if(normal.length()>1e-10){normal.normalize();center=pts[0].clone().add(pts[1]).add(pts[2]).multiplyScalar(1/3);break;}}
 assert(center);mesh.localToWorld(center);viewer.camera.position.copy(center).addScaledVector(normal,.2);viewer.camera.lookAt(center);viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,id);pickingCases++;
 viewer.setView(normaliseShoulder({groups:[],hidden:[],selected:null},records));hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,null);pickingCases++;viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible));
}
for(const file of ['shoulder.js','shoulder-state.js','shoulder-viewer.js'])execFileSync(process.execPath,['--check',path.join(dist,file)]);
const html=fs.readFileSync(path.join(dist,'shoulder.html'),'utf8'),htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(htmlIds).size,htmlIds.length);
for(const file of ['shoulder.html','shoulder.js'])for(const m of fs.readFileSync(path.join(dist,file),'utf8').matchAll(/(?:src|href)="([^"$]+)"/g)){const r=m[1].split('#')[0];if(r&&!/^(https?:|data:)/.test(r))assert(fs.existsSync(path.join(dist,r)),r);}
const result={status:'passed',release:'0.10.0',entries:40,musclePartHeadEntries:16,namedMuscles:11,arteries:11,veins:8,sourcePacketsCompared:41,priorPayloadsPreserved:21,bonePayloadMatches:boneMatches,routeCases,actualMeshVisibilityCases:visibilityCases,actualTrianglePickingCases:pickingCases,frameCases,verticesCompared:report.verticesCompared,trianglesCompared:report.trianglesCompared,assetBytes:bytes.length,assetSHA256:evidence.asset.sha256,medicalApproval:false,browserTested:false,limitations:['Source/data and real Three.js CPU geometry only. No DOM, browser, canvas, WebGL or Mac/iPad acceptance.']};
fs.writeFileSync(path.join(dist,'data/shoulder-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
