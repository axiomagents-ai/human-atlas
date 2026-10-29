import {parseOral} from '../dist/oral-state.js';
import {parseEsophagus} from '../dist/esophagus-state.js';
import {parseSternum} from '../dist/sternum-state.js';
import {parseVagina} from '../dist/vagina-state.js';
import {parseUrethra} from '../dist/urethra-state.js';
import {parseProstate} from '../dist/prostate-state.js';
import {parseDeferens} from '../dist/deferens-state.js';
import {parseSeminal} from '../dist/seminal-state.js';
import {parseEpididymis} from '../dist/epididymis-state.js';
import {parseTestis} from '../dist/testis-state.js';
import {parseOvary} from '../dist/ovary-state.js';
import {parseUterus} from '../dist/uterus-state.js';
import {parseSpinal} from '../dist/spinal-state.js';
import {parseBrain} from '../dist/brain-state.js';
import {parsePituitary} from '../dist/pituitary-state.js';
import {parseAdrenal} from '../dist/adrenal-state.js';
import fs from 'node:fs';import path from 'node:path';import {fileURLToPath} from 'node:url';import assert from 'node:assert/strict';import {execFileSync} from 'node:child_process';
import {normaliseLearning,parseLearning,encodeLearning,normaliseProgress,evaluateQuestion} from '../dist/learning-state.js';import {normaliseReport,parseReport,correctionPacket} from '../dist/review-state.js';import {parseView} from '../dist/state.js';import {parsePath} from '../dist/pathway-data.js';import {parseBonePath} from '../dist/bone-tissue-data.js';import {parseThigh} from '../dist/thigh-state.js';import {parseLimb} from '../dist/limb-state.js';import {parseShoulder} from '../dist/shoulder-state.js';import {parseUpper} from '../dist/upper-state.js';import {parseJoints} from '../dist/joints-state.js';import {parseUrinary} from '../dist/urinary-state.js';import {parseMolecular} from '../dist/molecular-state.js';import {parseHeart} from '../dist/heart-state.js';import {parseLungs} from '../dist/lungs-state.js';import {parseLiver} from '../dist/liver-state.js';import {parseThyroid} from '../dist/thyroid-state.js';import {parseThymus} from '../dist/thymus-state.js';import {parseLymph} from '../dist/lymph-state.js';import {parseSpleen} from '../dist/spleen-state.js';import {parseBiliary} from '../dist/biliary-state.js';import {parseStomach} from '../dist/stomach-state.js';import {parseColon} from '../dist/colon-state.js';import {parseIntestine} from '../dist/intestine-state.js';import {parsePancreas} from '../dist/pancreas-state.js';
import {parseDentalTissue} from '../dist/dental-tissue-state.js';
import {parseSalivaryTissue} from '../dist/salivary-tissue-state.js';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..'),dist=path.join(root,'dist'),read=n=>JSON.parse(fs.readFileSync(path.join(dist,'data',n+'.json'),'utf8')),data=read('learning'),targets=read('review-targets'),catalogue=read('molecular-catalogue'),records=['structures','eye','lower-body','male-bones','knee'].flatMap(read),ids=new Set(records.map(r=>r.id));
let links=0,routeCases=0,answerCases=0,reportCases=0;const sourceIds=new Set(data.sources.map(s=>s.id));assert.equal(data.tours.length,39);assert.equal(data.questions.length,152);assert.equal(data.medicalApproval,false);assert.equal(data.browserTested,false);
function checkLink(href,expected,availability){const url=new URL(href,'https://atlas.invalid/');assert.equal(url.origin,'https://atlas.invalid');const file=url.pathname.slice(1);const localOnly=availability==='offline';const linkFile=localOnly?path.join(root,'offline/app',file):path.join(dist,file);assert(fs.existsSync(linkFile),file);const q=new URLSearchParams(url.hash.slice(1));let selected;
 if(['palate-study.html','larynx-study.html','trachea-study.html','main-bronchi-study.html','lobar-bronchi-study.html','segmental-bronchi-study.html'].includes(file)){assert(localOnly);const html=fs.readFileSync(linkFile,'utf8');selected=url.hash.slice(1);assert(html.includes('id="'+selected+'"'));}
 else if(file==='index.html'){if(q.get('path')==='vision')selected=parsePath(url.hash).part;else selected=parseView(url.hash,ids).selected;}
 else if(file==='dental-tissue.html')selected=parseDentalTissue(url.hash).part;
 else if(file==='dental.html')selected=q.get('structure');
 else if(file==='salivary-tissue.html')selected=parseSalivaryTissue(url.hash).part;
 else if(file==='salivary.html')selected=q.get('structure');
 else if(file==='bone.html')selected=parseBonePath(url.hash).part;
 else if(file==='urinary.html'){const parsed=parseUrinary(url.hash,read('urinary'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='heart.html'){const parsed=parseHeart(url.hash,read('heart'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='lungs.html'){const parsed=parseLungs(url.hash,read('lungs'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='liver.html'){const parsed=parseLiver(url.hash,read('liver'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='deferens.html'){const parsed=parseDeferens(url.hash,read('deferens'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='sternum.html'){selected=parseSternum(url.hash,read('sternum')).selected;}
 else if(file==='vagina.html'){const parsed=parseVagina(url.hash,read('vagina'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='urethra.html'){const parsed=parseUrethra(url.hash,read('urethra'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='prostate.html'){const parsed=parseProstate(url.hash,read('prostate'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='seminal.html'){const parsed=parseSeminal(url.hash,read('seminal'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='epididymis.html'){const parsed=parseEpididymis(url.hash,read('epididymis'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='testis.html'){const parsed=parseTestis(url.hash,read('testis'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='ovary.html'){const parsed=parseOvary(url.hash,read('ovary'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='uterus.html'){const parsed=parseUterus(url.hash,read('uterus'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='spinal.html'){const parsed=parseSpinal(url.hash,read('spinal'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='brain.html'){const parsed=parseBrain(url.hash,read('brain'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='pituitary.html'){const parsed=parsePituitary(url.hash,read('pituitary'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='adrenal.html'){const parsed=parseAdrenal(url.hash,read('adrenal'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='thyroid.html'){const parsed=parseThyroid(url.hash);selected=q.has('part')?parsed.part:null;}
 else if(file==='thymus.html'){const parsed=parseThymus(url.hash,read('thymus'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='lymph.html'){const parsed=parseLymph(url.hash,read('lymph'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='spleen.html'){const parsed=parseSpleen(url.hash,read('spleen'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='biliary.html'){const parsed=parseBiliary(url.hash,read('biliary'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='oral.html'){const parsed=parseOral(url.hash,read('oral'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='esophagus.html'){const parsed=parseEsophagus(url.hash,read('esophagus'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='stomach.html'){const parsed=parseStomach(url.hash,read('stomach'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='colon.html'){const parsed=parseColon(url.hash,read('colon'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='intestine.html'){const parsed=parseIntestine(url.hash,read('intestine'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='pancreas.html'){const parsed=parsePancreas(url.hash,read('pancreas'));selected=q.has('part')?parsed.part:parsed.selected;}
 else if(file==='molecular.html')selected=parseMolecular(url.hash,catalogue).focus;
 else if(file==='learn.html')selected=parseLearning(url.hash,data).question;
 else{const parsers={'thigh.html':parseThigh,'limb.html':parseLimb,'shoulder.html':parseShoulder,'upper.html':parseUpper,'joints.html':parseJoints};const parser=parsers[file];assert(parser,file);selected=parser(url.hash,read(file.replace('.html',''))).selected;}
 const requested=expected||q.get('structure')||q.get('focus')||q.get('part');if(requested)assert.equal(selected,requested,href);links++;
}
for(const tour of data.tours){assert.equal(new Set(tour.steps.map(s=>s.id)).size,tour.steps.length);for(const step of tour.steps){assert(step.task.length>20);checkLink(step.href,undefined,step.availability);for(const mode of ['tour','practice'])for(const question of data.questions){const s=normaliseLearning({mode,tour:tour.id,step:step.id,question:question.id},data);assert.deepEqual(parseLearning(encodeLearning(s),data),s);routeCases++;}}}
for(const q of data.questions){assert.equal(q.reviewStatus,'draft');assert.equal(q.expertReviewer,null);assert.equal(q.expertReviewedAt,null);assert.equal(q.options.length,4);assert.equal(new Set(q.options.map(o=>o.id)).size,4);assert.equal(q.options.filter(o=>o.id===q.answer).length,1);assert(q.sources.length&&q.sources.every(s=>sourceIds.has(s)));assert(q.explanation.length>35);checkLink(q.href,undefined,q.availability);for(const option of q.options){assert.equal(evaluateQuestion(data,q.id,option.id).correct,option.id===q.answer);answerCases++;}assert.equal(evaluateQuestion(data,q.id,'unknown'),null);}
assert.equal(evaluateQuestion(data,'unknown','0'),null);assert.equal(parseLearning('#tour=unknown&step=bad&question=bad',data).tour,data.tours[0].id);
const validKey=data.tours[0].id+'/'+data.tours[0].steps[0].id;assert.deepEqual(normaliseProgress({version:'old',completed:[validKey],answers:{ureter:'0'}},data),{version:data.version,completed:[],answers:{}});const normal=normaliseProgress({version:data.version,completed:[validKey,validKey,'unknown'],answers:{ureter:'0',collecting:'bad',unknown:'0'}},data);assert.deepEqual(normal.completed,[validKey]);assert.deepEqual(normal.answers,{ureter:'0'});
for(const m of targets.modules){assert.equal(new Set(m.targets.map(t=>t.id)).size,m.targets.length);for(const t of m.targets){checkLink(t.href,t.id,t.availability);assert.deepEqual(normaliseReport({module:m.id,structure:t.id},targets),{module:m.id,structure:t.id});assert.deepEqual(parseReport('#'+new URLSearchParams({module:m.id,structure:t.id}),targets),{module:m.id,structure:t.id});const result=correctionPacket({module:m.id,structure:t.id,severity:'uncertain',description:'Please inspect this source object.\nA reproducible question.',evidence:'Reference and section are recorded.'},targets,{createdAt:'2026-10-21T00:00:00.000Z',siteOrigin:'https://atlas.invalid',release:'0.57.0'});assert(result.ok);const packet=JSON.parse(JSON.stringify(result.packet));assert.equal(packet.context.structureId,t.id);assert.equal(packet.context.href,t.href);assert.equal(packet.submitted,false);assert.equal(packet.expertApproval,false);assert.equal(packet.reviewState,'reported_locally');reportCases++;}
 assert.equal(normaliseReport({module:m.id,structure:'unknown'},targets).structure,null);assert.equal(correctionPacket({module:m.id,description:'Too short'},targets,{}).ok,false);assert.equal(correctionPacket({module:m.id,description:'x'.repeat(4001)},targets,{}).ok,false);
}
const invalid=correctionPacket({module:'unknown',structure:'https://example.com/attack',severity:'approved',description:'Literal <script> text remains a report, never markup.'},targets,{createdAt:'2026-10-21T00:00:00.000Z',siteOrigin:'https://atlas.invalid',release:'0.57.0'});assert(invalid.ok);assert.equal(invalid.packet.context.structureId,null);assert.equal(invalid.packet.reportedSeverity,'uncertain');assert(invalid.packet.description.includes('<script>'));
for(const file of ['learning.js','learning-state.js','review.js','review-state.js'])execFileSync(process.execPath,['--check',path.join(dist,file)]);
for(const file of ['learn.html','review.html']){const html=fs.readFileSync(path.join(dist,file),'utf8'),ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(m=>m[1]);assert.equal(new Set(ids).size,ids.length);for(const m of html.matchAll(/(?:src|href)="([^"$]+)"/g)){const f=m[1].split('#')[0];if(f&&!/^(https?:|data:)/.test(f))assert(fs.existsSync(path.join(dist,f)),f);}}
const result={status:'passed',release:'0.57.0',guidedTours:data.tours.length,guidedSteps:data.tours.reduce((n,t)=>n+t.steps.length,0),draftQuestions:data.questions.length,knownStudyLinks:links,routeCases,answerCases,correctionContexts:reportCases,unknownVersionClearsOldProgress:true,appendOnly042ProgressPreserved:true,submittedReports:0,medicalApproval:false,browserTested:false,limitations:['Route/data/grading/export-schema checks only. No DOM, browser download/clipboard/storage, accessibility, learner or independent educational/scientific acceptance.']};fs.writeFileSync(path.join(dist,'data/learning-review-check.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify(result,null,2));
