import {oralStages,oralParts} from './oral-content.js';
export const REFERENCES=['female'],VIEWS=['front','back'];
export function normaliseOral(input={},records=[]){const stage=oralStages.some(s=>s.id===input.stage)?input.stage:'anatomy',part=oralParts.find(p=>p.id===input.part&&(stage==='anatomy'||p.stage===stage))||oralParts.find(p=>p.stage===stage)||oralParts[0];return {reference:'female',stage,view:VIEWS.includes(input.view)?input.view:'front',selected:records.some(r=>r.id===input.selected)?input.selected:null,part:part.id,level:input.level==='detail'?'detail':'plain'};}
export const parseOral=(hash='',records=[])=>normaliseOral({...Object.fromEntries(new URLSearchParams(hash.replace(/^#/,''))),selected:new URLSearchParams(hash.replace(/^#/,'' )).get('structure')},records);
export function encodeOral(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export function projectionFor(s,projections){return projections.find(p=>p.sourceId===s.selected&&p.view===s.view)||null;}
