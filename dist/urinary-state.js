import {urinaryStages,urinaryParts,urinaryFigures} from './urinary-content.js';
export const REFERENCES=['female','male'];
export const GROUPS=['cover','cortex','medulla','drainage','bladder','region'];
export const LABELS={cover:'Capsule & outer cortex',cortex:'Renal columns · cortex',medulla:'Pyramids & papillae',drainage:'Calyces, pelvis & ureters',bladder:'Bladder source regions',region:'Hilum & opening regions'};
export const COLOURS={cover:0xb37665,cortex:0xc99c7e,medulla:0xb95c55,drainage:0xd7b777,bladder:0xb28a99,region:0x6fa39d};
export const REGIONS=['system','left','right','bladder'];
export const REGION_LABELS={system:'Urinary overview',left:'Left kidney',right:'Right kidney',bladder:'Bladder regions'};
export const VIEWS=['surface','layers','drainage','all'];
export const inRegion=(r,region)=>region==='system'||r.region===region;
export function normaliseUrinary(input={},records){
 const chosen=records.find(r=>r.id===input.selected),reference=chosen?.reference||(REFERENCES.includes(input.reference)?input.reference:'female');
 let region=REGIONS.includes(input.region)?input.region:'system';if(chosen&&!inRegion(chosen,region))region=chosen.region;
 const groups=Array.isArray(input.groups)?input.groups:GROUPS,hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 const part=urinaryParts.find(p=>p.id===input.part),stage=urinaryStages.some(s=>s.id===input.stage)?input.stage:part?.stage||'organs';
 return {reference,region,view:VIEWS.includes(input.view)?input.view:'surface',stage,selected:chosen?.id||null,groups:GROUPS.filter(g=>groups.includes(g)||chosen?.group===g),hidden:records.filter(r=>r.reference===reference&&hidden.has(r.id)).map(r=>r.id),part:part?.stage===stage?part.id:urinaryParts.find(p=>p.stage===stage)?.id||null,figure:stage==='evidence'&&urinaryFigures.includes(input.figure)?input.figure:'tissue',level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,region,records){
 reference=REFERENCES.includes(reference)?reference:'female';
 const local=records.filter(r=>r.reference===reference);let groups,hidden=[];
 if(view==='layers')groups=['cortex','medulla','drainage'];
 else if(view==='drainage'){groups=['medulla','drainage','bladder'];hidden=local.filter(r=>r.role==='pyramid'||r.labelConflict).map(r=>r.id);}
 else if(view==='all')groups=GROUPS;
 else{groups=['cover','drainage','bladder'];hidden=local.filter(r=>r.role==='outer-cortex'||['minor-calyx','major-calyx','pelvis','trigone'].includes(r.role)).map(r=>r.id);}
 return normaliseUrinary({view,reference,region,groups,hidden,stage:'organs'},records);
}
export function parseUrinary(hash='',records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),selected=records.find(r=>r.id===q.get('structure')),reference=selected?.reference||q.get('reference'),base=preset(q.get('view')||'surface',reference,q.get('region'),records);
 return normaliseUrinary({...base,stage:q.get('stage')||'organs',selected:q.get('structure'),part:q.get('part'),figure:q.get('figure'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
}
export function encodeUrinary(s){const q=new URLSearchParams({reference:s.reference,region:s.region,view:s.view,stage:s.stage,groups:s.groups.join(','),hidden:s.hidden.join(','),level:s.level});if(s.selected)q.set('structure',s.selected);if(s.part)q.set('part',s.part);if(s.stage==='evidence')q.set('figure',s.figure);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&inRegion(r,s.region)&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectUrinary(s,id,records){const r=records.find(r=>r.id===id);if(!r)return s;const hide=new Set(s.reference===r.reference?s.hidden:[]);for(const o of records.filter(o=>o.reference===r.reference&&o.region===r.region)){if((o.group==='cover'&&r.role!=='capsule')||((r.role==='trigone'||r.role==='orifice')&&o.labelConflict))hide.add(o.id);}hide.delete(id);return normaliseUrinary({...s,selected:id,hidden:[...hide]},records);}
export function switchReference(s,reference,records){
 if(!REFERENCES.includes(reference))return s;
 const old=records.find(r=>r.id===s.selected),matches=old&&!old.instance&&!old.labelConflict?records.filter(r=>r.reference===reference&&r.role===old.role&&r.region===old.region&&!r.instance&&!r.labelConflict):[];
 const base=preset(s.view,reference,s.region,records),next=normaliseUrinary({...base,stage:s.stage,part:s.part,figure:s.figure,level:s.level,groups:s.groups,selected:matches.length===1?matches[0].id:null},records);return next.selected?selectUrinary(next,next.selected,records):next;
}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseUrinary({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g))},records);}
export function hideRecord(s,id,records){return normaliseUrinary({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
