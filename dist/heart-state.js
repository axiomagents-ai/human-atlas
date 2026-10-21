import {heartStages,heartRoute} from './heart-content.js';
export const REFERENCES=['female','male'];
export const GROUPS=['chamber','septum','valve','papillary'];
export const LABELS={chamber:'Chamber surfaces',septum:'Interventricular septum',valve:'Valve objects',papillary:'Papillary muscle/head surfaces'};
export const COLOURS={chamber:0xb67769,septum:0xbf9675,valve:0xd4bc88,papillary:0x96738a};
export const VIEWS=['chambers','valves','septum','all'];
export function normaliseHeart(input={},records){
 const chosen=records.find(r=>r.id===input.selected),reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'female');
 const groups=Array.isArray(input.groups)?input.groups:GROUPS,hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 return {reference,stage:heartStages.some(s=>s.id===input.stage)?input.stage:'anatomy',view:VIEWS.includes(input.view)?input.view:'chambers',selected:chosen?.id||null,groups:GROUPS.filter(g=>groups.includes(g)||chosen?.group===g),hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:heartRoute.some(p=>p.id===input.part)?input.part:heartRoute[0].id,level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){
 const groups=view==='valves'?['valve','papillary']:view==='septum'?['septum']:view==='all'?GROUPS:['chamber'];
 return normaliseHeart({view,reference,groups,hidden:[],stage:'anatomy'},records);
}
export function parseHeart(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure')),base=preset(q.get('view'),r?.reference||q.get('reference'),records);
 const s=normaliseHeart({...base,stage:q.get('stage'),selected:q.get('structure'),part:q.get('part'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
 return s.selected&&!q.has('groups')&&!q.has('hidden')?selectHeart(s,s.selected,records):s;
}
export function encodeHeart(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectHeart(s,id,records){
 const r=records.find(r=>r.id===id);if(!r)return s;
 const hidden=new Set(s.reference===r.reference?s.hidden:[]);if(r.group!=='chamber')for(const o of records.filter(o=>o.reference===r.reference&&o.group==='chamber'))hidden.add(o.id);hidden.delete(id);
 return normaliseHeart({...s,selected:id,hidden:[...hidden]},records);
}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference))return s;
 const old=records.find(r=>r.id===s.selected),matches=old&&!old.identityUncertain&&!old.labelConflict?records.filter(r=>r.reference===reference&&r.role===old.role&&!r.identityUncertain&&!r.labelConflict):[];
 const base=preset(s.view,reference,records),next=normaliseHeart({...base,groups:s.groups,stage:s.stage,part:s.part,level:s.level,selected:matches.length===1?matches[0].id:null},records);
 return next.selected?selectHeart(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseHeart({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g))},records);}
export function hideRecord(s,id,records){return normaliseHeart({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
