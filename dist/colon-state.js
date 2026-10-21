import {colonStages,colonicParts} from './colon-content.js';
export const REFERENCES=['female','male'];
export const GROUPS=['region'];
export const LABELS={region:'Colonic source surfaces'};
export const COLOURS={region:0xc8a27c};
export const VIEWS=['regions','flexures'];
export const OVERLAPS=[['co-male-1','co-male-3'],['co-male-7','co-male-3'],['co-male-2','co-male-6'],['co-male-7','co-male-6']];
const viewGroups={regions:['region'],flexures:['region']};
export function normaliseColon(input={},records){
 const chosen=records.find(r=>r.id===input.selected);
 const reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'female');
 const groups=GROUPS.filter(g=>(Array.isArray(input.groups)?input.groups:viewGroups.regions).includes(g)||chosen?.group===g);
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 // Exact male overlap pairs are display alternatives, never deleted or repaired.
 for(const [region,flexure] of OVERLAPS)if(!hidden.has(region)&&!hidden.has(flexure))hidden.add(chosen?.id===flexure?region:flexure);
 return {reference,stage:colonStages.some(s=>s.id===input.stage)?input.stage:'anatomy',view:VIEWS.includes(input.view)?input.view:'regions',selected:chosen?.id||null,groups,hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:colonicParts.some(p=>p.id===input.part)?input.part:colonicParts[0].id,level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){return normaliseColon({view,reference,groups:viewGroups[view]||viewGroups.regions,hidden:view==='flexures'?records.filter(r=>r.reference===reference&&!r.sourceName.includes('flexure')).map(r=>r.id):[],stage:'anatomy'},records);}
export function parseColon(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure')),base=preset(q.get('view'),r?.reference||q.get('reference'),records);
 const s=normaliseColon({...base,stage:q.get('stage'),selected:q.get('structure'),part:q.get('part'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
 return s.selected&&!q.has('groups')&&!q.has('hidden')?selectColon(s,s.selected,records):s;
}
export function encodeColon(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectColon(s,id,records){const r=records.find(r=>r.id===id);return r?normaliseColon({...s,selected:id,hidden:s.reference===r.reference?s.hidden:[]},records):s;}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference))return s;const old=records.find(r=>r.id===s.selected);
 const matches=old&&!old.identityUncertain?records.filter(r=>r.reference===reference&&r.group===old.group&&r.sourceConcept===old.sourceConcept&&!r.identityUncertain):[];
 const next=normaliseColon({...preset(s.view,reference,records),groups:s.groups,stage:s.stage,part:s.part,level:s.level,selected:matches.length===1?matches[0].id:null},records);
 return next.selected?selectColon(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseColon({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g)),hidden:on?s.hidden.filter(id=>records.find(r=>r.id===id)?.group!==group):s.hidden},records);}
export function hideRecord(s,id,records){return normaliseColon({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
