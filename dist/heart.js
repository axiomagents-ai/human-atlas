import {heartStages,heartRoute,routeForRole,sourceForRoute} from './heart-content.js';
import {heartMap} from './heart-map.js';
import {GROUPS,LABELS,COLOURS,normaliseHeart,parseHeart,encodeHeart,preset,recordVisible,selectHeart,switchReference,setGroup,hideRecord} from './heart-state.js';
import {matchesQuery} from './state.js';
const $=id=>document.getElementById(id),esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let records=[],evidence,sources=[],state,viewer,ready=false,loadedRef=null,loadingRef=null,loadTask=null,loadTicket=0,frameRequested=false,timer,saved=[];
try{const a=JSON.parse(localStorage.getItem('human-atlas-heart-views-v1')||'[]');if(Array.isArray(a))saved=a.filter(x=>typeof x==='string'&&x.startsWith('#')).slice(0,60);}catch{}
const chosen=()=>records.find(r=>r.id===state.selected),part=()=>heartRoute.find(p=>p.id===state.part);
function toast(message){$('toast').textContent=message;$('toast').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('toast').classList.remove('show'),3000);}
function announce(message){$('h-announcement').textContent=message;}
function sourceCard(id){const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section)}</small><p>${esc(s.use||'')}</p></div>`:'';}
function go(value,{frame=false}={}){state=normaliseHeart({...state,...value},records);frameRequested=frameRequested||frame;history.replaceState(null,'',encodeHeart(state));render();}
function pick(id){const r=records.find(r=>r.id===id);if(!r)return;go(selectHeart(state,id,records));announce(r.name+' selected. '+r.summary);}
function choosePart(id){if(!heartRoute.some(p=>p.id===id))return;go({part:id});announce('Step '+part().step+' of '+heartRoute.length+'. '+part().name+'. '+part().text);}
function dropViewer(){loadTicket++;viewer?.dispose();viewer=null;ready=false;loadedRef=null;loadingRef=null;loadTask=null;}
function showError(message){$('h-loading').hidden=true;$('h-error').hidden=false;$('h-error-text').textContent=message;}
async function ensureViewer(){
 if(ready&&loadedRef===state.reference){viewer.setView(state);if(frameRequested){viewer.frameStudy();frameRequested=false;}return;}
 if(loadingRef===state.reference&&loadTask)return loadTask;
 dropViewer();const ticket=++loadTicket,snapshot={...state};loadingRef=snapshot.reference;$('h-loading').hidden=false;$('h-error').hidden=true;
 loadTask=(async()=>{try{
  const {HeartViewer}=await import('./heart-viewer.js');if(ticket!==loadTicket||state.stage!=='anatomy')return;
  const v=new HeartViewer($('viewer'),{assets:evidence.assets,onPick:pick,onOrientation:t=>$('h-orientation').textContent=t,onReady:m=>$('h-asset').textContent=(m.bytes/1e6).toFixed(2)+' MB · '+m.triangles.toLocaleString()+' source triangles · teaching colours'});viewer=v;
  if(!await v.loadHeart(snapshot)||ticket!==loadTicket)return;
  ready=true;loadedRef=snapshot.reference;v.setView(state);v.frameStudy();frameRequested=false;$('h-loading').hidden=true;renderDetail();
 }catch{if(ticket===loadTicket){ready=false;showError('The model or WebGL 2 could not start. Names, explanations and sources remain available.');renderDetail();}}finally{if(ticket===loadTicket){loadingRef=null;loadTask=null;}}})();return loadTask;
}
function render(){
 const stage=heartStages.find(s=>s.id===state.stage),anatomy=state.stage==='anatomy';
 $('h-stages').innerHTML=heartStages.map((s,i)=>`<a href="${esc(encodeHeart({...state,stage:s.id}))}" ${s.id===state.stage?'aria-current="step"':''}><b>${String(i+1).padStart(2,'0')}</b><span>${s.name}</span></a>`).join('');
 $('h-stages').querySelectorAll('a').forEach((a,i)=>a.onclick=e=>{e.preventDefault();go({stage:heartStages[i].id});$('h-title').focus({preventScroll:true});});
 $('h-title').textContent=stage.title;$('h-scale').textContent=stage.scale.toUpperCase();$('h-intro').textContent=stage.intro;
 $('h-representation').textContent=anatomy?'HRA RECONSTRUCTION · ORIGINAL SOURCE FRAME':'ORIGINAL CONCEPT MAP · NOT TO SCALE';
 $('h-organ-controls').hidden=!anatomy;$('h-organ-visual').hidden=!anatomy;$('h-circulation').hidden=anatomy;
 $('h-visual-context').textContent=anatomy?'Teaching colours distinguish source groups, not blood oxygen or tissue histology. No source object moves. Chamber surfaces are not measured blood volumes; papillary muscle/head identities remain source-qualified.':'The two pumps connect one pulmonary and one systemic circuit. Reading order is separate from electrical activation and from simultaneous valve states. No vessel or flow geometry is inferred from the arrows.';
 document.querySelectorAll('[data-reference]').forEach(b=>b.setAttribute('aria-pressed',String(state.reference===b.dataset.reference)));
 document.querySelectorAll('[data-level]').forEach(b=>b.setAttribute('aria-pressed',String(state.level===b.dataset.level)));
 document.querySelectorAll('[data-view]').forEach(b=>{const base=preset(b.dataset.view,state.reference,records);b.setAttribute('aria-pressed',String(state.view===b.dataset.view&&state.groups.join(',')===base.groups.join(',')&&state.hidden.length===0));});
 $('h-reference-note').textContent=state.reference[0].toUpperCase()+state.reference.slice(1)+' · 14 source selections. '+(anatomy?'Its own source coordinates.':'Links open this separate reference.');
 $('h-empty').hidden=records.some(r=>recordVisible(r,state));renderGroups();renderList();renderDetail();renderSaved();
 if(anatomy){ensureViewer();}else{if(viewer||loadingRef)dropViewer();renderMap();}
}
function renderGroups(){
 $('h-groups').innerHTML='<legend>VISIBLE GROUPS</legend>'+GROUPS.map(g=>`<label><input type="checkbox" data-group="${g}" ${state.groups.includes(g)?'checked':''}><i style="background:#${COLOURS[g].toString(16)}"></i><span>${LABELS[g]}</span><small>${records.filter(r=>r.reference===state.reference&&r.group===g).length}</small></label>`).join('')+(state.hidden.length?`<button class="u-restore" id="h-restore">Restore ${state.hidden.length} hidden source objects</button>`:'');
 $('h-groups').querySelectorAll('[data-group]').forEach(b=>b.onchange=()=>{const g=b.dataset.group;go(setGroup(state,g,b.checked,records));document.querySelector(`[data-group="${g}"]`)?.focus({preventScroll:true});});$('h-restore')?.addEventListener('click',()=>go({hidden:[]}));
}
function renderList(){
 const anatomy=state.stage==='anatomy',items=anatomy?records.filter(r=>r.reference===state.reference&&matchesQuery(r,$('h-search').value)):heartRoute;
 $('h-list-title').textContent=anatomy?'SOURCE SELECTIONS':'CONCEPTUAL ROUTE';$('h-count').textContent=items.length;
 $('h-list').innerHTML=items.map(r=>`<button class="structure-item ${(anatomy?state.selected:state.part)===r.id?'selected':''}" data-item="${r.id}" aria-pressed="${(anatomy?state.selected:state.part)===r.id}"><span class="item-dot"></span><span>${anatomy?'':r.step+'. '}${esc(r.name)}<small>${anatomy?r.labelConflict?'Source identifier conflict':r.identityUncertain?'Source muscle/head · interpretation open':!recordVisible(r,state)?'Hidden · select to reveal':esc(r.group):r.role?'Source counterpart available':'Concept only · no mesh'}</small></span><span class="item-arrow">›</span></button>`).join('')||'<p class="empty-state">No entries match this search.</p>';
 $('h-list').querySelectorAll('[data-item]').forEach(b=>b.onclick=()=>{const id=b.dataset.item;anatomy?pick(id):choosePart(id);$('h-list').querySelector(`[data-item="${id}"]`)?.focus({preventScroll:true});});
}
function reportLink(id){return `<a class="h-report" href="review.html#module=heart${id?'&structure='+encodeURIComponent(id):''}">Draft · report a possible correction →</a>`;}
function renderDetail(){
 if(state.stage==='circulation'){
  const p=part(),r=sourceForRoute(p.id,state.reference,records);
  $('h-detail').innerHTML=`<span class="eyebrow">CONCEPT · STEP ${p.step} / ${heartRoute.length}</span><h2>${p.name}</h2><p>${p.text}</p>${state.level==='detail'?`<p>${p.detail}</p>`:''}${r?`<button id="h-source-object" class="primary-button">Show source ${r.name.toLowerCase()} →</button><p class="h-ref-line">Opens the ${state.reference} HRA source object; no spatial registration to this drawing.</p>`:'<p class="u-label-note">This concept has no separate mesh in the heart packet. It is not substituted with another structure.</p>'}<details class="u-source-record"><summary>Sources for this concept</summary>${p.sources.map(sourceCard).join('')}</details>${reportLink(p.id)}`;
  if(r)$('h-source-object').onclick=()=>go(selectHeart({...state,stage:'anatomy'},r.id,records),{frame:true});return;
 }
 const r=chosen();
 if(!r){$('h-detail').innerHTML=`<span class="eyebrow">${state.reference.toUpperCase()} HRA · 14 SOURCE OBJECTS</span><h2>Explore the supplied surfaces.</h2><p>Select a chamber, valve, septum or papillary muscle/head entry. Reveal valves & support hides the chamber and septum objects while retaining source placement.</p><p>Each reference has four chamber surfaces, one septum, four valve objects and five papillary selections. Those five selections include muscle/head terms; they are not five independent whole muscles.</p><button id="h-follow" class="primary-button">Follow the circulation →</button><p class="u-label-note">Papillary placement and two male identifier mismatches remain open. Great-vessel, coronary and conduction meshes are absent.</p>${reportLink(null)}`;$('h-follow').onclick=()=>go({stage:'circulation'});return;}
 const route=routeForRole(r.role);
 $('h-detail').innerHTML=`<span class="eyebrow">${r.reference.toUpperCase()} HRA · ${esc(r.group.toUpperCase())}</span><h2>${esc(r.name)}</h2><p>${esc(r.summary)}</p>${r.labelNote?`<p class="u-label-note">${esc(r.labelNote)}</p>`:''}<div class="button-row"><button id="h-focus" class="primary-button" ${ready?'':'disabled'}>Focus</button><button id="h-isolate" class="secondary-button" aria-pressed="${!!viewer?.isolated}" ${ready?'':'disabled'}>${viewer?.isolated?'Show context':'Isolate'}</button><button id="h-hide" class="secondary-button">Hide</button></div>${route?'<button id="h-route" class="text-button">Find this in the separate circulation map →</button>':''}${state.level==='detail'?`<p class="small-note">${esc(r.detail)}</p>`:''}<dl class="metadata"><div><dt>Source object</dt><dd>${esc(r.sourceName)}</dd></div><div><dt>Original label / ontologyid</dt><dd>${esc(r.sourceLabel)} · ${esc(r.sourceConcept)}</dd></div><div><dt>Source node / mesh</dt><dd>${r.sourceNode} / ${r.sourceMesh}</dd></div><div><dt>Retained geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div></dl><details class="u-source-record"><summary>Sources & original fields</summary><p class="small-note">Original representation_of: ${esc(r.sourceExtras.representation_of)}<br>Original anatomical_structure_of: ${esc(r.sourceExtras.anatomical_structure_of)}</p>${r.sources.map(sourceCard).join('')}<a class="text-button" href="sources/hra-heart/${r.sourceFile}" download>Original source GLB ↓</a><a class="text-button" href="sources/hra-heart/heart-${r.reference}.md">Original metadata ↗</a></details>${reportLink(r.id)}`;
 $('h-focus').onclick=()=>{if(ready)viewer.focus(r.id);};$('h-isolate').onclick=()=>{if(ready){viewer.isolate(!viewer.isolated);renderDetail();}};$('h-hide').onclick=()=>{go(hideRecord(state,r.id,records));announce(r.name+' hidden.');};if(route)$('h-route').onclick=()=>go({stage:'circulation',part:route.id});
}
function renderMap(){
 $('h-route-counter').textContent=part().step+' / '+heartRoute.length;$('h-map').innerHTML=heartMap();
 $('h-map').querySelectorAll('[data-part]').forEach(el=>{el.classList.toggle('selected',el.dataset.part===state.part);el.setAttribute('aria-pressed',String(el.dataset.part===state.part));el.onclick=()=>{const id=el.dataset.part;choosePart(id);$('h-map').querySelector(`[data-part="${id}"]`)?.focus({preventScroll:true});};el.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();el.dispatchEvent(new MouseEvent('click'));}};});
 const index=heartRoute.indexOf(part());$('h-previous').onclick=()=>choosePart(heartRoute[(index-1+heartRoute.length)%heartRoute.length].id);$('h-next').onclick=()=>choosePart(heartRoute[(index+1)%heartRoute.length].id);
}
function renderSaved(){const h=encodeHeart(state),active=saved.includes(h);$('h-save').setAttribute('aria-pressed',String(active));$('h-save').textContent=active?'★ Saved view':'☆ Save view';$('h-saved-count').textContent=saved.length;$('h-saved-list').innerHTML=saved.map(h=>{const s=parseHeart(h,records),r=records.find(r=>r.id===s.selected),p=heartRoute.find(p=>p.id===s.part);return `<a href="${esc(h)}">${esc(s.stage==='circulation'?p.name:r?.name||'Heart source study')} · ${s.reference}</a>`;}).join('');}
function renderEvidence(){
 $('h-evidence-body').innerHTML=`<h3>What this packet supplies</h3>${evidence.limitations.map(x=>`<p>${esc(x)}</p>`).join('')}<h3>Preserved source geometry</h3>${evidence.transformations.map(x=>`<p>${esc(x)}</p>`).join('')}<h3>Electrical activity is a separate topic</h3><p>The circulation route describes blood movement. The heart also has an electrical activation system; this packet contains no identified conduction mesh or measured activation sequence.</p>${sourceCard('nhlbi-heart-beats')}<h3>Sources</h3><div class="source-list">${sources.filter(s=>s.id!=='nhlbi-heart-beats').map(s=>sourceCard(s.id)).join('')}</div><div class="download-links"><a href="data/heart-evidence.json">Geometry & source record</a><a href="data/heart-check.json">Engineering checks</a><a href="sources/hra-heart/source-primitives.json">Exact source identities</a><a href="sources/hra-heart/CREDIT.md">Attribution & changes</a></div>`;
}
$('h-help').onclick=()=>$('h-help-dialog').showModal();$('h-close-help').onclick=()=>$('h-help-dialog').close();$('h-retry').onclick=()=>location.reload();
async function start(){try{
 [records,evidence,sources]=await Promise.all(['heart','heart-evidence','heart-sources'].map(async f=>{const r=await fetch('data/'+f+'.json');if(!r.ok)throw Error('Source register unavailable');return r.json();}));state=parseHeart(location.hash,records);saved=[...new Set(saved.map(h=>encodeHeart(parseHeart(h,records))))];
 document.querySelectorAll('[data-reference]').forEach(b=>b.onclick=()=>{const old=chosen();go(switchReference(state,b.dataset.reference,records),{frame:true});announce(old&&!state.selected?'Reference changed. The unresolved source muscle/head has no approved one-to-one counterpart; selection cleared.':'Reference changed. The source coordinates remain separate.');});
 document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>go({...preset(b.dataset.view,state.reference,records),level:state.level,part:state.part},{frame:true}));document.querySelectorAll('[data-level]').forEach(b=>b.onclick=()=>{go({level:b.dataset.level});document.querySelector(`[data-level="${state.level}"]`)?.focus({preventScroll:true});});$('h-search').oninput=renderList;
 $('h-copy').onclick=async()=>{try{await navigator.clipboard.writeText(new URL('heart.html'+encodeHeart(state),location.href).href);toast('Reference, study, selection and visibility link copied. Orbit and isolation are not saved.');}catch{toast('Copy the current browser address for this view.');}};
 $('h-save').onclick=()=>{const h=encodeHeart(state);saved=saved.includes(h)?saved.filter(x=>x!==h):[h,...saved].slice(0,60);try{localStorage.setItem('human-atlas-heart-views-v1',JSON.stringify(saved));toast('Saved views updated in this browser.');}catch{toast('Kept for this session; browser storage is unavailable.');}renderSaved();};
 for(const [id,action] of [['h-front',()=>viewer.orient(false)],['h-back',()=>viewer.orient(true)],['h-plus',()=>viewer.zoom(.8)],['h-minus',()=>viewer.zoom(1.25)],['h-frame',()=>{viewer.reset();renderDetail();}],['h-fit',()=>viewer.frameStudy(true)]])$(id).onclick=()=>{if(ready)action();};
 $('h-list').onkeydown=e=>{if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return;const b=[...$('h-list').querySelectorAll('button')];if(!b.length)return;const i=b.indexOf(document.activeElement),n=e.key==='Home'?0:e.key==='End'?b.length-1:Math.max(0,Math.min(b.length-1,i+(e.key==='ArrowDown'?1:-1)));e.preventDefault();b[n].focus();};
 document.addEventListener('keydown',e=>{if(['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey||$('h-help-dialog').open)return;if(e.key==='/'&&state.stage==='anatomy'){e.preventDefault();$('h-search').focus();}if(e.key.toLowerCase()==='r'&&ready){viewer.reset();renderDetail();}if(e.key==='Escape'){if(viewer)viewer.isolated=false;go({selected:null});}});
 window.addEventListener('hashchange',()=>{const next=parseHeart(location.hash,records);frameRequested=next.reference!==state.reference||next.stage!==state.stage;state=next;if(viewer)viewer.isolated=false;render();});window.addEventListener('pagehide',dropViewer);$('viewer').addEventListener('atlas-error',()=>{ready=false;showError('The graphics context was interrupted. Reload to restore it.');renderDetail();});renderEvidence();render();
 }catch{showError('The source register could not load. Reload to retry.');$('h-title').textContent='Study data unavailable';$('h-intro').textContent='The source and evidence records remain linked below.';}}
start();
