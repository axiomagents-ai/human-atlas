import {GROUPS,LABELS,COLOURS,VIEWS,normaliseShoulder,parseShoulder,encodeShoulder,recordVisible,setGroup,hideRecord,preset} from './shoulder-state.js';
import {matchesQuery} from './state.js';
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let records=[],evidence,sources=[],state,viewer,ready=false,tab='about',savedOnly=false,timer;
let bookmarks=new Set();
try{const values=JSON.parse(localStorage.getItem('human-atlas-shoulder-bookmarks-v1')||'[]');if(Array.isArray(values))bookmarks=new Set(values.filter(v=>typeof v==='string'));}catch{}
const selected=()=>records.find(r=>r.id===state.selected);
function toast(message){$('toast').textContent=message;$('toast').classList.add('show');clearTimeout(timer);timer=setTimeout(()=>$('toast').classList.remove('show'),3000);}
function sourceCard(id){const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section||'')}</small><p>${esc(s.use||'')}</p></div>`:'';}
function setState(value,{write=true,resetIsolation=false}={}){
  state=normaliseShoulder(value,records);
  if(viewer){if(resetIsolation)viewer.isolated=false;viewer.setView(state);}
  if(write)history.replaceState(null,'',encodeShoulder(state));render();
}
function pick(id){
  const r=records.find(r=>r.id===id);if(!r)return;
  const restore=document.activeElement?.dataset?.structure===id;
  tab='about';setState({...state,selected:id});
  if(restore)document.querySelector(`[data-structure="${id}"]`)?.focus({preventScroll:true});
  $('announcement').textContent=r.name+' selected. '+r.summary;
}
function study(name){
  if(!VIEWS.includes(name))return;
  tab='about';setState(preset(name,records),{resetIsolation:true});
  if(ready){viewer.frameStudy();viewer.orient(name.includes('posterior'));}
  $('announcement').textContent=name==='cuff'?'Four rotator-cuff muscle objects and bones visible; other muscle groups hidden. The camera frames the shoulder.':name==='deep-anterior'?'Both biceps brachii heads hidden; deeper anterior muscles remain in place.':name==='deep-posterior'?'Lateral and long triceps heads hidden; medial head remains in place.':['vessels','arteries','veins'].includes(name)?'Selected vessels and bones visible; muscles hidden. Use Fit all to inspect full source extents.':'Study view changed; source geometry remains in place.';
}
function renderGroups(){
  $('group-controls').innerHTML='<legend>VISIBLE GROUPS</legend>'+GROUPS.map(g=>`<label for="group-${g}"><input id="group-${g}" data-group="${g}" type="checkbox" ${state.groups.includes(g)?'checked':''}><span class="group-swatch" style="background:#${COLOURS[g].toString(16)}"></span><span>${LABELS[g]}</span><small>${records.filter(r=>r.group===g).length}</small></label>`).join('');
  $('group-controls').querySelectorAll('[data-group]').forEach(b=>b.onchange=()=>{setState(setGroup(state,b.dataset.group,b.checked,records));$('group-'+b.dataset.group).focus({preventScroll:true});});
  if(state.hidden.length){const b=document.createElement('button');b.className='thigh-restore';b.textContent=`Restore ${state.hidden.length} individually hidden objects`;b.onclick=()=>{setState({...state,hidden:[]});$('group-controls').querySelector('input').focus({preventScroll:true});};$('group-controls').append(b);}
}
function renderList(){
  const list=records.filter(r=>matchesQuery(r,$('search').value)&&(!savedOnly||bookmarks.has(r.id)));
  $('list-count').textContent=list.length+' entries';
  $('structure-list').innerHTML=list.length?GROUPS.map(g=>{const members=list.filter(r=>r.group===g);return members.length?`<div class="list-group-title">${LABELS[g]}</div>${members.map(r=>`<button class="structure-item ${state.selected===r.id?'selected':''}" data-structure="${r.id}" aria-pressed="${state.selected===r.id}"><span class="item-dot" style="background:#${COLOURS[g].toString(16)}"></span><span>${esc(r.name)}${!recordVisible(r,state)?'<small>Hidden · select to reveal</small>':r.kind!=='muscle'&&r.parentMuscle?`<small>Part of ${esc(r.parentMuscle)}</small>`:''}</span><span class="item-arrow">${bookmarks.has(r.id)?'★':'›'}</span></button>`).join('')}`:'';}).join(''):'<p class="empty-state">No entries match. Clear the search or bookmark filter.</p>';
  $('structure-list').querySelectorAll('[data-structure]').forEach(b=>b.onclick=()=>pick(b.dataset.structure));
}
function audit(){return `<details class="thigh-audit"><summary>Coverage and representation</summary>${evidence.coverage.map(p=>`<p>${esc(p)}</p>`).join('')}<p>Teaching colours separate groups, not measured fascial boundaries. Source geometry combines MRI-based reconstruction and anatomical modelling.</p><a href="data/shoulder-evidence.json" target="_blank" rel="noopener">Full source and coverage record ↗</a></details>`;}
function renderDetail(){
  const r=selected();
  if(!r){
    const vascular=['vessels','arteries','veins'].includes(state.view);
    $('detail-content').innerHTML=`<p class="detail-kicker">RIGHT SHOULDER & UPPER ARM</p><h2 class="detail-title">${vascular?'Follow the selected<br>vessel routes.':'See what lies<br>beneath the deltoid.'}</h2><p class="detail-copy">${vascular?'Explore 11 arterial and eight venous selections in the same source frame. Select a vessel for its identity, usual anatomical relationships and full source extent.':'Reveal the four rotator-cuff muscles, compare muscle parts and heads, or explore selected arteries and veins around the shoulder and arm.'}</p><div class="thigh-study-links"><button data-study="vessels">Reveal the selected vessels<small>11 arteries and 8 veins, with skeletal context</small></button><button data-study="arteries">Follow the arterial routes<small>Subclavian, axillary and selected arm branches</small></button><button data-study="veins">Compare the venous routes<small>Deep and superficial source selections</small></button><button data-study="cuff">Reveal the rotator cuff<small>Four muscle objects, with skeletal context</small></button><button data-study="deep-anterior">Look beneath biceps brachii<small>Hide both selected heads</small></button><button data-study="deep-posterior">Inspect the medial triceps head<small>Hide the long and lateral heads</small></button><button data-example="shoulder-fma34680">Compare the deltoid parts<small>Three source parts belonging to one muscle</small></button></div>${vascular?'<p class="thigh-extent">This is a partial vessel study. Cephalic and basilic source objects extend beyond the upper arm. Fit all includes their full supplied geometry.</p>':''}<p class="review-note">Source-linked research draft. Independent anatomical and final-browser review remain open.</p>${audit()}${sourceCard('bodyparts3d')}`;
    $('detail-content').querySelectorAll('[data-study]').forEach(b=>b.onclick=()=>study(b.dataset.study));
    $('detail-content').querySelectorAll('[data-example]').forEach(b=>b.onclick=()=>{study('overview');pick(b.dataset.example);});return;
  }
  const family=r.relatedParts.map(id=>records.find(x=>x.id===id));
  const about=`<p class="detail-copy">${esc(r.summary)}</p><dl class="metadata"><div><dt>Reference / side</dt><dd>BodyParts3D male · right</dd></div><div><dt>Selection</dt><dd>${esc(r.kind)}</dd></div>${r.parentMuscle?`<div><dt>Named muscle</dt><dd>${esc(r.parentMuscle)}</dd></div>`:''}<div><dt>Teaching group</dt><dd>${LABELS[r.group]}</dd></div></dl><div class="button-row"><button id="focus-selection" class="primary-button" ${ready?'':'disabled'}>Focus</button><button id="isolate-selection" class="secondary-button" aria-pressed="${!!viewer?.isolated}" ${ready?'':'disabled'}>${viewer?.isolated?'Show context':'Isolate'}</button></div><div class="button-row"><button id="hide-selection" class="secondary-button">Hide this structure</button></div>
    ${family.length?`<div class="shoulder-family"><span class="eyebrow">PARTS OF ONE NAMED MUSCLE</span><p>Other source selections belonging to ${esc(r.parentMuscle)}:</p>${family.map(x=>`<button data-related="${x.id}">${esc(x.name)} →</button>`).join('')}</div>`:''}
    ${r.group==='cuff'?'<p class="shoulder-cuff-note">One of four rotator-cuff muscles. The group links muscle identities; it does not resolve the complete tendon insertion, capsule or joint.</p><button class="text-button" id="cuff-view">Reveal all four cuff muscles →</button>':''}
    ${r.sourceConcept==='FMA32551'?'<p class="shoulder-cuff-note">Teres major is kept outside the rotator-cuff group. Compare it with teres minor using the source list.</p>':''}
    ${r.sourceConcept==='FMA37668'?'<button class="text-button" id="deep-anterior">Reveal the deep anterior view →</button>':''}
    ${r.sourceConcept==='FMA37695'?'<button class="text-button" id="deep-posterior">Reveal the deep posterior view →</button>':''}
    ${r.extentNote?`<p class="thigh-extent">${esc(r.extentNote)}</p><p class="small-note">${esc(r.representationNote)}</p>`:''}
    ${(r.routeLinks||[]).length?`<div class="thigh-route-links" aria-label="Related vessel routes">${r.routeLinks.map(link=>`<button data-related="${esc(link.target)}"><small>${esc(link.label)}</small>${esc(records.find(x=>x.id===link.target)?.name)} →</button>`).join('')}</div>`:''}
    ${r.routeNote?`<p class="small-note">${esc(r.routeNote)}</p>`:''}
    ${r.sourceMeshes.length>1?'<p class="small-note">Two original surface packets belong to this one named artery. Both are retained without a synthetic connecting surface.</p>':''}
    ${r.boneId?`<a class="text-button" href="index.html#body=male&amp;layer=skeleton&amp;scene=bones&amp;structure=${r.boneId}">Open this bone in the individual skeleton ↗</a><p class="small-note">The source position and triangle payloads match this regional bone exactly.</p>`:''}
    <p class="review-note">Draft · expert reviewer not assigned.</p>${audit()}`;
  const refs=`${r.sources.map(sourceCard).join('')}<dl class="metadata"><div><dt>Exact source name</dt><dd>${esc(r.sourceName)}</dd></div><div><dt>Ontology class</dt><dd>${esc(r.sourceClassName)} · ${esc(r.sourceClass)}</dd></div><div><dt>Concept / source file</dt><dd>${esc(r.sourceConcept)} · ${esc(r.sourceMeshes.join(', '))}</dd></div><div><dt>Retained geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div><div><dt>Version / review</dt><dd>${esc(r.contentVersion)} · draft</dd></div></dl><p class="small-note">All source positions and ordered triangles are retained after the existing skeleton's unit/axis conversion. Shading normals and display colours change. No tendon footprint, vessel junction or anatomical boundary is invented.</p><p class="small-note">${esc(evidence.legacyNotice)}</p><div class="download-links"><a href="data/shoulder-source-check.json" target="_blank" rel="noopener">Original-source comparison</a><a href="data/shoulder-evidence.json" target="_blank" rel="noopener">Provenance and limits</a>${r.sourceMeshes.map(fid=>`<a href="sources/bp3d-shoulder/${esc(fid)}.obj" target="_blank" rel="noopener">Original source ${esc(fid)}</a>`).join('')}</div>`;
  $('detail-content').innerHTML=`<p class="detail-kicker">RIGHT SIDE · ${esc(r.kind.toUpperCase())}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button id="bookmark" class="bookmark-button" aria-pressed="${bookmarks.has(r.id)}" aria-label="${bookmarks.has(r.id)?'Remove':'Add'} bookmark">${bookmarks.has(r.id)?'★':'☆'}</button></div><div class="detail-tabs" role="tablist" aria-label="Structure information"><button id="about-tab" role="tab" aria-selected="${tab==='about'}" class="${tab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${tab==='sources'}" class="${tab==='sources'?'active':''}">Sources</button></div><div role="tabpanel" aria-labelledby="${tab}-tab">${tab==='about'?about:refs}</div>`;
  ['about','sources'].forEach(t=>$(t+'-tab').onclick=()=>{tab=t;renderDetail();$(t+'-tab').focus({preventScroll:true});});
  $('bookmark').onclick=()=>{if(bookmarks.has(r.id))bookmarks.delete(r.id);else bookmarks.add(r.id);try{localStorage.setItem('human-atlas-shoulder-bookmarks-v1',JSON.stringify([...bookmarks]));toast('Bookmarks updated in this browser');}catch{toast('Bookmark kept for this session; browser storage is unavailable.');}renderDetail();renderList();$('bookmark').focus({preventScroll:true});};
  $('focus-selection')?.addEventListener('click',()=>{if(ready)viewer.focus();});
  $('isolate-selection')?.addEventListener('click',()=>{if(ready){viewer.isolate(!viewer.isolated);renderDetail();$('isolate-selection').focus({preventScroll:true});}});
  $('hide-selection')?.addEventListener('click',()=>{setState(hideRecord(state,r.id,records));$('structure-list').focus({preventScroll:true});$('announcement').textContent=r.name+' hidden. Select its entry to reveal it.';});
  $('detail-content').querySelectorAll('[data-related]').forEach(b=>b.onclick=()=>{pick(b.dataset.related);$('detail-content').querySelector('h2').tabIndex=-1;$('detail-content').querySelector('h2').focus({preventScroll:true});});
  $('cuff-view')?.addEventListener('click',()=>{study('cuff');pick(r.id);});
  for(const name of ['deep-anterior','deep-posterior'])$(name)?.addEventListener('click',()=>{study(name);pick(r.id);});
}
function render(){
  renderGroups();renderList();renderDetail();const r=selected();$('selection-label').hidden=!r;$('selection-label').textContent=r?.name||'';$('empty-view').hidden=records.some(r=>recordVisible(r,state));
  $('view-context').textContent=state.view==='cuff'?'Shoulder framing · Fit all includes complete bones':['vessels','arteries','veins'].includes(state.view)?'Regional framing · Fit all includes full vessel extents':'Source geometry · camera framing does not cut meshes';
  document.querySelectorAll('[data-preset]').forEach(b=>b.setAttribute('aria-pressed',String(encodeShoulder({...state,selected:null})===encodeShoulder(preset(b.dataset.preset,records)))));
}
async function start(){
  $('retry-view').onclick=()=>location.reload();
  try{
    [records,evidence,sources]=await Promise.all(['shoulder','shoulder-evidence','shoulder-sources'].map(async name=>{const r=await fetch('data/'+name+'.json');if(!r.ok)throw new Error('Register unavailable');return r.json();}));
    state=parseShoulder(location.hash,records);render();
    $('search').oninput=renderList;$('saved-filter').onclick=()=>{savedOnly=!savedOnly;$('saved-filter').setAttribute('aria-pressed',String(savedOnly));renderList();};
    document.querySelectorAll('[data-preset]').forEach(b=>b.onclick=()=>study(b.dataset.preset));
    $('help-button').onclick=()=>$('help-dialog').showModal();$('close-help').onclick=()=>$('help-dialog').close();$('retry-view').onclick=()=>location.reload();
    $('copy-view').onclick=async()=>{try{await navigator.clipboard.writeText(location.origin+location.pathname+encodeShoulder(state));toast('Selection, visibility and study link copied. Camera angle is not saved.');}catch{toast('Copy the current address from the browser.');}};
    $('front-view').onclick=()=>{if(ready)viewer.orient(false);};$('back-view').onclick=()=>{if(ready)viewer.orient(true);};$('zoom-in').onclick=()=>{if(ready)viewer.zoom(.8);};$('zoom-out').onclick=()=>{if(ready)viewer.zoom(1.25);};
    $('reset-view').onclick=()=>{if(ready){viewer.reset();renderDetail();}};$('fit-all').onclick=()=>{if(ready)viewer.frameStudy(true);};
    $('structure-list').onkeydown=e=>{if(!['ArrowDown','ArrowUp','Home','End'].includes(e.key))return;const list=[...$('structure-list').querySelectorAll('button')];if(!list.length)return;const i=list.indexOf(document.activeElement),n=e.key==='Home'?0:e.key==='End'?list.length-1:Math.max(0,Math.min(list.length-1,i+(e.key==='ArrowDown'?1:-1)));e.preventDefault();list[n].focus();};
    document.addEventListener('keydown',e=>{if(['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey||$('help-dialog').open)return;if(e.key==='/'){e.preventDefault();$('search').focus();}if(e.key.toLowerCase()==='r'&&ready){viewer.reset();renderDetail();}if(e.key==='Escape')setState({...state,selected:null},{resetIsolation:true});});
    window.addEventListener('hashchange',()=>{setState(parseShoulder(location.hash,records),{write:false,resetIsolation:true});if(ready){viewer.frameStudy();viewer.orient(state.view.includes('posterior'));}});
    $('viewer').addEventListener('atlas-error',()=>{ready=false;showError('The graphics context was interrupted. Reload to restore it.');renderDetail();});
    try{
      const {ShoulderViewer}=await import('./shoulder-viewer.js');
      viewer=new ShoulderViewer($('viewer'),{assets:[evidence.asset],onPick:pick,onOrientation:t=>$('orientation-label').textContent=t,onReady:m=>$('asset-status').textContent=(m.bytes/1e6).toFixed(2)+' MB · '+Math.round(m.triangles/1000)+'k triangles'});
      await viewer.loadShoulder(state);viewer.setView(state);viewer.orient(state.view.includes('posterior'));ready=true;$('viewer-loading').hidden=true;renderDetail();
    }catch{showError('This browser could not load the model or start WebGL 2. Names, explanations and sources remain available.');}
  }catch{showError('The structure register could not load. Reload the page to retry.');}
}
function showError(message){$('viewer-loading').hidden=true;$('viewer-error').hidden=false;$('viewer-error-detail').textContent=message;}
start();
