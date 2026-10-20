// Data, routing and real Three.js CPU geometry checks. No browser or WebGL.
import {registerHooks} from 'node:module';
import {fileURLToPath,pathToFileURL} from 'node:url';
import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
import {GROUPS,VIEWS,normaliseLimb,parseLimb,encodeLimb,recordVisible,setGroup,hideRecord,preset} from '../dist/limb-state.js';
import {canPublish,matchesQuery} from '../dist/state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist');
const read=p=>JSON.parse(fs.readFileSync(path.join(dist,p),'utf8')),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=read('data/limb.json'),evidence=read('data/limb-evidence.json'),sources=read('data/limb-sources.json'),report=read('data/limb-source-check.json'),packets=read('sources/open3d-limb/source-primitives.json');
const other=new Set(['structures','eye','lower-body','male-bones','knee','thigh'].flatMap(f=>read('data/'+f+'.json').map(r=>r.id)));
assert.equal(records.length,38);assert.equal(new Set(records.map(r=>r.id)).size,38);assert.equal(new Set(records.map(r=>r.sourceName)).size,38);assert.equal(new Set(records.map(r=>r.positionSHA256+':'+r.indexSHA256)).size,38,'No duplicate source payloads');
assert.deepEqual(Object.fromEntries(GROUPS.map(g=>[g,records.filter(r=>r.group===g).length])),{nerve:12,bone:5,muscle:8,vessel:4,ligament:3,cartilage:3,meniscus:2,capsule:1});
assert.equal(evidence.license,'CC BY-SA 4.0');assert.equal(evidence.medicalApproval,false);assert.equal(evidence.expertReviewer,null);assert.equal(report.status,'passed');assert.equal(report.assetSHA256,evidence.asset.sha256);
assert.equal(report.entries,38);assert.equal(report.sourceArchiveSHA256,evidence.inputs[0].sha256);
for(const r of records){
 assert(!other.has(r.id));assert(!canPublish(r));assert.equal(r.side,'right');assert.equal(r.reference,'open3d-lower-limb');assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);assert.equal(r.license,'CC BY-SA 4.0');assert(r.sources.every(id=>sources.some(s=>s.id===id)));
 const packet=packets.find(p=>p.id===r.id);assert(packet);assert.equal(packet.sourceName,r.sourceName);assert.equal(packet.sourceNode,r.sourceNode);assert.equal(packet.sourceMesh,r.sourceMesh);assert.equal(hash(fs.readFileSync(path.join(dist,'sources/open3d-limb',packet.compressedFile))),packet.sha256);
 if(r.compareId)assert(records.some(x=>x.id===r.compareId&&x.group==='ligament'));
}
assert(!records.some(r=>r.sourceName.includes('Medial collatertal')),'Uninterpreted capsular overlay is withheld');
assert(matchesQuery(records.find(r=>r.id==='open3d-common-fibular-nerve'),'peroneal'));
assert(matchesQuery(records.find(r=>r.id==='open3d-acl'),'ACL'));
let routes=0;
for(let mask=0;mask<(1<<GROUPS.length);mask++)for(const selected of [null,...records.map(r=>r.id)]){
 const state=normaliseLimb({groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:records.map(r=>r.id),selected,view:'nerves'},records);
 assert.deepEqual(parseLimb(encodeLimb(state),records),state);routes++;
 const r=records.find(r=>r.id===selected);if(r){assert(recordVisible(r,state));const hidden=hideRecord(state,r.id,records);assert.equal(hidden.selected,null);assert(!recordVisible(r,hidden));const off=setGroup(state,r.group,false,records);assert.equal(off.selected,null);assert(!recordVisible(r,off));}
}
for(const view of VIEWS)assert.deepEqual(parseLimb(encodeLimb(preset(view,records)),records),preset(view,records));
assert.equal(parseLimb('#structure=thigh-fma21188',records).selected,null);
assert.equal(parseLimb('#structure=lower-femurr',records).selected,null);
assert.equal(parseLimb('#structure=open3d-acl',records).view,'knee');
assert.deepEqual(parseLimb('#view=ligaments',records),preset('ligaments',records));
assert.deepEqual(parseLimb('#groups=',records).groups,[]);
registerHooks({resolve(s,c,next){if(s==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};if(s.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',s.slice(13))).href,shortCircuit:true};return next(s,c);}});
const THREE=await import('three'),{GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js'),{LimbViewer}=await import('../dist/limb-viewer.js');
const bytes=fs.readFileSync(path.join(dist,evidence.asset.file));assert.equal(hash(bytes),evidence.asset.sha256);assert.equal(bytes.length,evidence.asset.bytes);
const loaded=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');
const viewer=Object.create(LimbViewer.prototype);viewer.root=loaded.scene;viewer.mode='limb';viewer.meshes=[];viewer.selected=null;viewer.isolated=false;viewer.cutaway=false;viewer.requestRender=()=>{};let framed;viewer.fitBox=b=>framed=b.clone();viewer.reportOrientation=()=>{};
viewer.root.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.userData.atlasId=m.userData.structure_id;viewer.meshes.push(m);}});assert.equal(viewer.meshes.length,38);
for(const m of viewer.meshes){
 const r=records.find(r=>r.id===m.userData.atlasId);assert(r);assert.equal(m.userData.tissue_group,r.group);assert.equal(m.userData.source_object,r.sourceName);assert.equal(m.userData.anatomy_kind,r.kind);
 for(const [name,field] of [['position','positionSHA256'],['normal','normalSHA256']]){const a=m.geometry.attributes[name];assert.equal(a.count,r.vertices);assert(a.array.every(Number.isFinite));assert.equal(hash(Buffer.from(a.array.buffer,a.array.byteOffset,a.array.byteLength)),r[field]);}
 const index=m.geometry.index;assert.equal(index.count,r.triangles*3);assert(index.array.every(i=>i>=0&&i<r.vertices));assert.equal(hash(Buffer.from(index.array.buffer,index.array.byteOffset,index.array.byteLength)),r.indexSHA256);
}
viewer.viewState=preset('knee',records);viewer.frameStudy();const kneeBox=new THREE.Box3();viewer.meshes.filter(m=>['ligament','cartilage','meniscus','capsule'].includes(m.userData.tissue_group)).forEach(m=>kneeBox.expandByObject(m));assert(framed.equals(kneeBox));
viewer.frameStudy(true);const allBox=new THREE.Box3();viewer.meshes.forEach(m=>allBox.expandByObject(m));assert(framed.equals(allBox));assert(allBox.getSize(new THREE.Vector3()).y>kneeBox.getSize(new THREE.Vector3()).y*2);
let visibility=0,picking=0,last=null;
viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);viewer.controls={target:new THREE.Vector3()};viewer.pointer=new THREE.Vector2();viewer.raycaster=new THREE.Raycaster();viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};viewer.callbacks={onPick:id=>last=id};
for(let mask=0;mask<(1<<GROUPS.length);mask++){
 const state=normaliseLimb({groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:[],selected:null,view:'nerves'},records);viewer.setView(state);
 for(const m of viewer.meshes){assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),state));visibility++;}
 viewer.reset();for(const m of viewer.meshes)assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),state));
}
for(const mesh of viewer.meshes){
 const id=mesh.userData.atlasId;viewer.setView(normaliseLimb({selected:id,groups:GROUPS,hidden:[],view:'nerves'},records));viewer.isolate(true);assert.deepEqual(viewer.meshes.filter(m=>m.visible),[mesh]);
 const p=mesh.geometry.attributes.position,idx=mesh.geometry.index;let center,normal;
 for(let o=0;o<idx.count;o+=3){const pts=[0,1,2].map(i=>new THREE.Vector3().fromBufferAttribute(p,idx.getX(o+i)));normal=pts[1].clone().sub(pts[0]).cross(pts[2].clone().sub(pts[0]));if(normal.length()>1e-10){normal.normalize();center=pts[0].clone().add(pts[1]).add(pts[2]).multiplyScalar(1/3);break;}}
 assert(center);mesh.localToWorld(center);viewer.camera.position.copy(center).addScaledVector(normal,.2);viewer.camera.lookAt(center);viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);last=null;viewer.pick({clientX:50,clientY:50});assert.equal(last,id);picking++;
 viewer.setView(normaliseLimb({groups:[],hidden:[],selected:null,view:'nerves'},records));last=null;viewer.pick({clientX:50,clientY:50});assert.equal(last,null);picking++;viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible));
}
for(const file of ['limb.js','limb-state.js','limb-viewer.js'])execFileSync(process.execPath,['--check',path.join(dist,file)]);
const html=fs.readFileSync(path.join(dist,'limb.html'),'utf8'),htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(htmlIds).size,htmlIds.length);
for(const text of [html,fs.readFileSync(path.join(dist,'limb.js'),'utf8')])for(const m of text.matchAll(/(?:src|href)="([^"$]+)"/g)){const route=m[1].split('#')[0];if(route&&!/^(https?:|data:)/.test(route))assert(fs.existsSync(path.join(dist,route)),route);}
const result={status:'passed',release:'0.7.0',entries:38,nerveSegmentBranchEntries:12,ligamentBodies:3,routeCases:routes,actualMeshVisibilityChecks:visibility,actualTrianglePickingChecks:picking,frameExtentChecks:2,sourceVertices:report.verticesCompared,sourceNormals:report.normalsCompared,sourceTriangles:report.trianglesCompared,assetSHA256:evidence.asset.sha256,medicalApproval:false,browserTested:false,limitations:['CPU geometry/data tests; no browser, canvas, WebGL or Mac/iPad acceptance.']};
fs.writeFileSync(path.join(dist,'data/limb-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
