import fs from 'node:fs';
import path from 'node:path';
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { parseView, encodeView, matchesQuery, canPublish } from '../dist/state.js';
import { KNEE_TISSUES, DEFAULT_KNEE_TISSUES, normaliseKneeSelection, setKneeTissue, kneeMeshVisible } from '../dist/knee.js';
import { normaliseBodyView, switchReference } from '../dist/coverage.js';
import { normaliseLowerSelection } from '../dist/lower-body.js';
import { normaliseBonesSelection } from '../dist/male-bones.js';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const read=p=>fs.readFileSync(path.join(root,'dist',p));
const json=p=>JSON.parse(read(p));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
const knee=json('data/knee.json'),evidence=json('data/knee-evidence.json'),sourceCheck=json('data/knee-source-check.json');
const body=json('data/structures.json'),bones=json('data/male-bones.json'),lower=json('data/lower-body.json');
const sources=json('data/sources.json');
const ids=new Set([...knee,...body,...bones,...lower].map(r=>r.id));
assert.equal(knee.length,8);assert.equal(evidence.retainedMeshObjects,8);assert.equal(evidence.sourceMeshObjects,20);
assert.equal(evidence.withheldAnnotations.length,12);
assert.deepEqual(evidence.counts,{bone:4,cartilage:1,meniscus:1,attachment:2});
assert.equal(evidence.medicalApproval,false);assert.equal(evidence.expertReviewer,null);
assert.equal(sourceCheck.status,'passed');assert.equal(sourceCheck.assetSHA256,sha(read('assets/female-knee.glb')));
assert.equal(sourceCheck.sourceSHA256,sha(read('sources/hra-knee/VH_F_Knee_L.glb')));
assert.equal(sourceCheck.verticesCompared,knee.reduce((n,r)=>n+r.vertices,0));
assert.equal(sourceCheck.trianglesCompared,knee.reduce((n,r)=>n+r.triangles,0));
assert.equal(sourceCheck.browserTested,false);assert.equal(sourceCheck.medicalApproval,false);
for(const input of evidence.inputs){assert.equal(read(input.file).length,input.bytes);assert.equal(sha(read(input.file)),input.sha256);}
const sourceIds=new Set(sources.map(s=>s.id));
for(const r of knee){
  assert.equal(r.body,'female');assert.equal(r.side,'left');assert.equal(r.reviewStatus,'draft');
  assert.equal(r.expertReviewer,null);assert.equal(r.expertReviewedAt,null);assert(!canPublish(r));
  assert(KNEE_TISSUES.includes(r.tissue));r.sources.forEach(s=>assert(sourceIds.has(s)));
  if(r.tissue==='attachment'){
    assert.equal(r.sourceConcept,null);assert.equal(r.sourceMetadata.ontologyid,'-');
    assert(r.coverage.includes('absent'));assert(r.representation.includes('not a ligament'));
  }
  // All tissue subsets and selections round-trip, including explicit all-hidden.
  for(let mask=0;mask<16;mask++){
    const tissues=KNEE_TISSUES.filter((t,i)=>mask&(1<<i));
    const state=normaliseKneeSelection({scene:'knee',selected:r.id,tissues},knee);
    const encoded=encodeView(state),parsed=normaliseKneeSelection(parseView(encoded,ids),knee);
    assert.deepEqual(parsed,state);
    assert(state.tissues.includes(r.tissue),'A selected entry reveals its group');
    assert(kneeMeshVisible(r.tissue,state.tissues));
    const hidden=setKneeTissue(state,r.tissue,false,knee);
    assert.equal(hidden.selected,null,'Hiding the selected group clears the selection');
    assert(!kneeMeshVisible(r.tissue,hidden.tissues),'Hidden tissues cannot pass the renderer visibility predicate');
    assert.deepEqual(normaliseKneeSelection(parseView(encodeView(hidden),ids),knee),hidden);
    for(const tissue of KNEE_TISSUES.filter(t=>t!==r.tissue))assert.equal(setKneeTissue(state,tissue,false,knee).selected,r.id);
  }
  assert.equal(switchReference({scene:'knee',body:'female',layer:'skeleton',selected:r.id},'male',body).selected,null);
  assert.equal(normaliseBodyView({scene:'body',body:'female',layer:'skeleton',selected:r.id},body).selected,null);
  assert.equal(normaliseLowerSelection({scene:'lower-body',selected:r.id},lower).selected,null);
  assert.equal(normaliseBonesSelection({scene:'bones',selected:r.id},bones).selected,null);
}
assert.deepEqual(normaliseKneeSelection(parseView('#scene=knee&body=male&layer=skin&structure=atlas&landmark=RFmGT&group=left-hand&tissues=%3Cscript%3E,bone,bone',ids),knee),
  {body:'female',layer:'skeleton',scene:'knee',selected:null,tissues:['bone']});
assert.deepEqual(normaliseKneeSelection({scene:'knee',selected:null},knee).tissues,DEFAULT_KNEE_TISSUES);
assert.deepEqual(normaliseKneeSelection(parseView('#scene=knee&tissues=',ids),knee).tissues,[]);
assert(matchesQuery(knee.find(r=>r.id==='knee-anterior-cruciate-enthesis'),'ACL attachment'));
assert(!matchesQuery(knee.find(r=>r.id==='knee-anterior-cruciate-enthesis'),'right ACL'));

const bytes=read('assets/female-knee.glb'),length=bytes.readUInt32LE(12),start=28+length;
const glb=JSON.parse(bytes.toString('utf8',20,20+length));
for(const r of knee){
  const node=glb.nodes.find(n=>n.name===r.id);assert(node);
  assert(!['matrix','scale','rotation','translation'].some(k=>k in node));
  assert.equal(node.extras.tissue,r.tissue);
  const p=glb.meshes[node.mesh].primitives[0];
  for(const [index,width,expected,count] of [[p.attributes.POSITION,12,r.positionSHA256,r.vertices],
    [p.attributes.NORMAL,12,r.normalSHA256,r.vertices],[p.indices,4,r.indexSHA256,r.triangles*3]]){
    const a=glb.accessors[index],v=glb.bufferViews[a.bufferView];assert(!v.byteStride);assert.equal(a.count,count);
    const offset=start+(v.byteOffset||0)+(a.byteOffset||0);
    assert.equal(sha(bytes.subarray(offset,offset+a.count*width)),expected);
  }
  const a=glb.accessors[p.attributes.POSITION],v=glb.bufferViews[a.bufferView];
  const min=[Infinity,Infinity,Infinity],max=[-Infinity,-Infinity,-Infinity];
  for(let i=0;i<a.count;i++)for(let axis=0;axis<3;axis++){
    const value=bytes.readFloatLE(start+(v.byteOffset||0)+i*12+axis*4);assert(Number.isFinite(value));
    min[axis]=Math.min(min[axis],value);max[axis]=Math.max(max[axis],value);
  }
  assert.deepEqual([min,max],r.bounds);assert.deepEqual(a.min,min);assert.deepEqual(a.max,max);
}
console.log('Knee checks passed: exact payloads/bounds, 8 draft packets, 128 selection/subset routes, group hiding/reveal, all-hidden and cross-scene rejection. Not browser QA or medical approval.');
