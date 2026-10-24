import {testisStages,testisParts} from './testis-content.js';
import {testisMap} from './testis-map.js';
import {GROUPS,LABELS,COLOURS,normaliseTestis,parseTestis,encodeTestis,preset,recordVisible,selectTestis,switchReference,setGroup,hideRecord} from './testis-state.js';
import {matchesQuery} from './state.js';
const $=id=>document.getElementById(id),esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let records=[],evidence,sources=[],state,viewer,ready=false,loadedRef=null,loadingRef=null,loadTask=null,loadTicket=0,frameRequested=false,timer,saved=[];
try{const a=JSON.parse(localStorage.getItem('human-atlas-testis-views-v1')||'[]');if(Array.isArray(a))saved=a.filter(x=>typeof x==='string'&&x.startsWith('#')).slice(0,60);}catch{}
const chosen=()=>records.find(r=>r.id===state.selected),part=()=>testisParts.find(p=>p.id===state.part);
function toast(message){$('toast').textContent=message;$('toast').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('toast').classList.remove('show'),3000);}
function announce(message){$('l-announcement').textContent=message;}
function sourceCard(id){const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section)}</small><p>${esc(s.use||'')}</p></div>`:'';}
function go(value,{frame=false}={}){state=normaliseTestis({...state,...value},records);frameRequested=frameRequested||frame;history.replaceState(null,'',encodeTestis(state));render();}
function pick(id){const r=records.find(r=>r.id===id);if(!r)return;go(selectTestis(state,id,records));announce(r.name+' selected. '+r.summary);}
function choosePart(id){if(!testisParts.some(p=>p.id===id))return;go({part:id});announce('Step '+part().step+' of '+testisParts.length+'. '+part().name+'. '+part().text);}
function dropViewer(){loadTicket++;viewer?.dispose();viewer=null;ready=false;loadedRef=null;loadingRef=null;loadTask=null;}
function showError(message){$('l-loading').hidden=true;$('l-error').hidden=false;$('l-error-text').textContent=message;}
async function ensureViewer(){
 if(ready&&loadedRef===state.reference){viewer.setView(state);if(frameRequested){viewer.frameStudy();frameRequested=false;}return;}
 if(loadingRef===state.reference&&loadTask)return loadTask;
 dropViewer();const ticket=++loadTicket,snapshot={...state};loadingRef=snapshot.reference;$('l-loading').hidden=false;$('l-error').hidden=true;
 loadTask=(async()=>{try{
  const {TestisViewer}=await import('./testis-viewer.js');if(ticket!==loadTicket||state.stage!=='anatomy')return;
  const v=new TestisViewer($('viewer'),{assets:evidence.assets,onPick:pick,onOrientation:t=>$('l-orientation').textContent=t,onReady:m=>$('l-asset').textContent=(m.bytes/1e6).toFixed(2)+' MB · '+m.triangles.toLocaleString()+' source triangles · teaching colours'});viewer=v;
  if(!await v.loadTestis(snapshot)||ticket!==loadTicket)return;
  ready=true;loadedRef=snapshot.reference;v.setView(state);v.frameStudy();frameRequested=false;$('l-loading').hidden=true;renderDetail();
 }catch{if(ticket===loadTicket){ready=false;showError('The model or WebGL 2 could not start. Names, explanations and sources remain available.');renderDetail();}}finally{if(ticket===loadTicket){loadingRef=null;loadTask=null;}}})();return loadTask;
}
function render(){
 const stage=testisStages.find(s=>s.id===state.stage),anatomy=state.stage==='anatomy';
 $('l-stages').innerHTML=testisStages.map((s,i)=>`<a href="${esc(encodeTestis({...state,stage:s.id}))}" ${s.id===state.stage?'aria-current="step"':''}><b>${String(i+1).padStart(2,'0')}</b><span>${s.name}</span></a>`).join('');
 $('l-stages').querySelectorAll('a').forEach((a,i)=>a.onclick=e=>{e.preventDefault();go({stage:testisStages[i].id});$('l-title').focus({preventScroll:true});});
 $('l-title').textContent=stage.title;$('l-scale').textContent=stage.scale.toUpperCase();$('l-intro').textContent=stage.intro;
 $('l-representation').textContent=anatomy?'BODYPARTS3D · DOCUMENTED SOURCE AXIS/UNIT CONVERSION':'ORIGINAL TESTICULAR TISSUE CONCEPT · NOT TO SCALE';
 $('l-organ-controls').hidden=!anatomy;$('l-organ-visual').hidden=!anatomy;$('l-exchange').hidden=anatomy;
 $('l-visual-context').textContent=anatomy?'Whole-organ source surfaces. Seminiferous tubules, interstitium, vessels and cells are separate concepts, without source tissue registration.':'Original seminiferous and interstitial relationships. Illustrative positions, without measured cell counts, production rates or fertility assessment.';
 document.querySelectorAll('[data-reference]').forEach(b=>b.setAttribute('aria-pressed',String(state.reference===b.dataset.reference)));
 document.querySelectorAll('[data-level]').forEach(b=>b.setAttribute('aria-pressed',String(state.level===b.dataset.level)));
 document.querySelectorAll('[data-view]').forEach(b=>{const base=preset(b.dataset.view,state.reference,records);b.setAttribute('aria-pressed',String(state.view===b.dataset.view&&state.groups.join(',')===base.groups.join(',')&&state.hidden.length===0));});
 $('l-reference-note').textContent='Male · BodyParts3D source surfaces. This is a constructed anatomical reference, not a measured tissue or fertility dataset.';
 $('l-empty').hidden=records.some(r=>recordVisible(r,state));renderGroups();renderList();renderDetail();renderSaved();
 if(anatomy){ensureViewer();}else{if(viewer||loadingRef)dropViewer();renderMap();}
}
function renderGroups(){
 $('l-groups').innerHTML='<legend>VISIBLE GROUPS</legend>'+GROUPS.map(g=>`<label><input type="checkbox" data-group="${g}" ${state.groups.includes(g)?'checked':''}><i style="background:#${COLOURS[g].toString(16)}"></i><span>${LABELS[g]}</span><small>${records.filter(r=>r.reference===state.reference&&r.group===g).length}</small></label>`).join('')+(state.hidden.length?`<button class="u-restore" id="l-restore">Restore hidden source objects</button>`:'');
 $('l-groups').querySelectorAll('[data-group]').forEach(b=>b.onchange=()=>{const g=b.dataset.group;go(setGroup(state,g,b.checked,records));document.querySelector(`[data-group="${g}"]`)?.focus({preventScroll:true});});$('l-restore')?.addEventListener('click',()=>go({hidden:[]}));
}
function renderList(){
 const anatomy=state.stage==='anatomy',items=anatomy?records.filter(r=>r.reference===state.reference&&matchesQuery(r,$('l-search').value)):testisParts;
 $('l-list-title').textContent=anatomy?'SOURCE SELECTIONS':'SCHEMATIC CONCEPTS';$('l-count').textContent=items.length;
 $('l-list').innerHTML=items.map(r=>`<button class="structure-item ${(anatomy?state.selected:state.part)===r.id?'selected':''}" data-item="${r.id}" aria-pressed="${(anatomy?state.selected:state.part)===r.id}"><span class="item-dot"></span><span>${esc(r.name)}<small>${anatomy?r.identityUncertain?'Missing identity · source name only':!recordVisible(r,state)?'Hidden · select to reveal':LABELS[r.group]:'Original concept · not measured geometry'}</small></span><span class="item-arrow">›</span></button>`).join('')||'<p class="empty-state">No entries match this search.</p>';
 $('l-list').querySelectorAll('[data-item]').forEach(b=>b.onclick=()=>{const id=b.dataset.item;anatomy?pick(id):choosePart(id);$('l-list').querySelector(`[data-item="${id}"]`)?.focus({preventScroll:true});});
}
function reportLink(id){return `<a class="l-report" href="review.html#module=testis${id?'&structure='+encodeURIComponent(id):''}">Draft · report a possible correction →</a>`;}
function renderDetail(){
 if(state.stage==='micro'){
  const p=part();$('l-detail').innerHTML=`<span class="eyebrow">ORIGINAL SCHEMATIC · TESTICULAR TISSUE & CELLS</span><h2>${p.name}</h2><p>${p.text}</p>${state.level==='detail'?`<p>${p.detail}</p>`:''}<p class="u-label-note">This concept is separate from the whole-organ surfaces. Cell positions and spacing are illustrative, without source registration, fixed cell ratios, measured sperm output or fertility assessment.</p><button id="l-return" class="secondary-button">Return to testis source anatomy →</button><details class="u-source-record"><summary>Sources for this concept</summary>${p.sources.map(sourceCard).join('')}</details>${reportLink(p.id)}`;$('l-return').onclick=()=>go({stage:'anatomy'});return;
 }
 const r=chosen();
 if(!r){$('l-detail').innerHTML=`<span class="eyebrow">${state.reference.toUpperCase()} BODYPARTS3D · TESTICULAR STUDY</span><h2>Explore the supplied organs.</h2><p>Source-labelled testis surfaces retain supplied reduced geometry, source normals and ordered triangles with documented axis/unit conversion.</p><p>The constructed male reference supplies gross anatomy. Seminiferous tubules, Sertoli and germ cells, interstitial tissue and Leydig cells appear only in the separate teaching concept.</p><button id="l-follow" class="primary-button">Explore testicular tissue & cells →</button>${reportLink(null)}`;$('l-follow').onclick=()=>go({stage:'micro'});return;}
 $('l-detail').innerHTML=`<span class="eyebrow">${r.reference.toUpperCase()} BODYPARTS3D · ${esc(LABELS[r.group].toUpperCase())}</span><h2>${esc(r.name)}</h2><p>${esc(r.summary)}</p>${r.labelNote?`<p class="u-label-note">${esc(r.labelNote)}</p>`:''}<div class="button-row"><button id="l-focus" class="primary-button" ${ready?'':'disabled'}>Focus</button><button id="l-isolate" class="secondary-button" aria-pressed="${!!viewer?.isolated}" ${ready?'':'disabled'}>${viewer?.isolated?'Show context':'Isolate'}</button><button id="l-hide" class="secondary-button">Hide</button></div><button id="l-micro-link" class="text-button">Continue to the separate cell schematic →</button>${state.level==='detail'?'<p class="small-note">All source positions, normals and ordered triangles are retained through the documented axis/unit conversion and Float32 representation. No extra reduction, repair, tissue thickness, measured volume, sperm output or fertility is inferred.</p>':''}<dl class="metadata"><div><dt>Original object</dt><dd>${esc(r.sourceName)}</dd></div><div><dt>Source label / ontologyid</dt><dd>${esc(r.sourceLabel)} · ${esc(r.sourceConcept)}</dd></div><div><dt>Source element</dt><dd>${r.sourceMesh}</dd></div><div><dt>Retained geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div></dl><details class="u-source-record"><summary>Sources & original fields</summary><p class="small-note">Original OBJ header and current licence are retained in the source packet.</p>${r.sources.map(sourceCard).join('')}<a class="text-button" href="${esc(evidence.archive.url)}" target="_blank" rel="noopener">Upstream OBJ archive ↗</a><p class="small-note">Source member: ${esc(r.sourceFile)} · exact retained SHA256: ${esc(r.sourceSHA256)}</p></details>${reportLink(r.id)}`;
 $('l-focus').onclick=()=>{if(ready)viewer.focus();};$('l-isolate').onclick=()=>{if(ready){viewer.isolate(!viewer.isolated);renderDetail();}};$('l-hide').onclick=()=>{go(hideRecord(state,r.id,records));announce(r.name+' hidden.');};$('l-micro-link').onclick=()=>go({stage:'micro'});
}
function renderMap(){
 $('l-route-counter').textContent=part().step+' / '+testisParts.length;$('l-map').innerHTML=testisMap();
 $('l-map').querySelectorAll('[data-part]').forEach(el=>{el.classList.toggle('selected',el.dataset.part===state.part);el.setAttribute('aria-pressed',String(el.dataset.part===state.part));el.onclick=()=>{const id=el.dataset.part;choosePart(id);$('l-map').querySelector(`[data-part="${id}"]`)?.focus({preventScroll:true});};el.onkeydown=e=>{if(['Enter',' '].includes(e.key)){e.preventDefault();el.dispatchEvent(new MouseEvent('click'));}};});
 const index=testisParts.indexOf(part());$('l-previous').onclick=()=>choosePart(testisParts[(index-1+testisParts.length)%testisParts.length].id);$('l-next').onclick=()=>choosePart(testisParts[(index+1)%testisParts.length].id);
}
function renderSaved(){const h=encodeTestis(state),active=saved.includes(h);$('l-save').setAttribute('aria-pressed',String(active));$('l-save').textContent=active?'★ Saved view':'☆ Save view';$('l-saved-count').textContent=saved.length;$('l-saved-list').innerHTML=saved.map(h=>{const s=parseTestis(h,records),r=records.find(r=>r.id===s.selected),p=testisParts.find(p=>p.id===s.part);return `<a href="${esc(h)}">${esc(s.stage==='micro'?p.name:r?.name||'Testis source study')} · ${s.reference}</a>`;}).join('');}
function renderEvidence(){
 $('l-evidence-body').innerHTML=`<h3>What this packet supplies</h3>${evidence.limitations.map(x=>`<p>${esc(x)}</p>`).join('')}<h3>Preserved payloads and display changes</h3>${evidence.transformations.map(x=>`<p>${esc(x)}</p>`).join('')}<h3>Sources</h3><div class="source-list">${sources.map(s=>sourceCard(s.id)).join('')}</div><div class="download-links"><a href="data/testis-evidence.json">Geometry & source record</a><a href="data/testis-check.json">Engineering checks</a><a href="data/testis-browser-check.json">Scoped browser inspection</a><a href="sources/bp3d-testis/audit.json">Source object audit</a><a href="sources/bp3d-testis/availability.json">Bounded source coverage</a><a href="sources/bp3d-testis/CREDIT.md">Attribution & changes</a></div>`;
}
$('l-help').onclick=()=>$('l-help-dialog').showModal();$('l-close-help').onclick=()=>$('l-help-dialog').close();$('l-retry').onclick=()=>location.reload();
async function start(){try{
 [records,evidence,sources]=await Promise.all(['testis','testis-evidence','testis-sources'].map(async f=>{const r=await fetch('data/'+f+'.json');if(!r.ok)throw Error('Source register unavailable');return r.json();}));state=parseTestis(location.hash,records);saved=[...new Set(saved.map(h=>encodeTestis(parseTestis(h,records))))];
 document.querySelectorAll('[data-reference]').forEach(b=>b.onclick=()=>{const old=chosen();go(switchReference(state,b.dataset.reference,records),{frame:true});announce(old&&!state.selected?'Reference changed. This qualified or unmatched source object has no unambiguous counterpart; selection cleared.':'Reference changed. The source coordinates remain separate.');});
 document.querySelectorAll('[data-view]').forEach(b=>b.onclick=()=>go({...preset(b.dataset.view,state.reference,records),level:state.level,part:state.part},{frame:true}));document.querySelectorAll('[data-level]').forEach(b=>b.onclick=()=>{go({level:b.dataset.level});document.querySelector(`[data-level="${state.level}"]`)?.focus({preventScroll:true});});$('l-search').oninput=renderList;
 $('l-copy').onclick=async()=>{try{await navigator.clipboard.writeText(new URL('testis.html'+encodeTestis(state),location.href).href);toast('Reference, study, selection and visibility link copied. Orbit and isolation are not saved.');}catch{toast('Copy the current browser address for this view.');}};
 $('l-save').onclick=()=>{const h=encodeTestis(state);saved=saved.includes(h)?saved.filter(x=>x!==h):[h,...saved].slice(0,60);try{localStorage.setItem('human-atlas-testis-views-v1',JSON.stringify(saved));toast('Saved views updated in this browser.');}catch{toast('Kept for this session; browser storage is unavailable.');}renderSaved();};
 for(const [id,action] of [['l-front',()=>viewer.orient(false)],['l-back',()=>viewer.orient(true)],['l-plus',()=>viewer.zoom(.8)],['l-minus',()=>viewer.zoom(1.25)],['l-frame',()=>{viewer.reset();renderDetail();}],['l-fit',()=>viewer.frameStudy(true)]])$(id).onclick=()=>{if(ready)action();};
 $('l-list').onkeydown=e=>{if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return;const b=[...$('l-list').querySelectorAll('button')];if(!b.length)return;const i=b.indexOf(document.activeElement),n=e.key==='Home'?0:e.key==='End'?b.length-1:Math.max(0,Math.min(b.length-1,i+(e.key==='ArrowDown'?1:-1)));e.preventDefault();b[n].focus();};
 document.addEventListener('keydown',e=>{if(['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey||$('l-help-dialog').open)return;if(e.key==='/'&&state.stage==='anatomy'){e.preventDefault();$('l-search').focus();}if(e.key.toLowerCase()==='r'&&ready){viewer.reset();renderDetail();}if(e.key==='Escape'){if(viewer)viewer.isolated=false;go({selected:null});}});
 window.addEventListener('hashchange',()=>{const next=parseTestis(location.hash,records);frameRequested=next.reference!==state.reference||next.stage!==state.stage;state=next;if(viewer)viewer.isolated=false;render();});window.addEventListener('pagehide',dropViewer);$('viewer').addEventListener('atlas-error',()=>{ready=false;showError('The graphics context was interrupted. Reload to restore it.');renderDetail();});renderEvidence();render();
 }catch{showError('The source register could not load. Reload to retry.');$('l-title').textContent='Study data unavailable';$('l-intro').textContent='The source and evidence records remain linked below.';}}
start();
