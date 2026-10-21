// Actual vendored Three.js CPU checks. No DOM, browser, canvas or WebGL.
import {registerHooks} from 'node:module';import {fileURLToPath,pathToFileURL} from 'node:url';
import fs from 'node:fs';import path from 'node:path';import crypto from 'node:crypto';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
import {GROUPS,VIEWS,MAJOR_IDS,BRANCH_VIEW_IDS,DEEP_HIDE,normaliseUpper,parseUpper,encodeUpper,recordVisible,setGroup,hideRecord,preset} from '../dist/upper-state.js';
import {canPublish,matchesQuery} from '../dist/state.js';
import {boneParts} from '../dist/bone-tissue-data.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist');
const read=p=>JSON.parse(fs.readFileSync(path.join(dist,'data',p+'.json'),'utf8')),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const records=read('upper'),evidence=read('upper-evidence'),report=read('upper-source-check'),sources=read('upper-sources');
const other=[...['structures','eye','lower-body','male-bones','knee','thigh','limb','shoulder'].flatMap(f=>read(f)),...boneParts];
assert.equal(new Set([...other,...records].map(r=>r.id)).size,other.length+records.length);
assert.equal(records.length,47);assert.equal(new Set(records.map(r=>r.sourceName)).size,47);assert.equal(new Set(records.map(r=>r.sourceNode)).size,47);assert.equal(new Set(records.map(r=>r.positionSHA256+':'+r.indexSHA256)).size,47);
assert.deepEqual(Object.fromEntries(GROUPS.map(g=>[g,records.filter(r=>r.group===g).length])),{plexus:13,nerve:18,bone:5,muscle:7,artery:3,vein:1});
assert.deepEqual(evidence.plexusKinds,{'plexus root':5,'plexus trunk':3,'division group':2,'plexus cord':3});
assert.equal(evidence.neuralSelections,31);assert.equal(evidence.reviewStatus,'draft');assert.equal(evidence.medicalApproval,false);assert.equal(evidence.browserTested,false);assert.equal(evidence.expertReviewer,null);
assert.equal(report.status,'passed');assert.equal(report.entries,47);assert.equal(report.assetSHA256,evidence.asset.sha256);assert.equal(report.sourceArchiveSHA256,evidence.inputs[0].sha256);assert.equal(report.sourceGLBSHA256,evidence.inputs[1].sha256);
const catalogue=JSON.parse(fs.readFileSync(path.join(dist,'sources/open3d-upper/source-catalogue.json'))),packets=JSON.parse(fs.readFileSync(path.join(dist,'sources/open3d-upper/source-primitives.json')));
assert.equal(catalogue.sourceObjects.length,532);assert.equal(catalogue.archiveSHA256,report.sourceArchiveSHA256);assert.equal(catalogue.glbSHA256,report.sourceGLBSHA256);assert.equal(packets.length,47);assert.deepEqual(catalogue.selectedSourceObjects,records.map(r=>r.sourceName));
const baselineBytes=fs.readFileSync(path.join(dist,evidence.preservation.baseline));assert.equal(hash(baselineBytes),evidence.preservation.sha256);const baseline=JSON.parse(baselineBytes);assert.equal(baseline.release,'0.10.0');
for(const asset of baseline.assets){assert.equal(hash(fs.readFileSync(path.join(dist,asset.file))),asset.sha256,'Earlier published asset preserved: '+asset.file);}
let relationshipLinks=0;
for(const r of records){
 assert(!canPublish(r));assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);assert.equal(r.reviewStatus,'draft');assert.equal(r.reference,'open3d-upper-limb');assert.equal(r.side,'right');assert.equal(r.license,'CC BY-SA 4.0');assert(r.sources.every(id=>sources.some(s=>s.id===id)));assert.equal(r.sourceConcept,undefined,'No invented ontology mapping');assert(catalogue.sourceObjects.includes(r.sourceName));
 const p=packets.find(p=>p.id===r.id);assert(p);assert.equal(p.sourceName,r.sourceName);assert.equal(p.sourceNode,r.sourceNode);assert.equal(p.sourceMesh,r.sourceMesh);assert.equal(hash(fs.readFileSync(path.join(dist,'sources/open3d-upper',p.compressedFile))),p.sha256);assert(p.primitive.extensions.KHR_draco_mesh_compression);
 for(const link of r.routeLinks){assert(['plexus','nerve'].includes(r.group));const target=records.find(x=>x.id===link.target);assert(target&&['plexus','nerve'].includes(target.group));assert.notEqual(target.id,r.id);assert(['usual_origin','selected_branch','usual_contribution','usual_contributor','usual_continuation','selected_continuation'].includes(link.relationship));assert(link.sources.every(id=>sources.some(s=>s.id===id)));relationshipLinks++;}
 if(r.group==='plexus'||r.group==='nerve')assert(r.routeNote);
 if(r.kind==='division group')assert(r.labelNote.includes('grouped'));
 if(r.kind==='plexus root')assert(r.labelNote.includes('anterior ramus'));
}
const get=id=>records.find(r=>r.id==='upper-'+id);
assert.equal(get('axillary').sourceName,'Axillary nerve - superior lateral br cutaneous nerve.r');assert.equal(get('axillary').kind,'nerve and branch');assert(get('axillary').labelNote.includes('one mesh'));
assert.equal(get('musculocutaneous').sourceName,'Musculocutaneus nerve.r');assert(get('musculocutaneous').labelNote.includes('spelling'));assert(get('lateral-antebrachial-cutaneous').routeLinks.some(l=>l.target==='upper-musculocutaneous'&&l.relationship==='usual_continuation'));
for(const id of ['axillary','radial'])assert(get(id).routeLinks.some(l=>l.target==='upper-posterior-cord'&&l.relationship==='usual_origin'));
assert(!get('axillary').routeLinks.some(l=>l.target==='upper-radial'),'Do not invent axillary origin from radial nerve');
for(const id of ['median-lateral-root','median-medial-root']){assert.equal(get(id).kind,'median-nerve root');assert(get(id).routeLinks.some(l=>l.target==='upper-median'&&l.relationship==='usual_contribution'));}
assert(!records.some(r=>/thoracodorsal/i.test(r.sourceName)),'No invented missing source object');
assert(matchesQuery(get('musculocutaneous'),'MCN'));assert(!matchesQuery(get('median'),'left median'));assert.deepEqual(get('biceps-long').relatedParts,['upper-biceps-short']);
let routeCases=0;
for(const view of VIEWS)for(let mask=0;mask<1<<GROUPS.length;mask++)for(const selected of [null,...records.map(r=>r.id)]){
 const s=normaliseUpper({view,groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:records.map(r=>r.id),selected},records);assert.deepEqual(parseUpper(encodeUpper(s),records),s);routeCases++;
 const r=records.find(r=>r.id===selected);if(r){assert(recordVisible(r,s));const hidden=hideRecord(s,r.id,records);assert.equal(hidden.selected,null);assert(!recordVisible(r,hidden));assert(!recordVisible(r,setGroup(s,r.group,false,records)));}
}
for(const view of VIEWS)assert.deepEqual(parseUpper('#view='+view,records),preset(view,records));
for(const id of ['open3d-femoral-nerve','shoulder-fma22655','bone-fma23130','<script>'])assert.equal(parseUpper('#structure='+encodeURIComponent(id),records).selected,null);
assert.deepEqual(parseUpper('#groups=&hidden=invalid',records).groups,[]);assert.equal(parseUpper('#view=invalid',records).view,'plexus');
const branches=preset('branches',records);assert.deepEqual(records.filter(r=>['plexus','nerve'].includes(r.group)&&recordVisible(r,branches)).map(r=>r.id).sort(),[...BRANCH_VIEW_IDS].sort());assert(MAJOR_IDS.every(id=>recordVisible(records.find(r=>r.id===id),branches)));
const deep=preset('deep-arm',records);assert(DEEP_HIDE.every(id=>!recordVisible(records.find(r=>r.id===id),deep)));assert(recordVisible(get('coracobrachialis'),deep));assert(recordVisible(get('brachialis'),deep));
const plexus=preset('plexus',records);assert(!recordVisible(get('clavicle'),plexus));assert(recordVisible(get('scapula'),plexus));assert(recordVisible(get('clavicle'),normaliseUpper({...plexus,selected:'upper-clavicle'},records)));
registerHooks({resolve(s,c,next){if(s==='three')return {url:pathToFileURL(path.join(dist,'vendor/build/three.module.js')).href,shortCircuit:true};if(s.startsWith('three/addons/'))return {url:pathToFileURL(path.join(dist,'vendor/examples/jsm',s.slice(13))).href,shortCircuit:true};return next(s,c);}});
const THREE=await import('three'),{GLTFLoader}=await import('three/addons/loaders/GLTFLoader.js'),{UpperViewer}=await import('../dist/upper-viewer.js');
const bytes=fs.readFileSync(path.join(dist,evidence.asset.file));assert.equal(hash(bytes),evidence.asset.sha256);assert.equal(bytes.length,evidence.asset.bytes);
const loaded=await new GLTFLoader().parseAsync(bytes.buffer.slice(bytes.byteOffset,bytes.byteOffset+bytes.byteLength),'');
const viewer=Object.create(UpperViewer.prototype);viewer.root=loaded.scene;viewer.meshes=[];viewer.mode='upper';viewer.selected=null;viewer.isolated=false;viewer.cutaway=false;viewer.requestRender=()=>{};viewer.reportOrientation=()=>{};let framed;viewer.fitBox=b=>framed=b.clone();
viewer.root.traverse(m=>{if(m.isMesh){m.material=m.material.clone();m.userData.atlasId=m.userData.structure_id;viewer.meshes.push(m);}});assert.equal(viewer.meshes.length,47);
// Match the base loader's single whole-scene recentering; relative source coordinates stay intact.
viewer.root.position.copy(new THREE.Box3().setFromObject(viewer.root).getCenter(new THREE.Vector3()).negate());viewer.root.updateMatrixWorld(true);
for(const m of viewer.meshes){
 const r=records.find(r=>r.id===m.userData.atlasId);assert(r);assert.equal(m.userData.source_object,r.sourceName);assert.equal(m.userData.tissue_group,r.group);assert.equal(m.userData.anatomy_kind,r.kind);
 const p=m.geometry.attributes.position,n=m.geometry.attributes.normal,index=m.geometry.index;assert.equal(p.count,r.vertices);assert.equal(n.count,r.vertices);assert(p.array.every(Number.isFinite));assert(n.array.every(Number.isFinite));assert.equal(index.count,r.triangles*3);assert(index.array.every(i=>i>=0&&i<r.vertices));
 for(const [a,h]of [[p,r.positionSHA256],[n,r.normalSHA256],[index,r.indexSHA256]])assert.equal(hash(Buffer.from(a.array.buffer,a.array.byteOffset,a.array.byteLength)),h);
}
let visibilityCases=0;
for(let mask=0;mask<1<<GROUPS.length;mask++){
 const s=normaliseUpper({groups:GROUPS.filter((g,i)=>mask&(1<<i)),hidden:[],selected:null},records);viewer.setView(s);for(const m of viewer.meshes){assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),s));visibilityCases++;}viewer.reset();for(const m of viewer.meshes)assert.equal(m.visible,recordVisible(records.find(r=>r.id===m.userData.atlasId),s));
}
const boxFor=fn=>{const b=new THREE.Box3();viewer.meshes.filter(fn).forEach(m=>b.expandByObject(m));return b;};
let frameCases=0;
for(const view of VIEWS){
 viewer.viewState=preset(view,records);viewer.frameStudy();assert(framed&&!framed.isEmpty());frameCases++;
 const expected=view==='all'?boxFor(()=>true):view==='plexus'?boxFor(m=>m.userData.tissue_group==='plexus'):view==='bones'?boxFor(m=>m.userData.tissue_group==='bone'):view==='branches'?boxFor(m=>BRANCH_VIEW_IDS.includes(m.userData.atlasId)):['muscles','deep-arm'].includes(view)?boxFor(m=>['plexus','muscle'].includes(m.userData.tissue_group)):boxFor(m=>['plexus','nerve'].includes(m.userData.tissue_group));assert(framed.equals(expected));
 viewer.frameStudy(true);assert(framed.equals(boxFor(()=>true)));frameCases++;
}
assert(boxFor(()=>true).getSize(new THREE.Vector3()).y>boxFor(m=>m.userData.tissue_group==='plexus').getSize(new THREE.Vector3()).y,'Fit all retains distal extents outside close-up');
viewer.camera=new THREE.PerspectiveCamera(32,1,.0001,4);viewer.controls={target:new THREE.Vector3()};viewer.pointer=new THREE.Vector2();viewer.raycaster=new THREE.Raycaster();viewer.renderer={domElement:{getBoundingClientRect:()=>({left:0,top:0,width:100,height:100})}};let hit=null;viewer.callbacks={onPick:id=>hit=id};let pickingCases=0;
for(const mesh of viewer.meshes){
 const id=mesh.userData.atlasId;viewer.setView(normaliseUpper({selected:id,groups:GROUPS,hidden:[],view:'nerves'},records));viewer.isolate(true);assert.deepEqual(viewer.meshes.filter(m=>m.visible),[mesh]);
 const p=mesh.geometry.attributes.position,idx=mesh.geometry.index;let center,normal;
 for(let o=0;o<idx.count;o+=3){const pts=[0,1,2].map(i=>new THREE.Vector3().fromBufferAttribute(p,idx.getX(o+i)));normal=pts[1].clone().sub(pts[0]).cross(pts[2].clone().sub(pts[0]));if(normal.length()>1e-10){normal.normalize();center=pts[0].clone().add(pts[1]).add(pts[2]).multiplyScalar(1/3);break;}}
 assert(center);mesh.localToWorld(center);viewer.camera.position.copy(center).addScaledVector(normal,.2);viewer.camera.lookAt(center);viewer.camera.updateMatrixWorld(true);viewer.root.updateMatrixWorld(true);hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,id);pickingCases++;
 viewer.setView(normaliseUpper({groups:[],hidden:[],selected:null},records));hit=null;viewer.pick({clientX:50,clientY:50});assert.equal(hit,null);pickingCases++;viewer.isolate(false);assert(viewer.meshes.every(m=>!m.visible));
}
for(const file of ['upper.js','upper-state.js','upper-viewer.js'])execFileSync(process.execPath,['--check',path.join(dist,file)]);
const html=fs.readFileSync(path.join(dist,'upper.html'),'utf8'),htmlIds=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(htmlIds).size,htmlIds.length);
for(const m of html.matchAll(/(?:src|href)="([^"$]+)"/g)){const f=m[1].split('#')[0];if(f&&!/^(https?:|data:)/.test(f))assert(fs.existsSync(path.join(dist,f)),f);}
assert.deepEqual([...html.matchAll(/data-preset="([^"]+)"/g)].map(m=>m[1]),VIEWS);
const result={status:'passed',release:'0.11.0',entries:47,neuralEntries:31,plexusObjects:13,nerveRootBranchContinuationObjects:18,priorAssetsPreserved:baseline.assets.length,relationshipLinks,routeCases,actualMeshVisibilityCases:visibilityCases,actualTrianglePickingCases:pickingCases,frameCases,verticesCompared:report.verticesCompared,normalsCompared:report.normalsCompared,trianglesCompared:report.trianglesCompared,assetBytes:bytes.length,assetSHA256:evidence.asset.sha256,medicalApproval:false,browserTested:false,limitations:['Source/data and real Three.js CPU checks only. No DOM, browser, canvas, WebGL or Mac/iPad acceptance.']};
fs.writeFileSync(path.join(dist,'data/upper-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
