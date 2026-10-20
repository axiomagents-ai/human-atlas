export const MUSCLE_GROUPS=['deltoid','cuff','anterior','posterior','other'];
export const OVERVIEW_GROUPS=[...MUSCLE_GROUPS,'bone'];
export const GROUPS=[...OVERVIEW_GROUPS,'artery','vein'];
export const LABELS={deltoid:'Deltoid · three parts',cuff:'Rotator-cuff muscles',anterior:'Anterior arm',posterior:'Posterior arm & elbow',other:'Teres major',bone:'Bone context',artery:'Selected arteries',vein:'Selected veins'};
export const COLOURS={deltoid:0xb86a55,cuff:0x9b5c6c,anterior:0xad5949,posterior:0x8d635c,other:0xa27b50,bone:0xd8c7a7,artery:0xb94f48,vein:0x507cad};
export const VIEWS=['overview','cuff','anterior','deep-anterior','posterior','deep-posterior','bones','all','vessels','arteries','veins'];
export const CUFF_IDS=['shoulder-fma32544','shoulder-fma32547','shoulder-fma13414','shoulder-fma32553'];
export function normaliseShoulder(input={},records){
  const r=records.find(r=>r.id===input.selected),groups=Array.isArray(input.groups)?input.groups:OVERVIEW_GROUPS;
  const hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(r?.id);
  return {view:VIEWS.includes(input.view)?input.view:'overview',selected:r?.id||null,
    groups:GROUPS.filter(g=>groups.includes(g)||r?.group===g),hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id)};
}
export function preset(view,records){
  const groups=view==='cuff'?['cuff','bone']:['anterior','deep-anterior'].includes(view)?['anterior','bone']:['posterior','deep-posterior'].includes(view)?['posterior','other','bone']:view==='bones'?['bone']:view==='vessels'?['bone','artery','vein']:view==='arteries'?['bone','artery']:view==='veins'?['bone','vein']:view==='all'?GROUPS:OVERVIEW_GROUPS;
  const hidden=view==='deep-anterior'?['shoulder-fma37684','shoulder-fma37686']:view==='deep-posterior'?['shoulder-fma37697','shoulder-fma37699']:[];
  return normaliseShoulder({view,groups,hidden,selected:null},records);
}
export function parseShoulder(hash,records){
  const q=new URLSearchParams(hash.replace(/^#/,''));
  const base=preset(q.get('view')||'overview',records);
  return normaliseShoulder({...base,selected:q.get('structure'),
    groups:q.has('groups')?q.get('groups').split(','):base.groups,
    hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
}
export function encodeShoulder(state){
  const q=new URLSearchParams({view:state.view,groups:state.groups.join(',')});
  if(state.selected)q.set('structure',state.selected);
  if(state.hidden.length)q.set('hidden',state.hidden.join(','));
  return '#'+q;
}
export const recordVisible=(record,state)=>state.groups.includes(record.group)&&!state.hidden.includes(record.id);
export function setGroup(state,group,visible,records){
  if(!GROUPS.includes(group))return normaliseShoulder(state,records);
  const r=records.find(r=>r.id===state.selected);
  return normaliseShoulder({...state,selected:!visible&&r?.group===group?null:state.selected,groups:GROUPS.filter(g=>g===group?visible:state.groups.includes(g))},records);
}
export function hideRecord(state,id,records){return normaliseShoulder({...state,selected:state.selected===id?null:state.selected,hidden:[...state.hidden,id]},records);}
