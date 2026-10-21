export const GROUPS=['plexus','nerve','bone','muscle','artery','vein'];
export const LABELS={plexus:'Plexus roots, trunks, divisions & cords',nerve:'Selected nerves & branch objects',bone:'Bone context',muscle:'Selected muscles & heads',artery:'Selected arteries',vein:'Selected vein'};
export const COLOURS={plexus:0xb08b25,nerve:0xc4a043,bone:0xd8cbb0,muscle:0xa6574b,artery:0xb54b43,vein:0x496fa1};
export const VIEWS=['plexus','nerves','branches','neurovascular','muscles','deep-arm','bones','all'];
export const MAJOR_IDS=['upper-axillary','upper-musculocutaneous','upper-median','upper-radial','upper-ulnar'];
export const BRANCH_VIEW_IDS=[...MAJOR_IDS,'upper-median-lateral-root','upper-median-medial-root','upper-lateral-cord','upper-medial-cord','upper-posterior-cord'];
export const DEEP_HIDE=['upper-deltoid','upper-pectoralis-major','upper-pectoralis-minor','upper-biceps-long','upper-biceps-short'];
export function normaliseUpper(input={},records){
 const r=records.find(r=>r.id===input.selected),groups=Array.isArray(input.groups)?input.groups:['plexus','nerve','bone','artery'];
 const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(r?.id);
 return {view:VIEWS.includes(input.view)?input.view:'plexus',selected:r?.id||null,groups:GROUPS.filter(g=>groups.includes(g)||g===r?.group),hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id)};
}
export function preset(view,records){
 const groups=view==='all'?GROUPS:view==='bones'?['bone']:['muscles','deep-arm'].includes(view)?['plexus','nerve','bone','muscle','artery']:view==='neurovascular'?['plexus','nerve','bone','artery','vein']:view==='plexus'?['plexus','nerve','bone','artery']:['plexus','nerve','bone'];
 const hidden=view==='plexus'?['upper-clavicle']:view==='deep-arm'?DEEP_HIDE:view==='branches'?records.filter(r=>['plexus','nerve'].includes(r.group)&&!BRANCH_VIEW_IDS.includes(r.id)).map(r=>r.id):[];
 return normaliseUpper({view,groups,hidden,selected:null},records);
}
export function parseUpper(hash,records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),base=preset(q.get('view')||'plexus',records);
 return normaliseUpper({...base,selected:q.get('structure'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
}
export function encodeUpper(s){const q=new URLSearchParams({view:s.view,groups:s.groups.join(',')});if(s.selected)q.set('structure',s.selected);if(s.hidden.length)q.set('hidden',s.hidden.join(','));return '#'+q;}
export const recordVisible=(r,s)=>s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function hideRecord(s,id,records){return normaliseUpper({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
export function setGroup(s,group,on,records){if(!GROUPS.includes(group))return normaliseUpper(s,records);const r=records.find(r=>r.id===s.selected);return normaliseUpper({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g))},records);}
