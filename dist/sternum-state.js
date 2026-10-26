export const REFERENCES=['female'];
export const GROUPS=['sternum','qualified'];
export const LABELS={sternum:'Source-labelled sternum',qualified:'Manubrium · identifier conflict'};
export const COLOURS={sternum:0xc9988b,qualified:0xd2bd87};
export const VIEWS=['regions','qualified','comparison'];
const viewGroups={regions:['sternum'],qualified:['qualified'],comparison:GROUPS};
export function normaliseSternum(input={},records){
 const chosen=records.find(r=>r.id===input.selected),groups=GROUPS.filter(g=>(Array.isArray(input.groups)?input.groups:viewGroups.regions).includes(g)||chosen?.group===g);
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(chosen?.id);
 return {reference:'female',view:VIEWS.includes(input.view)?input.view:'regions',selected:chosen?.id||null,groups,hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id),level:input.level==='detail'?'detail':'plain'};
}
export function preset(view,reference,records){return normaliseSternum({view,groups:viewGroups[view]||viewGroups.regions},records);}
export function parseSternum(hash='',records){const q=new URLSearchParams(hash.replace(/^#/,'')),base=preset(q.get('view'),'female',records);return normaliseSternum({...base,selected:q.get('structure'),level:q.get('level'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):[]},records);}
export function encodeSternum(s){const q=new URLSearchParams({reference:'female',view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(','),level:s.level});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>r.reference===s.reference&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function selectSternum(s,id,records){return records.some(r=>r.id===id)?normaliseSternum({...s,selected:id},records):s;}
export function switchReference(s,reference){return s;}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseSternum({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g)),hidden:on?s.hidden.filter(id=>records.find(r=>r.id===id)?.group!==group):s.hidden},records);}
export function hideRecord(s,id,records){return normaliseSternum({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
export function projectionKey(s,records){const visible=records.filter(r=>recordVisible(r,s));return visible.length===2?'comparison':visible[0]?.group||null;}
