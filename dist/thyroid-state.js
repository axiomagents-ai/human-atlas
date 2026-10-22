import {thyroidStages,thyroidParts} from './thyroid-content.js';
export function normaliseThyroid(input={}){return {stage:thyroidStages.some(s=>s.id===input.stage)?input.stage:'micro',part:thyroidParts.some(p=>p.id===input.part)?input.part:thyroidParts[0].id,level:input.level==='detail'?'detail':'plain'};}
export function parseThyroid(hash=''){const q=new URLSearchParams(hash.replace(/^#/,''));return normaliseThyroid({stage:q.get('stage'),part:q.get('part'),level:q.get('level')});}
export function encodeThyroid(s){return '#'+new URLSearchParams(normaliseThyroid(s));}
