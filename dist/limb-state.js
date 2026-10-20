export const GROUPS=['nerve','bone','muscle','vessel','ligament','cartilage','meniscus','capsule'];
export const LABELS={nerve:'Nerves & named branches',bone:'Bone context',muscle:'Selected muscles',vessel:'Selected vessels',ligament:'Three ligament bodies',cartilage:'Articular cartilage',meniscus:'Main meniscal objects',capsule:'Knee capsule'};
export const COLOURS={nerve:0xb89330,bone:0xd8cbb0,muscle:0xa6574b,vessel:0x496fa1,ligament:0xc4ad79,cartilage:0x75aeb0,meniscus:0x5c968b,capsule:0xb29e7c};
export const VIEWS=['nerves','neurovascular','muscles','knee','ligaments','surfaces','all'];
export function normaliseLimb(input,records){
 const r=records.find(r=>r.id===input.selected),groups=Array.isArray(input.groups)?input.groups:['nerve','bone'];
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(r?.id);
 return {selected:r?.id||null,groups:GROUPS.filter(g=>groups.includes(g)||g===r?.group),hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id),view:VIEWS.includes(input.view)?input.view:r&&['ligament','cartilage','meniscus','capsule'].includes(r.group)?'knee':'nerves'};
}
export function preset(name,records){
 const groups=name==='all'?GROUPS:name==='muscles'?['nerve','bone','muscle']:name==='neurovascular'?['nerve','bone','vessel']:name==='knee'?['bone','ligament','cartilage','meniscus']:name==='ligaments'?['bone','ligament']:name==='surfaces'?['cartilage','meniscus']:['nerve','bone'];
 const hidden=name==='ligaments'?['open3d-femur','open3d-patella']:[];
 return normaliseLimb({groups,hidden,view:name,selected:null},records);
}
export function parseLimb(hash,records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure'));
 const view=q.get('view')||(r&&['ligament','cartilage','meniscus','capsule'].includes(r.group)?'knee':'nerves'),base=preset(view,records);
 return normaliseLimb({...base,selected:q.get('structure'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden,view},records);
}
export function encodeLimb(s){const q=new URLSearchParams({view:s.view,groups:s.groups.join(',')});if(s.selected)q.set('structure',s.selected);if(s.hidden.length)q.set('hidden',s.hidden.join(','));return '#'+q.toString();}
export const recordVisible=(r,s)=>s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function hideRecord(s,id,records){return normaliseLimb({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
export function setGroup(s,group,on,records){const r=records.find(r=>r.id===s.selected);return normaliseLimb({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g))},records);}
