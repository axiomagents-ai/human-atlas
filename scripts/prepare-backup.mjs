// Explicit inventory of user study state. Infrastructure/content hashes are separate.
import fs from 'node:fs';import crypto from 'node:crypto';
const read=f=>fs.readFileSync('dist/'+f),entries=[];
for(const file of fs.readdirSync('dist').filter(f=>f.endsWith('.js'))){
 const source=read(file).toString(),keys=[...new Set(source.match(/human-atlas-[\w-]*(?:views|bookmarks)-v1/g)||[])];
 for(const key of keys){const module=file.slice(0,-3),view=key.includes('-views-'),stem=module==='bone-tissue'?'bone-tissue-data':module+'-state',state=view?read(stem+'.js').toString():'';
 const parser=view?state.match(/export (?:function|const) (parse\w+)/)?.[1]:null,encoder=view?state.match(/export (?:function|const) (encode\w+)/)?.[1]:null;
 const data=view?(fs.existsSync('dist/data/'+module+'.json')?[module]:[]):module==='app'?['structures','eye','lower-body','male-bones','knee']:[module];
 entries.push({key,label:module==='app'?'Whole-body bookmarks':module.replaceAll('-',' '),kind:view?'views':'bookmarks',data:data.map(d=>'data/'+d+'.json'),...(view?{state:stem+'.js',parser,encoder}:{})});
 }
}
entries.sort((a,b)=>a.key.localeCompare(b.key));
// Include parser dependencies and exact source/evidence records so changed identity/semantics block import.
const files=new Set(['learning-state.js','data/learning.json']);
function add(f){if(files.has(f))return;files.add(f);if(f.endsWith('.js'))for(const m of read(f).toString().matchAll(/from ['"]\.\/([^'"]+)['"]/g))add(m[1]);}
for(const e of entries){for(const f of e.data)add(f);if(e.state)add(e.state);for(const f of e.data){const evidence=f.replace('.json','-evidence.json');if(fs.existsSync('dist/'+evidence))add(evidence);}}
const sourceFiles=[...files].sort().map(file=>({file,sha256:crypto.createHash('sha256').update(read(file)).digest('hex')}));
const offlineSourceFiles=['palate-study.html','palate-study-lining.svg','palate-study-support.svg','larynx-study.html','larynx-study-cartilage.svg','larynx-study-epiglottis.svg','larynx-study-fold.svg','trachea-study.html','trachea-study-lining.svg','trachea-study-support.svg','trachea-study-context.svg','main-bronchi-study.html','main-bronchi-study-scope.svg','main-bronchi-study-lining.svg','main-bronchi-study-support.svg','lobar-bronchi-study.html','lobar-bronchi-study-lobes.svg','lobar-bronchi-study-tissue.svg','lobar-bronchi-study-grouping.svg','segmental-bronchi-study.html','segmental-bronchi-study-inventory.svg','segmental-bronchi-study-names.svg','segmental-bronchi-study-scales.svg'].map(file=>({file,sha256:crypto.createHash('sha256').update(fs.readFileSync('offline/app/'+file)).digest('hex')}));
const compatibility=crypto.createHash('sha256').update(JSON.stringify({entries,sourceFiles,offlineSourceFiles})).digest('hex');
fs.writeFileSync('dist/data/backup-schema.json',JSON.stringify({format:'human-atlas-study-backup',schema:1,compatibility,learningVersion:JSON.parse(read('data/learning.json')).version,entries,sourceFiles,offlineSourceFiles})+'\n');
console.log(JSON.stringify({entries:entries.length,compatibility}));
