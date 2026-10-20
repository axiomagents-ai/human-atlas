import {GROUPS,LABELS,COLOURS,normaliseLimb,parseLimb,encodeLimb,recordVisible,setGroup,hideRecord,preset} from './limb-state.js';
import {matchesQuery} from './state.js';
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let records=[], evidence, sources=[], state, viewer, ready=false, tab='about', savedOnly=false, toastTimer;
let bookmarks=new Set();
try{const value=JSON.parse(localStorage.getItem('human-atlas-open3d-limb-bookmarks-v1')||'[]');if(Array.isArray(value))bookmarks=new Set(value.filter(x=>typeof x==='string'));}catch{}
const selected=()=>records.find(r=>r.id===state.selected);
function toast(text){$('toast').textContent=text;$('toast').classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').classList.remove('show'),3200);}
function sourceCard(id){const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section||'')}</small><p>${esc(s.use||'')}</p></div>`:'';}
function setState(value,{write=true,resetIsolation=false}={}){
  state=normaliseLimb(value,records);
  if(viewer){if(resetIsolation)viewer.isolated=false;viewer.setView(state);}
  if(write)history.replaceState(null,'',encodeLimb(state));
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
  if(ready){viewer.frameStudy();viewer.orient(name==='posterior');}
  $('announcement').textContent=name==='ligaments'?'Femur and patella hidden to reveal ACL, PCL and fibular collateral ligament.':name==='surfaces'?'Articular cartilage and main meniscal objects visible.':'Study view changed. All objects retain their original source positions.';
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
  const audit=`<details class="thigh-audit"><summary>Coverage and representation</summary><p>38 selected source objects: 12 nerve/segment/branch entries, five bones, eight muscle/head entries, four vessels and nine knee-tissue objects. Named branches are not counted as whole nerves.</p><p>This remodelled teaching reference is separate from the whole-body models. Only original right-sided objects are displayed. Upstream contributors reviewed source anatomy; they have not approved Human Atlas.</p><p>ACL, PCL and fibular collateral ligament are source ligament bodies. The medial-collateral and other capsule overlays are withheld. The complete joint requirement is still open.</p><p>Nerve paths and division levels vary between people. No innervation territory, fibre detail, blood flow or joint mechanics is simulated. Geometry uses the publisher’s compressed web export, with its original coordinate precision.</p><a href="data/limb-evidence.json" target="_blank" rel="noopener">Evidence and withheld selections ↗</a></details>`;
  if(!r){
    $('detail-content').innerHTML=`<p class="detail-kicker">SEPARATE REFERENCE · ORIGINAL RIGHT SIDE</p><h2 class="detail-title">Follow the nerves.<br>Look inside the knee.</h2><p class="detail-copy">Explore source-defined nerves in their own skeletal and muscular context. Then inspect selected cartilage, menisci and ligament bodies from this same reference.</p><div class="thigh-study-links"><button data-study="neurovascular">Nerves beside selected vessels <small>One source frame; plain teaching colours</small></button><button data-example="open3d-sciatic-nerve">Start at the sciatic nerve <small>Original right-sided source object</small></button><button data-study="ligaments">Reveal the knee ligaments <small>Hides the femur and patella</small></button><button data-study="surfaces">Inspect the joint surfaces <small>Three cartilage objects and two main meniscal objects</small></button></div><p class="review-note">Research draft · independent medical and device acceptance remain open.</p>${audit}${sourceCard('open3d-item')}`;
    $('detail-content').querySelectorAll('[data-study]').forEach(b=>b.addEventListener('click',()=>study(b.dataset.study)));
    $('detail-content').querySelectorAll('[data-example]').forEach(b=>b.addEventListener('click',()=>{study('nerves');pick(b.dataset.example);}));
    return;
  }
  const about=`<p class="detail-copy">${esc(r.summary)}</p><dl class="metadata"><div><dt>Side / reference</dt><dd>Right · Open3DModel teaching reference</dd></div><div><dt>Selection</dt><dd>${esc(r.kind)}</dd></div><div><dt>Teaching group</dt><dd>${LABELS[r.group]}</dd></div></dl>
    <div class="button-row"><button class="primary-button" id="focus-selection" ${ready?'':'disabled'}>Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${!!viewer?.isolated}" ${ready?'':'disabled'}>${viewer?.isolated?'Show context':'Isolate'}</button></div><div class="button-row"><button class="secondary-button" id="hide-selection">Hide this structure</button></div>
    ${r.compareId?`<button class="text-button" id="compare-selection">Select the other cruciate ligament →</button>`:''}
    <p class="thigh-extent">${esc(r.extentNote)}</p>${r.labelNote?`<p class="review-note">${esc(r.labelNote)}</p>`:''}
    ${r.group==='nerve'?'<p class="small-note">Yellow marks nerve geometry as a teaching colour. Named segments and branch groups remain distinct; skin supply territories are not mapped.</p>':''}
    <p class="review-note">Draft · expert review pending.</p>${audit}`;
  const refs=`${r.sources.map(sourceCard).join('')}<dl class="metadata"><div><dt>Exact source object</dt><dd>${esc(r.sourceName)}</dd></div><div><dt>Source node / mesh</dt><dd>${r.sourceNode} / ${r.sourceMesh}</dd></div><div><dt>Geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div><div><dt>Representation</dt><dd>${esc(r.representation)}</dd></div><div><dt>Content / review</dt><dd>${esc(r.contentVersion)} · draft, no assigned reviewer</dd></div></dl><p class="small-note">All decoded source positions, normals and ordered triangles are retained. No mirroring, registration or object movement is applied. Source texture maps are omitted; the derivative uses plain teaching colours.</p><p class="small-note">Open3D project / Jan Kooloos, Eungyeol Lee and colleagues. Geometry derivative and editable subset: CC BY-SA 4.0.</p><div class="download-links"><a href="sources/open3d-limb/CREDIT.md" target="_blank" rel="noopener">Attribution and changes</a><a href="sources/open3d-limb/selected-source.obj" download="human-atlas-open3d-selected-geometry.obj">Editable geometry</a><a href="data/limb-source-check.json" target="_blank" rel="noopener">Original-source comparison</a></div>`;
  $('detail-content').innerHTML=`<p class="detail-kicker">RIGHT LOWER LIMB · ${esc(r.kind.toUpperCase())}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarks.has(r.id)}" aria-label="${bookmarks.has(r.id)?'Remove':'Add'} bookmark">${bookmarks.has(r.id)?'★':'☆'}</button></div><div class="detail-tabs" role="tablist" aria-label="Structure information"><button id="about-tab" role="tab" aria-selected="${tab==='about'}" class="${tab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${tab==='sources'}" class="${tab==='sources'?'active':''}">Sources</button></div><div role="tabpanel" aria-labelledby="${tab}-tab">${tab==='about'?about:refs}</div>`;
  ['about','sources'].forEach(t=>$(t+'-tab').addEventListener('click',()=>{tab=t;renderDetail();$(t+'-tab').focus({preventScroll:true});}));
  $('bookmark').addEventListener('click',()=>{
    if(bookmarks.has(r.id))bookmarks.delete(r.id);else bookmarks.add(r.id);
    try{localStorage.setItem('human-atlas-open3d-limb-bookmarks-v1',JSON.stringify([...bookmarks]));toast(bookmarks.has(r.id)?'Bookmarked in this browser':'Bookmark removed');}catch{toast('Bookmark kept for this session; browser storage is unavailable.');}
    renderDetail();renderList();$('bookmark').focus({preventScroll:true});
  });
  $('focus-selection')?.addEventListener('click',()=>{if(ready)viewer.focus();});
  $('isolate-selection')?.addEventListener('click',()=>{if(ready){viewer.isolate(!viewer.isolated);renderDetail();$('isolate-selection').focus({preventScroll:true});}});
  $('hide-selection')?.addEventListener('click',()=>{setState(hideRecord(state,r.id,records));$('structure-list').focus({preventScroll:true});$('announcement').textContent=r.name+' hidden. Select its entry to reveal it.';});
  $('compare-selection')?.addEventListener('click',()=>{study('ligaments');pick(r.compareId);});
}
function render(){
  renderGroups();renderList();renderDetail();
  const r=selected();$('selection-label').hidden=!r;$('selection-label').textContent=r?.name||'';
  $('empty-view').hidden=records.some(r=>recordVisible(r,state));
  document.querySelectorAll('[data-preset]').forEach(b=>b.setAttribute('aria-pressed',String(encodeLimb({...state,selected:null})===encodeLimb(preset(b.dataset.preset,records)))));
}
async function start(){
  try{
    [records,evidence,sources]=await Promise.all(['limb','limb-evidence','limb-sources'].map(async x=>{const r=await fetch(`data/${x}.json`);if(!r.ok)throw new Error('Register unavailable');return r.json();}));
    state=parseLimb(location.hash,records);render();
    $('search').addEventListener('input',renderList);
    $('saved-filter').addEventListener('click',()=>{savedOnly=!savedOnly;$('saved-filter').setAttribute('aria-pressed',String(savedOnly));renderList();});
    document.querySelectorAll('[data-preset]').forEach(b=>b.addEventListener('click',()=>study(b.dataset.preset)));
    $('help-button').addEventListener('click',()=>$('help-dialog').showModal());$('close-help').addEventListener('click',()=>$('help-dialog').close());
    $('retry-view').addEventListener('click',()=>location.reload());
    $('copy-view').addEventListener('click',async()=>{try{await navigator.clipboard.writeText(location.origin+location.pathname+encodeLimb(state));toast('Selection and visibility link copied. Camera angle is not saved.');}catch{toast('Copy the address from the browser.');}});
    $('front-view').addEventListener('click',()=>{if(ready)viewer.orient(false);});$('back-view').addEventListener('click',()=>{if(ready)viewer.orient(true);});
    $('zoom-in').addEventListener('click',()=>{if(ready)viewer.zoom(.8);});$('zoom-out').addEventListener('click',()=>{if(ready)viewer.zoom(1.25);});
    $('reset-view').addEventListener('click',()=>{if(ready){viewer.reset();renderDetail();}});$('fit-all').addEventListener('click',()=>{if(ready)viewer.frameStudy(true);});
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
    window.addEventListener('hashchange',()=>setState(parseLimb(location.hash,records),{write:false,resetIsolation:true}));
    $('viewer').addEventListener('atlas-error',()=>{ready=false;showError('The graphics context was interrupted. Reload to restore it.');renderDetail();});
    try{
      const {LimbViewer}=await import('./limb-viewer.js');
      viewer=new LimbViewer($('viewer'),{assets:[evidence.asset],onPick:pick,onOrientation:t=>$('orientation-label').textContent=t,
        onReady:m=>$('asset-status').textContent=(m.bytes/1e6).toFixed(2)+' MB · '+Math.round(m.triangles/1000)+'k triangles'});
      await viewer.loadLimb(state);viewer.setView(state);ready=true;$('viewer-loading').hidden=true;renderDetail();
    }catch{showError('This browser could not load the model or start WebGL 2. Names, visibility controls and sources remain available.');}
  }catch{showError('The structure register could not load. Reload the page to retry.');}
}
function showError(text){$('viewer-loading').hidden=true;$('viewer-error').hidden=false;$('viewer-error-detail').textContent=text;}
start();
