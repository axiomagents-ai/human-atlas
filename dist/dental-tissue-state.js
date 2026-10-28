import {tissueParts,tissueStages} from './dental-tissue-content.js';
export function normaliseDentalTissue(input={}){const part=tissueParts.find(p=>p.id===input.part),stage=part?.stage||(tissueStages.some(s=>s.id===input.stage)?input.stage:'tooth');return {stage,part:part?.id||tissueParts.find(p=>p.stage===stage).id,level:input.level==='detail'?'detail':'plain'};}
export function parseDentalTissue(hash=''){return normaliseDentalTissue(Object.fromEntries(new URLSearchParams(hash.replace(/^#/,''))));}
export function encodeDentalTissue(s){return '#'+new URLSearchParams(normaliseDentalTissue(s));}
