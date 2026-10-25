import {prostateStages,prostateParts} from './prostate-content.js';
export const REFERENCES=['male'];
export const GROUPS=['zones','ends','ducts','landmarks','unidentified'];
export const LABELS={zones:'Source zones and stroma',ends:'Source apex and base',ducts:'Identified source duct',landmarks:'Utricle and verumontanum',unidentified:'Unidentified source object'};
export const COLOURS={zones:0xd4bbab,ends:0xc8b89b,ducts:0xbacbb2,landmarks:0xc5b8cc,unidentified:0xd2bd87};
export const VIEWS=['regions','zones','ends','ducts','landmarks','unidentified'];
const viewGroups={regions:['zones','ends','ducts','landmarks'],zones:['zones'],ends:['ends'],ducts:['ducts'],landmarks:['landmarks'],unidentified:['unidentified']};
export function normaliseProstate(input={},records){
 const chosen=records.find(r=>r.id===input.selected);
 const reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'male');
 const groups=GROUPS.filter(g=>(Array.isArray(input.groups)?input.groups:viewGroups.regions).includes(g)||chosen?.group===g);
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 return {reference,stage:prostateStages.some(s=>s.id===input.stage)?input.stage:'anatomy',view:VIEWS.includes(input.view)?input.view:'regions',selected:chosen?.id||null,groups,hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:prostateParts.some(p=>p.id===input.part)?input.part:prostateParts[0].id,level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){return normaliseProstate({view,reference,groups:viewGroups[view]||viewGroups.regions,hidden:[],stage:'anatomy'},records);}
export function parseProstate(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure')),base=preset(q.get('view'),r?.reference||q.get('reference'),records);
 const s=normaliseProstate({...base,stage:q.get('stage'),selected:q.get('structure'),part:q.get('part'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
 return s.selected&&!q.has('groups')&&!q.has('hidden')?selectProstate(s,s.selected,records):s;
}
export function encodeProstate(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectProstate(s,id,records){const r=records.find(r=>r.id===id);return r?normaliseProstate({...s,selected:id,hidden:s.reference===r.reference?s.hidden:[]},records):s;}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference)||reference===s.reference)return s;const old=records.find(r=>r.id===s.selected);
 const matches=old&&!old.identityUncertain?records.filter(r=>r.reference===reference&&r.group===old.group&&r.sourceConcept===old.sourceConcept&&r.sourceSide===old.sourceSide&&!r.identityUncertain):[];
 const next=normaliseProstate({...preset(s.view,reference,records),groups:s.groups,stage:s.stage,part:s.part,level:s.level,selected:matches.length===1?matches[0].id:null},records);
 return next.selected?selectProstate(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseProstate({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g)),hidden:on?s.hidden.filter(id=>records.find(r=>r.id===id)?.group!==group):s.hidden},records);}
export function hideRecord(s,id,records){return normaliseProstate({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
