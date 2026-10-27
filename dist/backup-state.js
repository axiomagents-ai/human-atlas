import {normaliseProgress} from './learning-state.js';
export const LEARNING_KEY='human-atlas-learning-v1',MAX_BYTES=1024*1024;
const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k),object=o=>o!==null&&typeof o==='object'&&!Array.isArray(o),same=(a,b)=>JSON.stringify(a)===JSON.stringify(b);
export async function createBackupContext(schema,learning,loadJSON,loadModule){
 const rules=new Map();
 for(const entry of schema.entries){const records=(await Promise.all(entry.data.map(loadJSON))).flat(),ids=new Set(records.map(r=>r.id)),mod=entry.state?await loadModule(entry.state):null;
 rules.set(entry.key,{...entry,clean(value){if(!Array.isArray(value)||value.length>(entry.kind==='views'?60:10000))throw Error('Invalid '+entry.label+' list.');
  const result=value.map(item=>{if(typeof item!=='string'||item.length>4096)throw Error('Invalid saved item.');if(entry.kind==='bookmarks'){if(!ids.has(item))throw Error('Unknown bookmark in '+entry.label+'.');return item;}
   if(!item.startsWith('#')||/[<>\x00-\x1f]/.test(item))throw Error('Invalid view.');const canonical=mod[entry.encoder](mod[entry.parser](item,records));if(item!==canonical)throw Error('Unrecognised or outdated view in '+entry.label+'.');return canonical;});return [...new Set(result)];}});
 }
 rules.set(LEARNING_KEY,{label:'Study marks and answers',kind:'learning',clean(value){if(!object(value)||(value.version!==learning.version&&!learning.progressCompatibleVersions?.includes(value.version))||!Array.isArray(value.completed)||value.completed.length>10000||!object(value.answers))throw Error('Incompatible learning progress.');
  if(Object.keys(value).some(k=>!['version','completed','answers'].includes(k)))throw Error('Unexpected learning field.');const result=normaliseProgress(value,learning);if(!same([...new Set(value.completed)].sort(),[...result.completed].sort())||!same(Object.entries(value.answers).sort(),Object.entries(result.answers).sort()))throw Error('Unknown study mark or answer.');return result;}});
 return {schema,learning,rules};
}
export function capture(storage,ctx){const entries={};for(const [key,rule] of ctx.rules){const raw=storage.getItem(key);if(raw!==null){if(raw.length>MAX_BYTES)throw Error('Stored study data is too large.');entries[key]=rule.clean(JSON.parse(raw));}}return entries;}
export function makeBackup(storage,ctx,release,now=new Date()){return {format:ctx.schema.format,schema:1,compatibility:ctx.schema.compatibility,learningVersion:ctx.learning.version,release,createdAt:now.toISOString(),entries:capture(storage,ctx)};}
export function validateBackup(text,ctx){if(typeof text!=='string'||new TextEncoder().encode(text).length>MAX_BYTES)throw Error('Choose a backup smaller than 1 MB.');let input;try{input=JSON.parse(text);}catch{throw Error('This file is not valid JSON.');}
 if(!object(input)||input.format!==ctx.schema.format||input.schema!==1)throw Error('This is not a supported Human Atlas study backup.');
 if(input.compatibility!==ctx.schema.compatibility||input.learningVersion!==ctx.learning.version)throw Error('The source or learning version differs. Open the matching atlas edition to restore this file; automatic migration is not available.');
 if(!object(input.entries)||Object.keys(input.entries).length>ctx.rules.size)throw Error('Invalid backup entries.');const entries={};for(const key of Object.keys(input.entries)){if(!ctx.rules.has(key))throw Error('The backup contains an unsupported storage entry.');entries[key]=ctx.rules.get(key).clean(input.entries[key]);}return {entries,release:typeof input.release==='string'?input.release.slice(0,40):'unknown'};
}
export function planRestore(current,incoming,ctx,mode='merge'){if(!['merge','replace'].includes(mode))throw Error('Unknown restore mode.');const result={...current};for(const [key,value] of Object.entries(incoming)){if(mode==='replace'||!own(current,key)){result[key]=value;continue;}
 if(key===LEARNING_KEY)result[key]={version:ctx.learning.version,completed:[...new Set([...current[key].completed,...value.completed])],answers:{...value.answers,...current[key].answers}};
 else{const merged=[...new Set([...current[key],...value])];if(ctx.rules.get(key).kind==='views'&&merged.length>60)throw Error('Merging would exceed 60 views in '+ctx.rules.get(key).label+'. Use replace for this backup or reduce the views first.');result[key]=merged;}}
 return result;}
// Re-read just before writing. Roll back changed keys on storage failure; never clear unrelated state.
export function applyRestore(storage,ctx,reviewed,mode,expected){const current=capture(storage,ctx);if(!same(current,expected))throw Error('Study data changed after preview. Preview the backup again.');const plan=planRestore(current,reviewed.entries,ctx,mode),before=new Map(),written=[];
 try{for(const key of Object.keys(reviewed.entries)){before.set(key,storage.getItem(key));storage.setItem(key,JSON.stringify(plan[key]));written.push(key);}}
 catch(error){let failed=false;for(const key of written.reverse())try{const value=before.get(key);value===null?storage.removeItem(key):storage.setItem(key,value);}catch{failed=true;}throw Error(failed?'Storage failed and rollback was incomplete. Keep your safety backup and restore it after freeing browser storage.':'Storage failed. Previous entries were restored.');}return plan;
}
export function counts(entries){let views=0,bookmarks=0,marks=0,answers=0;for(const [key,v] of Object.entries(entries))if(key===LEARNING_KEY){marks=v.completed.length;answers=Object.keys(v.answers).length;}else if(key.includes('-views-'))views+=v.length;else bookmarks+=v.length;return `${marks} study marks · ${answers} answers · ${views} saved views · ${bookmarks} bookmarks`;}
