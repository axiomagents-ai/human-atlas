import {tissueParts,tissueStages} from './salivary-tissue-content.js';
export function normaliseSalivaryTissue(input={}){const part=tissueParts.find(p=>p.id===input.part),stage=part?.stage||(tissueStages.some(s=>s.id===input.stage)?input.stage:'route');return {stage,part:part?.id||tissueParts.find(p=>p.stage===stage).id,level:input.level==='detail'?'detail':'plain'};}
export function parseSalivaryTissue(hash=''){return normaliseSalivaryTissue(Object.fromEntries(new URLSearchParams(hash.replace(/^#/,''))));}
export function encodeSalivaryTissue(s){return '#'+new URLSearchParams(normaliseSalivaryTissue(s));}
