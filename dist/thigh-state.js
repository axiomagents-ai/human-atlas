export const GROUPS = ['anterior','medial','posterior','bone','artery','vein'];
export const LABELS = {anterior:'Anterior muscles',medial:'Medial & proximal muscles',posterior:'Posterior muscles',bone:'Bone context',artery:'Selected arteries',vein:'Selected veins'};
export const COLOURS = {anterior:0xa95143,medial:0xac7454,posterior:0x8d4e63,bone:0xd8c7a7,artery:0xb54b43,vein:0x496ea6};
export function normaliseThigh(input, records) {
  const values = Array.isArray(input.groups) ? input.groups : GROUPS;
  const record = records.find(r=>r.id===input.selected);
  const hidden = new Set(Array.isArray(input.hidden)?input.hidden:[]);
  hidden.delete(record?.id);
  return {selected:record?.id||null,groups:GROUPS.filter(g=>values.includes(g)||record?.group===g),
    hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id)};
}
export function parseThigh(hash, records) {
  const q = new URLSearchParams(hash.replace(/^#/,''));
  return normaliseThigh({selected:q.get('structure'),groups:q.has('groups')?q.get('groups').split(','):GROUPS,
    hidden:q.get('hidden')?.split(',')||[]},records);
}
export function encodeThigh(state) {
  const q = new URLSearchParams({groups:state.groups.join(',')});
  if(state.selected)q.set('structure',state.selected);
  if(state.hidden.length)q.set('hidden',state.hidden.join(','));
  return '#'+q.toString();
}
export function recordVisible(record, state) {
  return state.groups.includes(record.group) && !state.hidden.includes(record.id);
}
export function setGroup(state, group, visible, records) {
  if(!GROUPS.includes(group))return normaliseThigh(state,records);
  const selected=records.find(r=>r.id===state.selected);
  return normaliseThigh({...state,selected:!visible&&selected?.group===group?null:state.selected,
    groups:GROUPS.filter(g=>g===group?visible:state.groups.includes(g))},records);
}
export function hideRecord(state, id, records) {
  return normaliseThigh({...state,selected:state.selected===id?null:state.selected,hidden:[...state.hidden,id]},records);
}
export function preset(name, records) {
  const groups=name==='vessels'?['bone','artery','vein']:name==='arteries'?['bone','artery']:name==='veins'?['bone','vein']:name==='all'?GROUPS:name==='bones'?['bone']:name==='medial'?['medial','bone']:name==='posterior'?['posterior','bone']:['anterior','bone'];
  const hidden=name==='deep'?['thigh-fma38928','thigh-fma22354']:[];
  return normaliseThigh({groups,hidden,selected:null},records);
}
