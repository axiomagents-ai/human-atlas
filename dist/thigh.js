import {GROUPS,LABELS,COLOURS,normaliseThigh,parseThigh,encodeThigh,recordVisible,setGroup,hideRecord,preset} from './thigh-state.js';
import {matchesQuery} from './state.js';
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let records=[], evidence, sources=[], state, viewer, ready=false, tab='about', savedOnly=false, toastTimer;
let bookmarks=new Set();
try{const value=JSON.parse(localStorage.getItem('human-atlas-thigh-bookmarks-v1')||'[]');if(Array.isArray(value))bookmarks=new Set(value.filter(x=>typeof x==='string'));}catch{}
const selected=()=>records.find(r=>r.id===state.selected);
function toast(text){$('toast').textContent=text;$('toast').classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').classList.remove('show'),3200);}
function sourceCard(id){const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section||'')}</small><p>${esc(s.use||'')}</p></div>`:'';}
function setState(value,{write=true,resetIsolation=false}={}){
  state=normaliseThigh(value,records);
  if(viewer){if(resetIsolation)viewer.isolated=false;viewer.setView(state);}
  if(write)history.replaceState(null,'',encodeThigh(state));
  render();
}
function pick(id){
  const r=records.find(r=>r.id===id);if(!r)return;
  const restore=document.activeElement?.dataset?.structure===id;
  tab='about';setState({...state,selected:id});
  if(restore)document.querySelector(`[data-structure="${id}"]`)?.focus({preventScroll:true});
  $('announcement').textContent=r.name+' selected. '+r.summary;
}
function study(name){
  tab='about';setState(preset(name,records),{resetIsolation:true});
  if(ready){viewer.frameRegion();viewer.orient(name==='posterior');}
  $('announcement').textContent=name==='deep'?'Rectus femoris and sartorius hidden. Other anterior muscles and bones remain visible.':['vessels','arteries','veins'].includes(name)?'Selected vessel groups and bones visible; muscle groups hidden. Use Fit all for full supplied vessel extents.':'Study view changed. Geometry remains in source positions.';
}
function renderGroups(){
  $('group-controls').innerHTML='<legend>VISIBLE GROUPS</legend>'+GROUPS.map(g=>`<label for="group-${g}"><input id="group-${g}" type="checkbox" data-group="${g}" ${state.groups.includes(g)?'checked':''}><span class="group-swatch" style="background:#${COLOURS[g].toString(16)}"></span><span>${LABELS[g]}</span><small>${records.filter(r=>r.group===g).length}</small></label>`).join('');
  $('group-controls').querySelectorAll('[data-group]').forEach(b=>b.addEventListener('change',()=>{
    const g=b.dataset.group;setState(setGroup(state,g,b.checked,records));$('group-'+g).focus({preventScroll:true});
  }));
  if(state.hidden.length){
    const b=document.createElement('button');b.className='thigh-restore';b.textContent=`Restore ${state.hidden.length} individually hidden object${state.hidden.length===1?'':'s'}`;
    b.addEventListener('click',()=>{setState({...state,hidden:[]});$('group-controls').querySelector('input').focus({preventScroll:true});});$('group-controls').append(b);
  }
}
function renderList(){
  const value=records.filter(r=>matchesQuery(r,$('search').value)&&(!savedOnly||bookmarks.has(r.id)));
  $('list-count').textContent=value.length+' entries';
  $('structure-list').innerHTML=value.length?GROUPS.map(g=>{
    const list=value.filter(r=>r.group===g);return list.length?`<div class="list-group-title">${LABELS[g]}</div>${list.map(r=>`<button class="structure-item ${state.selected===r.id?'selected':''}" data-structure="${r.id}" aria-pressed="${state.selected===r.id}"><span class="item-dot" style="background:#${COLOURS[g].toString(16)}"></span><span>${esc(r.name)}${!recordVisible(r,state)?'<small>Hidden · select to reveal</small>':r.kind==='muscle head'?'<small>Part of biceps femoris</small>':''}</span><span class="item-arrow">${bookmarks.has(r.id)?'★':'›'}</span></button>`).join('')}`:'';
  }).join(''):'<p class="empty-state">No entries match. Clear the search or bookmark filter.</p>';
  $('structure-list').querySelectorAll('[data-structure]').forEach(b=>b.addEventListener('click',()=>pick(b.dataset.structure)));
}
function renderDetail(){
  const r=selected();
  const audit=`<details class="thigh-audit"><summary>Coverage and representation</summary><p>Fourteen muscle/head entries, twelve selected vessel objects and five bones share one source frame. Red and blue distinguish arteries and veins as teaching colours; list labels identify each type.</p><p>The source combines an MRI-based framework with anatomical modelling. It is not a raw scan. The vascular tree is partial. No separate deep femoral artery or medial circumflex femoral artery object is identified in the source element table. Nerves, fascia, tendon boundaries, vessel-wall layers and complete joint tissues remain outside this packet.</p><p>Primary dissection studies from 2024 and 2025 document variable arterial origins; this reconstruction is one reference. Educational route links do not establish precise vessel joins in this reconstruction. Independent medical and browser/device review remain open.</p><a href="data/thigh-evidence.json" target="_blank" rel="noopener">Full evidence record ↗</a></details>`;
  if(!r){
    $('detail-content').innerHTML=`<p class="detail-kicker">REGIONAL STUDY · RIGHT THIGH</p><h2 class="detail-title">Look beneath<br>the surface.</h2><p class="detail-copy">Explore muscles, selected arteries and veins around the right thigh. Hide muscle groups to see the routes beneath them, then restore the context without moving any structure.</p><div class="thigh-study-links"><button data-study="vessels">Reveal the selected vessels <small>Five arteries and seven veins, with bone context</small></button><button data-study="deep">Reveal the deep anterior view <small>Hide rectus femoris and sartorius</small></button><button data-example="thigh-fma45888">Compare the biceps femoris heads <small>Separate source entries for the long and short heads</small></button><button data-study="bones">See the skeletal context <small>Five bones from the same reference frame</small></button></div><p class="review-note">A source-linked research draft. Anatomical shape, wording and final rendering have not received independent medical approval.</p>${audit}${sourceCard('bodyparts3d')}<p class="small-note">Rotation and visibility are exploratory controls. No contraction, force, flexion range or joint mechanics is simulated.</p>`;
    $('detail-content').querySelectorAll('[data-study]').forEach(b=>b.addEventListener('click',()=>study(b.dataset.study)));
    $('detail-content').querySelectorAll('[data-example]').forEach(b=>b.addEventListener('click',()=>{study('posterior');pick(b.dataset.example);}));
    return;
  }
  const about=`<p class="detail-copy">${esc(r.summary)}</p><dl class="metadata"><div><dt>Side / reference</dt><dd>Right · BodyParts3D male</dd></div><div><dt>Selection</dt><dd>${esc(r.kind)}</dd></div><div><dt>Teaching group</dt><dd>${LABELS[r.group]}</dd></div></dl>
    <div class="button-row"><button class="primary-button" id="focus-selection" ${ready?'':'disabled'}>Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${!!viewer?.isolated}" ${ready?'':'disabled'}>${viewer?.isolated?'Show context':'Isolate'}</button></div><div class="button-row"><button class="secondary-button" id="hide-selection">Hide this structure</button></div>
    ${r.sourceConcept==='FMA45888'||r.sourceConcept==='FMA45891'?`<button class="text-button" id="other-head">Select the ${r.sourceConcept==='FMA45888'?'short':'long'} head →</button><p class="small-note">Two selectable heads belong to one biceps femoris muscle. No separate nerve geometry is included.</p>`:''}
    ${r.sourceConcept==='FMA38934'?'<button class="text-button" id="deep-view">Reveal the deep anterior view →</button>':''}
    ${r.overviewId?`<a class="text-button" href="index.html#body=male&amp;layer=skeleton&amp;structure=${r.overviewId}">Open this bone in the whole-body overview ↗</a>`:''}
    ${r.sourceConcept==='FMA22450'?'<p class="small-note">Pectineus is grouped here with medial/proximal muscles. Anatomical compartment classifications differ between teaching conventions.</p>':''}
    ${r.extentNote?`<p class="thigh-extent">${esc(r.extentNote)}</p><p class="small-note">${esc(r.representationNote)}</p>`:''}
    ${(r.routeLinks||[]).length?`<div class="thigh-route-links" aria-label="Related vessel routes">${r.routeLinks.map(link=>`<button data-route="${esc(link.target)}"><small>${esc(link.label)}</small>${esc(records.find(x=>x.id===link.target)?.name)} →</button>`).join('')}</div><p class="small-note">These links connect named educational relationships; the model does not resolve a continuous lumen or complete branch tree.</p>`:''}
    ${r.group==='vein'?'<p class="small-note">Blue is a teaching colour. The femoral vein belongs to the deep venous system; this atlas does not label it “superficial femoral vein”.</p>':''}
    <p class="review-note">Draft · expert review pending.</p>${audit}`;
  const refs=`${r.sources.map(sourceCard).join('')}<dl class="metadata"><div><dt>Exact source name</dt><dd>${esc(r.sourceName)}</dd></div><div><dt>Source ontology class</dt><dd>${esc(r.sourceClassName)} (${esc(r.sourceClass)})</dd></div><div><dt>Source concept / file</dt><dd>${esc(r.sourceConcept)} · ${esc(r.sourceMeshes.join(', '))}</dd></div><div><dt>Geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div><div><dt>Version / approval</dt><dd>0.6.0 · draft, no assigned reviewer</dd></div></dl><p class="small-note">All original positions and ordered triangles are retained after the same unit/axis conversion as the male skeleton. Display materials and shading normals change. Bone payloads match the existing detailed skeleton exactly.</p><p class="small-note">BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. The older notice in source OBJ comments is retained in the audit.</p><div class="download-links"><a href="data/thigh-source-check.json" target="_blank" rel="noopener">Source comparison</a><a href="data/thigh-evidence.json" target="_blank" rel="noopener">Provenance and limits</a><a href="sources/bp3d-thigh/${r.sourceMeshes[0]}.obj" target="_blank" rel="noopener">Original source object</a></div>`;
  $('detail-content').innerHTML=`<p class="detail-kicker">RIGHT THIGH · ${esc(r.kind.toUpperCase())}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarks.has(r.id)}" aria-label="${bookmarks.has(r.id)?'Remove':'Add'} bookmark">${bookmarks.has(r.id)?'★':'☆'}</button></div><div class="detail-tabs" role="tablist" aria-label="Structure information"><button id="about-tab" role="tab" aria-selected="${tab==='about'}" class="${tab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${tab==='sources'}" class="${tab==='sources'?'active':''}">Sources</button></div><div role="tabpanel" aria-labelledby="${tab}-tab">${tab==='about'?about:refs}</div>`;
  ['about','sources'].forEach(t=>$(t+'-tab').addEventListener('click',()=>{tab=t;renderDetail();$(t+'-tab').focus({preventScroll:true});}));
  $('bookmark').addEventListener('click',()=>{
    if(bookmarks.has(r.id))bookmarks.delete(r.id);else bookmarks.add(r.id);
    try{localStorage.setItem('human-atlas-thigh-bookmarks-v1',JSON.stringify([...bookmarks]));toast(bookmarks.has(r.id)?'Bookmarked in this browser':'Bookmark removed');}catch{toast('Bookmark kept for this session; browser storage is unavailable.');}
    renderDetail();renderList();$('bookmark').focus({preventScroll:true});
  });
  $('focus-selection')?.addEventListener('click',()=>{if(ready)viewer.focus();});
  $('isolate-selection')?.addEventListener('click',()=>{if(ready){viewer.isolate(!viewer.isolated);renderDetail();$('isolate-selection').focus({preventScroll:true});}});
  $('hide-selection')?.addEventListener('click',()=>{setState(hideRecord(state,r.id,records));$('structure-list').focus({preventScroll:true});$('announcement').textContent=r.name+' hidden. Select its entry to reveal it.';});
  $('other-head')?.addEventListener('click',()=>pick(r.sourceConcept==='FMA45888'?'thigh-fma45891':'thigh-fma45888'));
  $('deep-view')?.addEventListener('click',()=>{study('deep');pick(r.id);});
  $('detail-content').querySelectorAll('[data-route]').forEach(b=>b.addEventListener('click',()=>{study('vessels');pick(b.dataset.route);}));
}
function render(){
  renderGroups();renderList();renderDetail();
  const r=selected();$('selection-label').hidden=!r;$('selection-label').textContent=r?.name||'';
  $('empty-view').hidden=records.some(r=>recordVisible(r,state));
  document.querySelectorAll('[data-preset]').forEach(b=>b.setAttribute('aria-pressed',String(encodeThigh({...state,selected:null})===encodeThigh(preset(b.dataset.preset,records)))));
}
async function start(){
  try{
    [records,evidence,sources]=await Promise.all(['thigh','thigh-evidence','thigh-sources'].map(async x=>{const r=await fetch(`data/${x}.json`);if(!r.ok)throw new Error('Register unavailable');return r.json();}));
    state=parseThigh(location.hash,records);render();
    $('search').addEventListener('input',renderList);
    $('saved-filter').addEventListener('click',()=>{savedOnly=!savedOnly;$('saved-filter').setAttribute('aria-pressed',String(savedOnly));renderList();});
    document.querySelectorAll('[data-preset]').forEach(b=>b.addEventListener('click',()=>study(b.dataset.preset)));
    $('help-button').addEventListener('click',()=>$('help-dialog').showModal());$('close-help').addEventListener('click',()=>$('help-dialog').close());
    $('retry-view').addEventListener('click',()=>location.reload());
    $('copy-view').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(location.origin+location.pathname+encodeThigh(state));toast('Selection and visibility link copied. Camera angle is not saved.');}catch{toast('Copy the address from the browser.');}});
    $('front-view').addEventListener('click',()=>{if(ready)viewer.orient(false);});$('back-view').addEventListener('click',()=>{if(ready)viewer.orient(true);});
    $('zoom-in').addEventListener('click',()=>{if(ready)viewer.zoom(.8);});$('zoom-out').addEventListener('click',()=>{if(ready)viewer.zoom(1.25);});
    $('reset-view').addEventListener('click',()=>{if(ready){viewer.reset();renderDetail();}});$('fit-all').addEventListener('click',()=>{if(ready)viewer.frameRegion(true);});
    $('structure-list').addEventListener('keydown',e=>{
      if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return;
      const b=[...$('structure-list').querySelectorAll('button')];if(!b.length)return;
      const i=b.indexOf(document.activeElement),n=e.key==='Home'?0:e.key==='End'?b.length-1:e.key==='ArrowDown'?Math.min(i+1,b.length-1):Math.max(i-1,0);e.preventDefault();b[n].focus();
    });
    document.addEventListener('keydown',e=>{
      if(['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey||$('help-dialog').open)return;
      if(e.key==='/'){e.preventDefault();$('search').focus();}
      if(e.key.toLowerCase()==='r'&&ready){viewer.reset();renderDetail();}
      if(e.key==='Escape')setState({...state,selected:null},{resetIsolation:true});
    });
    window.addEventListener('hashchange',()=>setState(parseThigh(location.hash,records),{write:false,resetIsolation:true}));
    $('viewer').addEventListener('atlas-error',()=>{ready=false;showError('The graphics context was interrupted. Reload to restore it.');renderDetail();});
    try{
      const {ThighViewer}=await import('./thigh-viewer.js');
      viewer=new ThighViewer($('viewer'),{assets:[evidence.asset],onPick:pick,onOrientation:t=>$('orientation-label').textContent=t,
        onReady:m=>$('asset-status').textContent=(m.bytes/1e6).toFixed(2)+' MB · '+Math.round(m.triangles/1000)+'k triangles'});
      await viewer.loadThigh(state);viewer.setView(state);ready=true;$('viewer-loading').hidden=true;renderDetail();
    }catch{showError('This browser could not load the model or start WebGL 2. Names, visibility controls and sources remain available.');}
  }catch{showError('The structure register could not load. Reload the page to retry.');}
}
function showError(text){$('viewer-loading').hidden=true;$('viewer-error').hidden=false;$('viewer-error-detail').textContent=text;}
start();
