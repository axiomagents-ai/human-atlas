import {esophagusStages,esophagusParts} from './esophagus-content.js';
export const REFERENCES=['male'];
export const GROUPS=['region'];
export const LABELS={region:'Upper-GI organ surfaces'};
export const COLOURS={region:0xc8a27c};
export const VIEWS=['regions'];
const viewGroups={regions:['region']};
export function normaliseEsophagus(input={},records){
 const chosen=records.find(r=>r.id===input.selected);
 const reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'male');
 const groups=GROUPS.filter(g=>(Array.isArray(input.groups)?input.groups:viewGroups.regions).includes(g)||chosen?.group===g);
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 return {reference,stage:esophagusStages.some(s=>s.id===input.stage)?input.stage:'anatomy',view:VIEWS.includes(input.view)?input.view:'regions',selected:chosen?.id||null,groups,hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:esophagusParts.some(p=>p.id===input.part&&(input.stage==='anatomy'||p.stage===(input.stage||'wall')))?input.part:(esophagusParts.find(p=>p.stage===input.stage)||esophagusParts[0]).id,level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){return normaliseEsophagus({view,reference,groups:viewGroups[view]||viewGroups.regions,hidden:[],stage:'anatomy'},records);}
export function parseEsophagus(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure')),base=preset(q.get('view'),r?.reference||q.get('reference'),records);
 const s=normaliseEsophagus({...base,stage:q.get('stage'),selected:q.get('structure'),part:q.get('part'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
 return s.selected&&!q.has('groups')&&!q.has('hidden')?selectEsophagus(s,s.selected,records):s;
}
export function encodeEsophagus(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectEsophagus(s,id,records){const r=records.find(r=>r.id===id);return r?normaliseEsophagus({...s,selected:id,hidden:s.reference===r.reference?s.hidden:[]},records):s;}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference))return s;const old=records.find(r=>r.id===s.selected);
 const matches=old&&!old.identityUncertain?records.filter(r=>r.reference===reference&&r.group===old.group&&r.sourceConcept===old.sourceConcept&&!r.identityUncertain):[];
 const next=normaliseEsophagus({...preset(s.view,reference,records),groups:s.groups,stage:s.stage,part:s.part,level:s.level,selected:matches.length===1?matches[0].id:null},records);
 return next.selected?selectEsophagus(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseEsophagus({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g)),hidden:on?s.hidden.filter(id=>records.find(r=>r.id===id)?.group!==group):s.hidden},records);}
export function hideRecord(s,id,records){return normaliseEsophagus({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}

export function fallbackProjection(s,records){const visible=records.filter(r=>recordVisible(r,s));return visible.length===2?'both':visible.length===1?(visible[0].sourceConcept==='FMA7131'?'esophagus':'stomach'):null;}
