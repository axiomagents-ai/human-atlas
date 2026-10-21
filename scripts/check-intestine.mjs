// Source/data and actual Three.js CPU checks. No DOM, WebGL or medical acceptance.
import {registerHooks} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
import {REFERENCES,GROUPS,VIEWS,normaliseIntestine,parseIntestine,encodeIntestine,preset,selectIntestine,switchReference,setGroup,hideRecord,recordVisible} from '../dist/intestine-state.js';
import {intestineStages,intestinalParts} from '../dist/intestine-content.js';import {intestinalMap} from '../dist/intestine-map.js';import {canPublish} from '../dist/state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist'),read=n=>JSON.parse(fs.readFileSync(path.join(dist,'data',n+'.json'),'utf8')),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=read('intestine'),e=read('intestine-evidence'),sources=read('intestine-sources'),source=read('intestine-source-check');
assert.equal(source.status,'passed');assert.equal(records.length,19);assert.equal(new Set(records.map(r=>r.id)).size,19);assert.equal(intestinalParts.length,12);assert.equal(e.medicalApproval,false);assert.equal(e.browserTested,false);assert.equal(source.verticesCompared,39223);assert.equal(source.orderedTrianglesCompared,77276);
for(const r of [...records,...intestinalParts]){assert(!canPublish(r));assert.equal(r.reviewStatus,'draft');assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);assert(r.sources.every(id=>sources.some(s=>s.id===id)));}
assert.equal(records.filter(r=>r.identityUncertain).length,3);assert.equal(new Set(sources.map(s=>s.id)).size,sources.length);for(const ref of REFERENCES)assert.equal(records.filter(r=>r.reference===ref).length,ref==='female'?9:10);
let routeCases=0,restoredCases=0,switchCases=0,revealCases=0;
for(const reference of REFERENCES)for(const view of VIEWS){
 const base=preset(view,reference,records);assert.deepEqual(parseIntestine('#reference='+reference+'&view='+view,records),base);assert.deepEqual(parseIntestine(encodeIntestine(base),records),base);routeCases++;
 for(let mask=0;mask<1<<GROUPS.length;mask++)for(const selected of [null,...records.filter(r=>r.reference===reference).map(r=>r.id)]){
  const s=normaliseIntestine({reference,view,selected,groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:records.map(r=>r.id)},records);
  assert.deepEqual(parseIntestine(encodeIntestine(s),records),s);routeCases++;
  if(selected){const r=records.find(r=>r.id===selected);assert(recordVisible(r,s));assert(!recordVisible(r,hideRecord(s,r.id,records)));assert(!recordVisible(r,setGroup(s,r.group,false,records)));}
 }
 const restored=normaliseIntestine({...base,hidden:[]},records);assert.deepEqual(parseIntestine(encodeIntestine(restored),records),restored);restoredCases++;
}
for(const r of records){
 const s=selectIntestine(preset('capsule',r.reference,records),r.id,records),linked=parseIntestine('#structure='+r.id,records);assert(recordVisible(r,s)&&recordVisible(r,linked));assert.equal(linked.reference,r.reference);
 revealCases++;
 const next=switchReference(s,r.reference==='female'?'male':'female',records),matches=records.filter(x=>x.reference===next.reference&&x.group===r.group&&x.sourceConcept===r.sourceConcept&&!x.identityUncertain);
 if(r.identityUncertain||matches.length!==1)assert.equal(next.selected,null);else{assert.equal(next.selected,matches[0].id);assert(recordVisible(matches[0],next));}switchCases++;
}
for(const reference of REFERENCES)for(const stage of intestineStages)for(const level of ['plain','detail'])for(const part of intestinalParts){const s=normaliseIntestine({...preset('regions',reference,records),stage:stage.id,part:part.id,level},records);assert.deepEqual(parseIntestine(encodeIntestine(s),records),s);routeCases++;}
for(const bad of ['lu-female-8','ht-female-septum','<script>','https://example.com/x']){const s=parseIntestine('#structure='+encodeURIComponent(bad)+'&part='+encodeURIComponent(bad),records);assert.equal(s.selected,null);assert.equal(s.part,intestinalParts[0].id);}assert.deepEqual(parseIntestine('#groups=&hidden=',records).groups,[]);
const svg=intestinalMap(),targets=[...svg.matchAll(/data-part="([^"]+)"/g)].map(m=>m[1]);assert.equal(targets.length,12);assert.deepEqual(new Set(targets),new Set(intestinalParts.map(p=>p.id)));assert(!/animate|setInterval/.test(svg));
const baseline=fs.readFileSync(path.join(dist,e.preservation.baseline));assert.equal(hash(baseline),e.preservation.sha256);const old=JSON.parse(baseline);assert.equal(old.assets.length,23);for(const a of old.assets)assert.equal(hash(fs.readFileSync(path.join(dist,a.file))),a.sha256);
registerHooks({resolve(s,c,next){if(s==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};if(s.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',s.slice(13))).href,shortCircuit:true};return next(s,c);}});
const THREE=await import('three'),{GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js'),{IntestineViewer}=await import('../dist/intestine-viewer.js');let visibilityCases=0,pickingCases=0,frameCases=0;
for(const reference of REFERENCES){
 const asset=e.assets.find(a=>a.file==='assets/'+reference+'-intestine.glb'),bytes=fs.readFileSync(path.join(dist,asset.file));assert.equal(hash(bytes),asset.sha256);assert.equal(source.assets[asset.file],asset.sha256);
 const loaded=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');const viewer=Object.create(IntestineViewer.prototype);viewer.root=loaded.scene;viewer.meshes=[];viewer.mode='intestine';viewer.isolated=false;viewer.selected=null;viewer.requestRender=()=>{};viewer.reportOrientation=()=>{};let framed;viewer.fitBox=b=>framed=b.clone();
 viewer.root.traverse(m=>{if(!m.isMesh)return;m.material=m.material.clone();m.userData.atlasId=m.userData.structure_id;viewer.meshes.push(m);const r=records.find(r=>r.id===m.userData.atlasId);assert(r);assert.equal(m.userData.reference,reference);assert.equal(m.userData.source_file,r.sourceFile);assert.equal(m.userData.source_node,r.sourceNode);assert(!m.geometry.attributes.color);for(const [a,k] of [[m.geometry.attributes.position,'positionSHA256'],[m.geometry.attributes.normal,'normalSHA256'],[m.geometry.index,'indexSHA256']])assert.equal(hash(Buffer.from(a.array.buffer,a.array.byteOffset,a.array.byteLength)),r[k]);assert.equal(m.geometry.attributes.position.count,r.vertices);assert.equal(m.geometry.index.count,r.triangles*3);});assert.equal(viewer.meshes.length,reference==='female'?9:10);
 viewer.root.position.copy(new THREE.Box3().setFromObject(viewer.root).getCenter(new THREE.Vector3()).negate());viewer.root.updateMatrixWorld(true);const box=fn=>{const b=new THREE.Box3();viewer.meshes.filter(fn).forEach(m=>b.expandByObject(m));return b;};
 for(let mask=0;mask<1<<GROUPS.length;mask++){
  const groups=GROUPS.filter((g,i)=>mask&(1<<i)),s=normaliseIntestine({reference,groups,hidden:[],selected:null},records);viewer.setView(s);
  for(const m of viewer.meshes){const expected=groups.includes(m.userData.tissue_group);assert.equal(m.visible,expected);visibilityCases++;}
  viewer.reset();for(const m of viewer.meshes)assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),s));
  viewer.frameStudy();assert(framed.equals(box(viewer.meshes.some(m=>m.visible)?m=>m.visible:()=>true)));frameCases++;viewer.frameStudy(true);assert(framed.equals(box(()=>true)));frameCases++;
 }
 viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);viewer.controls={target:new THREE.Vector3()};viewer.raycaster=new THREE.Raycaster();viewer.pointer=new THREE.Vector2();viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};let hit=null;viewer.callbacks={onPick:id=>hit=id};
 for(const mesh of viewer.meshes){
  const id=mesh.userData.atlasId;viewer.setView(selectIntestine(preset('capsule',reference,records),id,records));viewer.isolate(true);assert.deepEqual(viewer.meshes.filter(m=>m.visible),[mesh]);viewer.frameStudy();assert(framed.equals(box(m=>m===mesh)));frameCases++;
  const p=mesh.geometry.attributes.position,idx=mesh.geometry.index;let center,normal;
  for(let o=0;o<idx.count;o+=3){const a=[0,1,2].map(i=>new THREE.Vector3().fromBufferAttribute(p,idx.getX(o+i)));normal=a[1].clone().sub(a[0]).cross(a[2].clone().sub(a[0]));if(normal.length()>1e-12){normal.normalize();center=a[0].clone().add(a[1]).add(a[2]).multiplyScalar(1/3);break;}}
  assert(center);mesh.localToWorld(center);viewer.camera.position.copy(center).addScaledVector(normal,.2);viewer.camera.lookAt(center);viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,id);pickingCases++;
  viewer.setView(normaliseIntestine({reference,groups:[],hidden:[],selected:null},records));hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,null);pickingCases++;viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible));
 }
}
for(const f of ['intestine.js','intestine-state.js','intestine-content.js','intestine-map.js','intestine-viewer.js'])execFileSync(process.execPath,['--check',path.join(dist,f)]);
const html=fs.readFileSync(path.join(dist,'intestine.html'),'utf8'),htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(htmlIds).size,htmlIds.length);
for(const m of html.matchAll(/(?:src|href)="([^"$]+)"/g)){const f=m[1].split('#')[0];if(f&&!/^(https?:|data:)/.test(f))assert(fs.existsSync(path.join(dist,f)),f);}
const result={status:'passed',release:'0.18.0',sourceSelections:19,schematicTargets:12,distinctSourceConceptFields:10,unqualifiedSourceConcepts:8,routeCases,restoredVisibilityCases:restoredCases,referenceSwitchCases:switchCases,sourceSelectionCases:19,sourceRevealCases:revealCases,actualMeshVisibilityCases:visibilityCases,actualTrianglePickingCases:pickingCases,frameCases,verticesCompared:source.verticesCompared,normalsCompared:source.normalsCompared,orderedTrianglesCompared:source.orderedTrianglesCompared,prior3DAssetsPreserved:23,medicalApproval:false,browserTested:false,limitations:['Original-source/data and actual Three.js CPU geometry only. Scoped browser DOM/SVG/fallback evidence is separate; 3D/device/medical acceptance remains open.']};fs.writeFileSync(path.join(dist,'data/intestine-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
