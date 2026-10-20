// Content, scientific-asset and route integrity. No browser/device acceptance.
import fs from 'node:fs';import path from 'node:path';import assert from 'node:assert/strict';import crypto from 'node:crypto';import {fileURLToPath} from 'node:url';import {execFileSync} from 'node:child_process';
import {boneStages,boneParts,boneItems,boneOrigins,normaliseBonePath,parseBonePath,encodeBonePath,bonePathHref} from '../dist/bone-tissue-data.js';
import {boneDrawing} from '../dist/bone-tissue-visuals.js';
import {parseView,canPublish} from '../dist/state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist');
const read=f=>JSON.parse(fs.readFileSync(path.join(dist,'data',f+'.json'),'utf8')),hash=b=>crypto.createHash('sha256').update(b).digest('hex');
const evidence=read('bone-tissue-evidence'),assets=read('bone-tissue-assets'),sources=read('sources');
const existing=['structures','eye','lower-body','male-bones','knee','thigh','limb'].flatMap(f=>read(f));
const sourceIds=new Set(sources.map(s=>s.id)),allIds=new Set([...existing,...boneParts].map(r=>r.id));
assert.equal(sourceIds.size,sources.length);assert.equal(allIds.size,existing.length+boneParts.length);
assert.deepEqual(Object.fromEntries(boneStages.map(s=>[s.id,boneItems(s.id).length])),{shaft:4,osteon:6,cell:5,evidence:0});
assert.equal(evidence.reviewStatus,'draft');assert.equal(evidence.medicalApproval,false);assert.equal(evidence.expertReviewer,null);assert.equal(evidence.browserTested,false);
for(const part of boneParts){
  assert(!canPublish(part));assert.equal(part.expertReviewer,null);assert.equal(part.expertReviewedAt,null);assert.equal(part.representation,'schematic');
  assert(part.sources.length&&part.sources.every(id=>sourceIds.has(id)));if(part.next)assert(boneStages.some(s=>s.id===part.next));
}
let routeCases=0,returnCases=0,drawingTargets=0;
for(const origin of Object.keys(boneOrigins))for(const stage of boneStages)for(const level of ['plain','detail'])for(const figure of ['cortex','network'])for(const part of [null,...boneParts.map(p=>p.id)]){
  const state=normaliseBonePath({origin,stage:stage.id,level,figure,part});
  assert.deepEqual(parseBonePath(encodeBonePath(state)),state,'Every valid or cross-stage selection has a canonical, reversible URL');routeCases++;
  assert(boneItems(stage.id).some(r=>r.id===state.part)||state.part===null);
}
assert.equal(parseBonePath('#origin=https://evil.test&stage=cell&part=bt-cortex&level=bad').origin,'body-male-right');
assert.equal(parseBonePath('#stage=shaft&part=%3Cscript%3E&figure=network').part,'bt-cortex');
assert.equal(parseBonePath('#stage=cell&part=bt-lacunae').part,'bt-cell-body','An osteon-wide space label is not silently reused as a cell compartment');
for(const [key,origin]of Object.entries(boneOrigins)){
  const u=new URL(origin.href,'https://atlas.example/');assert.equal(u.origin,'https://atlas.example');assert.equal(u.pathname,'/index.html');
  const state=parseView(u.hash,allIds),record=existing.find(r=>r.id===state.selected);assert(record);assert.equal(record.name.toLowerCase(),(key.endsWith('right')?'right':'left')+' femur');
  if(key.startsWith('lower'))assert.equal(state.scene,'lower-body');else if(key.startsWith('bone-'))assert.equal(state.scene,'bones');else assert.equal(state.scene,'body');
  assert.equal(state.body,key.startsWith('lower')?'female':'male');
  assert.equal(parseBonePath(new URL(bonePathHref(key),'https://atlas.example/').hash).origin,key);returnCases++;
}
for(const stage of boneStages.filter(s=>s.id!=='evidence')){
  const svg=boneDrawing(stage.id,boneItems(stage.id)[0].id);
  const targets=[...svg.matchAll(/data-part="([^"]+)"/g)].map(m=>m[1]);
  assert.deepEqual(new Set(targets),new Set(boneItems(stage.id).map(p=>p.id)));assert.equal(targets.length,new Set(targets).size);
  assert(!/NaN|Infinity|undefined/.test(svg));assert(svg.includes('not to scale'));drawingTargets+=targets.length;
  // XML parsing independently catches malformed SVG entities, grouping or attributes.
  execFileSync('python',['-c','import sys,xml.etree.ElementTree as E; E.fromstring(sys.stdin.read())'],{input:svg});
}
assert.equal(assets.length,2);assert.equal(evidence.figures.length,2);
for(const asset of assets){
  const bytes=fs.readFileSync(path.join(dist,asset.file));assert.equal(hash(bytes),asset.sha256);assert.equal(bytes.length,asset.bytes);assert.equal(asset.originalUnchanged,true);assert.equal(asset.license,'CC BY 4.0');assert(sourceIds.has(asset.source));
  const figure=evidence.figures.find(f=>f.file===asset.file);assert(figure&&figure.source===asset.source);assert.equal(figure.width,asset.width);assert.equal(figure.height,asset.height);
  const size=JSON.parse(execFileSync('python',['-c','from PIL import Image;import sys,json;im=Image.open(sys.argv[1]);im.verify();im=Image.open(sys.argv[1]);print(json.dumps(im.size))',path.join(dist,asset.file)],{encoding:'utf8'}));assert.deepEqual(size,[asset.width,asset.height]);
}
assert.equal(evidence.figures.find(f=>f.id==='cortex').source,'genthial2017');
assert.equal(evidence.figures.find(f=>f.id==='network').source,'yu2020');
for(const file of ['bone-tissue.js','bone-tissue-data.js','bone-tissue-visuals.js'])execFileSync(process.execPath,['--check',path.join(dist,file)]);
const html=fs.readFileSync(path.join(dist,'bone.html'),'utf8'),ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(ids).size,ids.length);
const routes=new Set();
for(const file of ['bone.html','bone-tissue.js'])for(const m of fs.readFileSync(path.join(dist,file),'utf8').matchAll(/(?:src|href)="([^"$]+)"/g)){
  const p=m[1].split('#')[0];if(p&&!/^(https?:|data:)/.test(p))routes.add(p);
}
// The check record is generated below and is intentionally linked in the page.
for(const route of routes)if(route!=='data/bone-tissue-check.json')assert(fs.existsSync(path.join(dist,route)),route);
const pkg=JSON.parse(fs.readFileSync(path.join(root,'package.json'),'utf8'));
const result={status:'passed',release:pkg.version,contentRecords:boneParts.length,schematicStages:3,drawingTargets,sourceFigures:2,imageBytes:assets.reduce((n,a)=>n+a.bytes,0),routeCases,referenceReturnCases:returnCases,sourceFileChecksums:assets.map(a=>({file:a.file,sha256:a.sha256})),medicalApproval:false,browserTested:false,limitations:['Content/route/asset and SVG/XML checks only. No DOM, browser layout, keyboard/touch, screen-reader or Mac/iPad performance acceptance.','Independent scientific approval remains open.']};
fs.writeFileSync(path.join(dist,'data/bone-tissue-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
