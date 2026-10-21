import {liverStages,hepaticParts} from './liver-content.js';
export const REFERENCES=['female','male'];
export const GROUPS=['envelope','segment','lobe','patch','ligament'];
export const LABELS={envelope:'Capsule surface',segment:'Segment surfaces · identities missing',lobe:'Caudate & quadrate surfaces',patch:'Surface regions & impressions',ligament:'Liver-associated ligaments'};
export const COLOURS={envelope:0xb47f70,segment:0xc8a27c,lobe:0xab8d9a,patch:0x8eaaa1,ligament:0xc5ba96};
export const VIEWS=['capsule','segments','regions','ligaments'];
const viewGroups={capsule:['envelope','ligament'],segments:['segment'],regions:['patch'],ligaments:['ligament']};
export function normaliseLiver(input={},records){
 const chosen=records.find(r=>r.id===input.selected);
 const reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'female');
 const groups=GROUPS.filter(g=>(Array.isArray(input.groups)?input.groups:viewGroups.capsule).includes(g)||chosen?.group===g);
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 // The exact male porta subset and its containing bare-area mesh are display alternatives.
 if(reference==='male'&&groups.includes('patch')&&!hidden.has('lv-male-1')&&!hidden.has('lv-male-10'))hidden.add(chosen?.id==='lv-male-10'?'lv-male-1':'lv-male-10');
 return {reference,stage:liverStages.some(s=>s.id===input.stage)?input.stage:'anatomy',view:VIEWS.includes(input.view)?input.view:'capsule',selected:chosen?.id||null,groups,hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:hepaticParts.some(p=>p.id===input.part)?input.part:hepaticParts[0].id,level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){return normaliseLiver({view,reference,groups:viewGroups[view]||viewGroups.capsule,hidden:[],stage:'anatomy'},records);}
export function parseLiver(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure')),base=preset(q.get('view'),r?.reference||q.get('reference'),records);
 const s=normaliseLiver({...base,stage:q.get('stage'),selected:q.get('structure'),part:q.get('part'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
 return s.selected&&!q.has('groups')&&!q.has('hidden')?selectLiver(s,s.selected,records):s;
}
export function encodeLiver(s){const q=new URLSearchParams({reference:s.reference,stage:s.stage,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),part:s.part,level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectLiver(s,id,records){
 const r=records.find(r=>r.id===id);if(!r)return s;const hidden=new Set(s.reference===r.reference?s.hidden:[]);
 for(const o of records.filter(o=>o.reference===r.reference&&o.group!=='ligament'&&o.group!==r.group))hidden.add(o.id);
 if(r.overlapPeer)hidden.add(r.overlapPeer);hidden.delete(id);
 return normaliseLiver({...s,selected:id,hidden:[...hidden]},records);
}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference))return s;const old=records.find(r=>r.id===s.selected);
 const matches=old&&!old.identityUncertain?records.filter(r=>r.reference===reference&&r.group===old.group&&r.sourceConcept===old.sourceConcept&&!r.identityUncertain):[];
 const next=normaliseLiver({...preset(s.view,reference,records),groups:s.groups,stage:s.stage,part:s.part,level:s.level,selected:matches.length===1?matches[0].id:null},records);
 return next.selected?selectLiver(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseLiver({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g)),hidden:on?s.hidden.filter(id=>records.find(r=>r.id===id)?.group!==group):s.hidden},records);}
export function hideRecord(s,id,records){return normaliseLiver({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
