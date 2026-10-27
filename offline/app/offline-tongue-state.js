export function normaliseTongue(input={},records){return {selected:records.some(r=>r.id===input.selected)?input.selected:null,all:input.all===true||input.all==='1',view:input.view==='back'?'back':'front'};}
export function parseTongue(hash,records){const q=new URLSearchParams(hash.replace(/^#/,''));return normaliseTongue({selected:q.get('structure'),all:q.get('all'),view:q.get('view')},records);}
export function encodeTongue(s){const q=new URLSearchParams({all:s.all?'1':'0',view:s.view});if(s.selected)q.set('structure',s.selected);return '#'+q;}
export const visibleTongue=(id,s)=>s.all||id===s.selected;
