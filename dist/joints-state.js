export const GROUPS=['bone','cartilage','labrum','disc','capsule','ligament'];
export const LABELS={bone:'Bone context',cartilage:'Cartilage · articular & costal',labrum:'Glenoid labrum',disc:'Articular discs',capsule:'Continuous source capsules',ligament:'Selected ligament objects'};
export const COLOURS={bone:0xd8cbb0,cartilage:0x75aeb0,labrum:0x5c968b,disc:0x916a96,capsule:0xbca57b,ligament:0xc7b58b};
export const REGIONS=['gh','ac','sc','girdle'];
export const REGION_LABELS={gh:'Glenohumeral',ac:'Acromioclavicular',sc:'Sternoclavicular',girdle:'Girdle overview'};
export const VIEWS=['overview','surfaces','reveal','ligaments','bones'];
export const REVEAL_HIDE={gh:['joint-humerus','joint-humeral-cartilage'],ac:['joint-clavicle','joint-ac-clavicular-cartilage'],sc:['joint-clavicle','joint-sc-clavicular-cartilage']};
export const inRegion=(r,region)=>region==='girdle'||r.regions.includes(region);
export function upperBoneJointHref(id){const target={'upper-humerus':['gh','joint-humerus'],'upper-clavicle':['ac','joint-clavicle'],'upper-scapula':['gh','joint-scapula']}[id];return target?'joints.html#region='+target[0]+'&structure='+target[1]:null;}
export function normaliseJoints(input={},records){
 const r=records.find(r=>r.id===input.selected);let region=REGIONS.includes(input.region)?input.region:'gh';if(r&&!inRegion(r,region))region=r.regions[0];
 const groups=Array.isArray(input.groups)?input.groups:GROUPS,hidden=new Set(Array.isArray(input.hidden)?input.hidden:[]);hidden.delete(r?.id);
 return {region,view:VIEWS.includes(input.view)?input.view:'overview',selected:r?.id||null,groups:GROUPS.filter(g=>groups.includes(g)||r?.group===g),hidden:records.filter(r=>hidden.has(r.id)).map(r=>r.id)};
}
export function preset(view,region,records){
 const groups=view==='bones'?['bone']:view==='ligaments'?['bone','ligament']:['surfaces','reveal'].includes(view)?['bone','cartilage','labrum','disc']:GROUPS;
 const hidden=view==='reveal'?(region==='girdle'?records.filter(r=>r.group==='bone').map(r=>r.id):REVEAL_HIDE[region]||REVEAL_HIDE.gh):[];
 return normaliseJoints({view,region,groups,hidden,selected:null},records);
}
export function parseJoints(hash,records){
 const q=new URLSearchParams(hash.replace(/^#/,'')),r=records.find(r=>r.id===q.get('structure'));let region=REGIONS.includes(q.get('region'))?q.get('region'):'gh';if(r&&!inRegion(r,region))region=r.regions[0];
 const base=preset(q.get('view')||'overview',region,records);
 return normaliseJoints({...base,selected:q.get('structure'),groups:q.has('groups')?q.get('groups').split(','):base.groups,hidden:q.has('hidden')?q.get('hidden').split(','):base.hidden},records);
}
export function encodeJoints(s){const q=new URLSearchParams({region:s.region,view:s.view,groups:s.groups.join(','),hidden:s.hidden.join(',')});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const recordVisible=(r,s)=>inRegion(r,s.region)&&s.groups.includes(r.group)&&!s.hidden.includes(r.id);
export function hideRecord(s,id,records){return normaliseJoints({...s,selected:s.selected===id?null:s.selected,hidden:[...s.hidden,id]},records);}
export function setGroup(s,group,on,records){if(!GROUPS.includes(group))return normaliseJoints(s,records);const r=records.find(r=>r.id===s.selected);return normaliseJoints({...s,selected:!on&&r?.group===group?null:s.selected,groups:GROUPS.filter(g=>g===group?on:s.groups.includes(g))},records);}
