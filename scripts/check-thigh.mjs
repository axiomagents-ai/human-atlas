// Regional-scene integrity and actual Three.js CPU geometry behaviour.
// This script does not create a browser, WebGL context, DOM or preview server.
import {registerHooks} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import {execFileSync} from 'node:child_process';
import {GROUPS,normaliseThigh,parseThigh,encodeThigh,recordVisible,setGroup,hideRecord,preset} from '../dist/thigh-state.js';
import {canPublish} from '../dist/state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist');
const read=p=>JSON.parse(fs.readFileSync(path.join(dist,p),'utf8'));
const hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=read('data/thigh.json'),evidence=read('data/thigh-evidence.json'),sources=read('data/thigh-sources.json'),report=read('data/thigh-source-check.json');
const old=read('data/male-bones.json'),body=read('data/structures.json');
assert.equal(records.length,31);assert.equal(new Set(records.map(r=>r.id)).size,31);
assert.equal(records.filter(r=>r.kind==='muscle').length,12);assert.equal(records.filter(r=>r.kind==='muscle head').length,2);assert.equal(records.filter(r=>r.kind==='bone').length,5);
assert.equal(records.filter(r=>r.group==='artery').length,5);
assert.equal(records.filter(r=>r.group==='vein').length,7);
assert.equal(new Set(records.flatMap(r=>r.sourceMeshes)).size,31,'No duplicate source object');
assert.equal(evidence.vesselCoverage.preservedPriorEntries,19);
assert.equal(evidence.reviewStatus,'draft');assert.equal(evidence.medicalApproval,false);assert.equal(evidence.expertReviewer,null);
assert.equal(report.status,'passed');assert.equal(report.entries,31);assert.equal(report.assetSHA256,evidence.asset.sha256);
assert.equal(report.sourceArchiveSHA256,evidence.inputs.find(i=>i.file.endsWith('.zip')).sha256);
const ids=new Set([...body,...old,...read('data/lower-body.json'),...read('data/eye.json')].map(r=>r.id));
const table=fs.readFileSync(path.join(dist,'sources/bp3d-detail/isa_element_parts.txt'),'utf8').trim().split(/\r?\n/).map(l=>l.split('\t'));
const keys=table.shift();const rows=table.map(r=>Object.fromEntries(keys.map((k,i)=>[k,r[i]])));
for(const r of records){
  assert(!ids.has(r.id));assert(!canPublish(r));assert.equal(r.side,'right');assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);
  assert(r.sources.every(id=>sources.some(s=>s.id===id)));
  const source=rows.filter(v=>v['concept id']===r.sourceConcept);assert.equal(source.length,1);
  assert.equal(source[0].name,r.sourceName);assert.equal(source[0]['element file id'],r.sourceMeshes[0]);
  assert(['FMA5018','FMA85453','FMA22429','FMA5022','FMA50720','FMA50723'].includes(r.sourceClass));
  assert(rows.some(v=>v['concept id']===r.sourceClass&&v.name===r.sourceClassName&&v['element file id']===r.sourceMeshes[0]),'Retained source class membership is real');
  assert.equal(hash(fs.readFileSync(path.join(dist,'sources/bp3d-thigh',r.sourceMeshes[0]+'.obj'))),r.sourceSHA256);
  if(['artery','vein'].includes(r.group)){
    assert.equal(r.kind,r.group);assert.equal(r.sourceClass,r.group==='artery'?'FMA50720':'FMA50723');
    assert(r.extentNote&&r.representationNote);assert(!r.name.toLowerCase().includes('superficial femoral vein'));
    for(const link of r.routeLinks){
      assert(records.some(t=>t.id===link.target&&t.group===r.group),'Route stays in a real same-type source selection');
      assert(link.sources.every(id=>sources.some(s=>s.id===id)));assert.notEqual(link.target,r.id);
    }
  }
  if(r.kind==='bone'){
    const original=old.find(b=>b.sourceConcept===r.sourceConcept);assert(original);
    assert.equal(r.positionSHA256,original.positionSHA256);assert.equal(r.indexSHA256,original.indexSHA256);
    assert.equal(r.overviewId,original.overviewId);assert(body.some(b=>b.id===r.overviewId));
  }
}
let routes=0;
for(let mask=0;mask<(1<<GROUPS.length);mask++)for(const selected of [null,...records.map(r=>r.id)]){
  const groups=GROUPS.filter((g,i)=>mask&(1<<i));
  const s=normaliseThigh({selected,groups,hidden:records.map(r=>r.id)},records);
  assert.deepEqual(parseThigh(encodeThigh(s),records),s);routes++;
  const r=records.find(r=>r.id===selected);
  if(r){
    assert(recordVisible(r,s),'A deep-linked selection reveals itself');
    const hidden=hideRecord(s,r.id,records);assert.equal(hidden.selected,null);assert(!recordVisible(r,hidden));
    const off=setGroup(s,r.group,false,records);assert.equal(off.selected,null);assert(!recordVisible(r,off));
  }
}
for(const name of ['vessels','arteries','veins']){
 const state=preset(name,records);
 assert(!records.some(r=>['anterior','medial','posterior'].includes(r.group)&&recordVisible(r,state)),'Vessel preset removes obscuring muscles');
 const groups=name==='vessels'?['bone','artery','vein']:name==='arteries'?['bone','artery']:['bone','vein'];
 assert.deepEqual(state.groups,GROUPS.filter(g=>groups.includes(g)));
 assert.deepEqual(parseThigh(encodeThigh(state),records),state);
}
const oldLink=parseThigh('#groups=anterior,medial,posterior,bone&structure=thigh-fma45888',records);
assert.equal(oldLink.selected,'thigh-fma45888');assert(!oldLink.groups.includes('artery'),'Old saved views keep their original visibility');
assert.equal(parseThigh('#structure=bone-fma24474&groups=bad&hidden=unknown',records).selected,null);
assert.deepEqual(parseThigh('#groups=',records).groups,[],'All-hidden links are valid');
const deep=preset('deep',records);
assert(!recordVisible(records.find(r=>r.sourceConcept==='FMA38928'),deep));
assert(recordVisible(records.find(r=>r.sourceConcept==='FMA38934'),deep));
registerHooks({resolve(specifier,context,next){
  if(specifier==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};
  if(specifier.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',specifier.slice(13))).href,shortCircuit:true};
  return next(specifier,context);
}});
const THREE=await import('three'),{GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js'),{ThighViewer}=await import('../dist/thigh-viewer.js');
const bytes=fs.readFileSync(path.join(dist,evidence.asset.file));assert.equal(hash(bytes),evidence.asset.sha256);assert.equal(bytes.length,evidence.asset.bytes);
const loaded=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');
const viewer=Object.create(ThighViewer.prototype);
viewer.root=loaded.scene;viewer.mode='thigh';viewer.meshes=[];viewer.selected=null;viewer.isolated=false;viewer.cutaway=false;
viewer.requestRender=()=>{};let framedBox;viewer.fitBox=b=>{framedBox=b.clone();};viewer.reportOrientation=()=>{};
viewer.root.traverse(m=>{if(m.isMesh){m.userData.atlasId=m.userData.structure_id;viewer.meshes.push(m);}});
assert.equal(viewer.meshes.length,31);
for(const m of viewer.meshes){
  const r=records.find(r=>r.id===m.userData.atlasId);assert(r);assert.equal(m.userData.tissue_group,r.group);
  const p=m.geometry.attributes.position,f=m.geometry.index;
  assert.equal(p.count,r.vertices);assert.equal(f.count,r.triangles*3);
  assert.equal(hash(Buffer.from(p.array.buffer,p.array.byteOffset,p.array.byteLength)),r.positionSHA256);
  assert.equal(hash(Buffer.from(f.array.buffer,f.array.byteOffset,f.array.byteLength)),r.indexSHA256);
  assert(p.array.every(Number.isFinite));assert(f.array.every(i=>i>=0&&i<p.count));
}
viewer.frameRegion();
const regionalBox=new THREE.Box3();viewer.meshes.filter(m=>['anterior','medial','posterior'].includes(m.userData.tissue_group)).forEach(m=>regionalBox.expandByObject(m));
assert(framedBox.equals(regionalBox),'Thigh framing uses muscle extents, not the long great saphenous object');
viewer.frameRegion(true);const fullBox=new THREE.Box3();viewer.meshes.forEach(m=>fullBox.expandByObject(m));
assert(framedBox.equals(fullBox),'Fit all includes all full supplied vessel and bone extents');
assert(fullBox.getSize(new THREE.Vector3()).y>regionalBox.getSize(new THREE.Vector3()).y);
let visibility=0,picking=0,last=null;
viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);viewer.controls={target:new THREE.Vector3()};
viewer.pointer=new THREE.Vector2();viewer.raycaster=new THREE.Raycaster();
viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};
viewer.callbacks={onPick:id=>{last=id;}};
for(let mask=0;mask<(1<<GROUPS.length);mask++){
  const state=normaliseThigh({groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:[],selected:null},records);
  viewer.setView(state);
  for(const mesh of viewer.meshes){assert.equal(mesh.visible,recordVisible(records.find(r=>r.id===mesh.userData.atlasId),state));visibility++;}
  viewer.reset();for(const mesh of viewer.meshes)assert.equal(mesh.visible,recordVisible(records.find(r=>r.id===mesh.userData.atlasId),state));
}
for(const mesh of viewer.meshes){
  const id=mesh.userData.atlasId,r=records.find(r=>r.id===id);
  viewer.setView(normaliseThigh({selected:id,groups:GROUPS,hidden:[]},records));viewer.isolate(true);
  assert.deepEqual(viewer.meshes.filter(m=>m.visible),[mesh]);
  const p=mesh.geometry.attributes.position,idx=mesh.geometry.index;
  let center,normal;
  for(let offset=0;offset<idx.count;offset+=3){
    const pts=[0,1,2].map(i=>new THREE.Vector3().fromBufferAttribute(p,idx.getX(offset+i)));
    normal=pts[1].clone().sub(pts[0]).cross(pts[2].clone().sub(pts[0]));
    if(normal.length()>1e-10){normal.normalize();center=pts[0].clone().add(pts[1]).add(pts[2]).multiplyScalar(1/3);break;}
  }
  assert(center);mesh.localToWorld(center);
  viewer.camera.position.copy(center).addScaledVector(normal,.2);viewer.camera.lookAt(center);viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);
  last=null;viewer.pick({clientX:50,clientY:50});assert.equal(last,id);picking++;
  viewer.setView(normaliseThigh({groups:[],hidden:[],selected:null},records));last=null;viewer.pick({clientX:50,clientY:50});assert.equal(last,null);picking++;
  viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible));
}
for(const f of ['thigh.js','thigh-state.js','thigh-viewer.js'])execFileSync(process.execPath,['--check',path.join(dist,f)]);
const html=fs.readFileSync(path.join(dist,'thigh.html'),'utf8'),htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);
assert.equal(new Set(htmlIds).size,htmlIds.length);
for(const m of html.matchAll(/(?:src|href)="([^"$]+)"/g)){
  const route=m[1].split('#')[0];if(route&&!/^(https?:|data:)/.test(route))assert(fs.existsSync(path.join(dist,route)),route);
}
const result={status:'passed',release:'0.6.0',entries:31,routeCases:routes,actualMeshVisibilityChecks:visibility,actualTrianglePickingChecks:picking,
  sourceVertices:report.verticesCompared,sourceTriangles:report.trianglesCompared,assetSHA256:evidence.asset.sha256,
  sameReferenceBonePayloads:5,arteries:5,veins:7,frameExtentChecks:2,medicalApproval:false,browserTested:false,limitations:['CPU geometry and data tests only; no browser, WebGL, Safari or iPad test.']};
fs.writeFileSync(path.join(dist,'data/thigh-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
