export const MOLECULAR_ENTRIES=['proteasome','adenovirus'];
export const MOLECULAR_SECTIONS=['context','structure','sources'];
export function normaliseMolecular(input={},catalogue){const entry=MOLECULAR_ENTRIES.includes(input.entry)?input.entry:'proteasome',record=catalogue.find(r=>r.id===entry);return {entry,section:MOLECULAR_SECTIONS.includes(input.section)?input.section:'context',focus:record?.focuses.some(f=>f.id===input.focus)?input.focus:null,level:input.level==='detail'?'detail':'plain'};}
export function parseMolecular(hash,catalogue){return normaliseMolecular(Object.fromEntries(new URLSearchParams(hash.replace(/^#/,''))),catalogue);}
export function encodeMolecular(s){const p=new URLSearchParams({entry:s.entry,section:s.section,level:s.level});if(s.focus)p.set('focus',s.focus);return '#'+p;}
export function validatedFocus(entry,focus,catalogue){if(!MOLECULAR_ENTRIES.includes(entry))return null;const f=catalogue.find(r=>r.id===entry)?.focuses.find(f=>f.id===focus);return f?{auth_asym_id:f.authAsymId}:null;}
export function frameCommand(value,entry,catalogue){if(!value||value.type!=='atlas-molecule-focus'||value.entry!==entry)return undefined;if(value.focus===null)return {focus:null,selector:null};const selector=validatedFocus(entry,value.focus,catalogue);return selector?{focus:value.focus,selector}:undefined;}
