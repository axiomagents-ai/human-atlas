// Exercise actual Three.js geometry, visibility, isolation and ray picking on CPU.
// No DOM, canvas, WebGL, preview server or browser is started.
import { registerHooks } from 'node:module';
import { fileURLToPath, pathToFileURL } from 'node:url';
import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
registerHooks({resolve(specifier,context,next){
  if(specifier==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};
  if(specifier.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',specifier.slice(13))).href,shortCircuit:true};
  return next(specifier,context);
}});
const THREE=await import('three');
const {GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js');
const {AtlasViewer}=await import('../dist/viewer.js');
const {KNEE_TISSUES}=await import('../dist/knee.js');
const bytes=fs.readFileSync(path.join(dist,'assets/female-knee.glb'));
const parsed=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');
const viewer=Object.create(AtlasViewer.prototype);
viewer.root=parsed.scene;viewer.mode='knee';viewer.meshes=[];viewer.selected=null;viewer.isolated=false;
viewer.requestRender=()=>{};viewer.fitBox=()=>{};viewer.reportOrientation=()=>{};
viewer.root.traverse(m=>{if(m.isMesh){
  assert(KNEE_TISSUES.includes(m.userData.tissue),'Actual loader retains tissue metadata');
  m.userData.atlasId=m.userData.structure_id;m.userData.baseColor=0xd8c7a7;
  viewer.meshes.push(m);
}});
assert.equal(viewer.meshes.length,8);
let visibilityChecks=0,pickChecks=0,lastPick=null;
viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);
viewer.controls={target:new THREE.Vector3()};
viewer.pointer=new THREE.Vector2();viewer.raycaster=new THREE.Raycaster();
viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};
viewer.callbacks={onPick:id=>{lastPick=id;}};
for(let mask=0;mask<16;mask++){
  const tissues=KNEE_TISSUES.filter((t,i)=>mask&(1<<i));
  viewer.selected=null;viewer.isolated=false;viewer.setTissues(tissues);
  for(const m of viewer.meshes){assert.equal(m.visible,tissues.includes(m.userData.tissue));visibilityChecks++;}
  viewer.reset();
  for(const m of viewer.meshes)assert.equal(m.visible,tissues.includes(m.userData.tissue),'Reset preserves hidden groups');
}
for(const selected of viewer.meshes){
  const id=selected.userData.atlasId;
  viewer.setTissues(KNEE_TISSUES);viewer.select(id);viewer.isolate(true);
  assert.deepEqual(viewer.meshes.filter(m=>m.visible),[selected]);
  const pos=selected.geometry.attributes.position,index=selected.geometry.index;
  const center=new THREE.Vector3();
  for(let i=0;i<3;i++)center.add(new THREE.Vector3().fromBufferAttribute(pos,index.getX(i)));
  center.multiplyScalar(1/3);selected.localToWorld(center);
  viewer.camera.position.copy(center).add(new THREE.Vector3(0,0,.2));viewer.camera.lookAt(center);
  viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);
  lastPick=null;viewer.pick({clientX:50,clientY:50});assert.equal(lastPick,id,'A visible actual source triangle can be picked');pickChecks++;
  viewer.setTissues([]);lastPick=null;viewer.pick({clientX:50,clientY:50});
  assert.equal(lastPick,null,'Hidden actual source geometry cannot be picked');pickChecks++;
  viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible),'Ending isolation does not reveal hidden tissues');
}
console.log(`CPU viewer checks passed: ${visibilityChecks} actual mesh visibility checks, ${pickChecks} source-triangle/hidden picking checks, reset and isolation. No browser/WebGL/device test.`);
