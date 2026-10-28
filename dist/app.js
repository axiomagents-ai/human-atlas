import { parseView, encodeView, matchesQuery, canPublish } from './state.js';
import { renderLowerDetail, normaliseLowerSelection, selectedLandmark } from './lower-body.js';
import { VisionPath } from './pathway.js';
import { isVisionHash, normalisePath, encodePath } from './pathway-data.js';
import { coverageCounts, isModelled, modelSelectionId, normaliseBodyView, switchReference, renderMissingDetail } from './coverage.js';
import { normaliseBonesSelection, bonesForView, overviewForBone, renderBonesDetail } from './male-bones.js';
import { normaliseKneeSelection, setKneeTissue, renderKneeControls, renderKneeDetail } from './knee.js';
import { bonePathHref } from './bone-tissue-data.js';

const $ = id => document.getElementById(id);
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let visionPath;
let data, sources, assets, eye, lower, bones, knee, provenance, viewer, state, selectedTab='about', page='explore';
let loadTicket=0, savedOnly=false, toastTimer, previousBodyView=null, currentLoad=false, sessionMetrics=null, graphicsLost=false;
let bookmarks=new Set();
try { const stored=JSON.parse(localStorage.getItem('human-atlas-bookmarks-v1') || '[]');if(Array.isArray(stored))bookmarks=new Set(stored.filter(x=>typeof x==='string')); } catch {}
const allIds = new Set();

function toast(message) {
  $('toast').textContent=message;$('toast').classList.add('show');
  clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').classList.remove('show'),3200);
}
function announce(message){$('announcement').textContent=message;}
function updateHash(){history.replaceState(null,'',encodeView(state));}
function sourceById(id){return sources.find(s=>s.id===id);}
function sourceCard(id){
  const s=sourceById(id);if(!s)return '';
  return `<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">${esc(s.title)} ↗</a><small>${esc(s.section)}</small><p>${esc(s.use)}</p><small>Accessed ${esc(s.accessed)}${s.license?' · '+esc(s.license):''}</small></div>`;
}
function activeRecords(){return state.scene==='eye'?eye:state.scene==='lower-body'?lower:state.scene==='bones'?bonesForView(state,bones):state.scene==='knee'?knee:data;}
function selectedRecord(){return activeRecords().find(r=>r.id===state.selected);}
function applyModelSelection(){
  if(!viewer)return;
  const id=modelSelectionId(state,activeRecords());
  if(!id&&viewer.isolated)viewer.isolate(false);
  if(state.scene==='knee')viewer.setTissues(state.tissues);
  viewer.select(id);
}
function goPage(next){
  page=next;
  if(next!=='journey')visionPath?.leave();
  ['explore','journey','project'].forEach(p=>{$(p+'-page').hidden=p!==next;document.querySelector(`[data-page="${p}"]`).classList.toggle('active',p===next);});
  if(next==='project')renderProject();
  if(next==='journey')renderJourney();
  if(next==='explore')requestAnimationFrame(()=>viewer?.resize());
  if(next!=='explore')window.scrollTo({top:0,behavior:'instant'});
}

function renderShell(){
  const isEye=state.scene==='eye',isLower=state.scene==='lower-body',isBones=state.scene==='bones',isKnee=state.scene==='knee';
  const coverage=coverageCounts(data,state.body),missing=state.scene==='body'&&selectedRecord()&&!isModelled(state,selectedRecord());
  document.querySelectorAll('[data-body]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.body===state.body)));
  document.querySelectorAll('[data-layer]').forEach(b=>{
    const active=state.scene==='body'&&b.dataset.layer===state.layer;b.setAttribute('aria-pressed',String(active));b.classList.toggle('selected',active);
  });
  document.querySelector('.sidebar-heading h1').textContent=isEye?'Inside the eye':isLower?'Bones & landmarks':isBones?'Individual bones':isKnee?'Knee · tissues & gaps':'Explore anatomy';
  $('dataset-line').textContent=isEye?'HRA · isolated female left eye':isLower?'BMFToolkit · symmetrized female reference':isBones?'BodyParts3D 4.0 · male individual entries':isKnee?'HRA knee v1.1 · female left · regional':state.body==='male'?'BodyParts3D 4.0 · adult male reference':'HRA v1.3 · adult female reference';
  $('skeleton-note').textContent=state.body==='female'?'Selected regions only':'Bones & regional groups';
  $('stage-subtitle').textContent=isEye?'Female left-eye sample / geometry preview':isLower?'Female lower body / source-defined bones & landmarks':isBones?'Male reference / individual bone and sternum-part selections':isKnee?'Female left knee / regional geometry · no simulated motion':`${state.body==='male'?'Male':'Female'} reference / ${state.layer==='skin'?'external surface':state.body==='female'?'selected skeletal regions':'skeletal overview'}`;
  $('female-notice').hidden=isEye||state.body!=='female'||state.layer!=='skeleton';
  $('female-notice').innerHTML=isLower?'<b>Symmetrized source reference</b><span>Right-side bones mirrored by the authors. Joint soft tissues are not shown.</span>':isKnee?'<b>Partial knee sample · no complete ligaments</b><span>Attachment patches are not ligament bodies. Long-bone objects remain regional.</span>':'<b>Selected skeletal regions only</b><span>Spine, pelvis and patellae. Missing bones remain unmodelled.</span>';
  if(missing){
    $('female-notice').hidden=false;
    $('female-notice').innerHTML=`<b>${esc(selectedRecord().name)} · not modelled here</b><span>No geometry is selected. Open a separate reference in the information panel.</span>`;
  }
  $('lower-body-entry').setAttribute('aria-pressed',String(isLower));
  $('male-bones-entry').setAttribute('aria-pressed',String(isBones));
  $('knee-entry').setAttribute('aria-pressed',String(isKnee));
  renderKneeControls($('knee-controls'),state,knee,changeKneeTissue);
  $('front-view').title=$('front-view').ariaLabel=isKnee?'Source-frame front':'Anterior view';
  $('back-view').title=$('back-view').ariaLabel=isKnee?'Source-frame back':'Posterior view';
  $('coverage-caption').textContent=isEye?`${eye.length} source meshes · review pending`:isLower?`${lower.length} source meshes · 29 mapped landmarks`:isBones?`${bones.length} source entries · review pending`:isKnee?'6 tissue objects + 2 annotation patches · partial':`${coverage.modelled}/${coverage.total} modelled · ${coverage.missing} coverage gaps`;
  $('coverage-filter-row').hidden=state.scene!=='body';
  $('bones-scope').hidden=!isBones||!state.group;
  $('bones-scope-label').textContent=isBones&&state.group?`${data.find(r=>r.id===state.group)?.name||'Overview group'} · ${activeRecords().length} entries`:'';
  const currentRegion=$('region').value;
  const regions=[...new Set(activeRecords().map(r=>r.region||'Eye'))];
  $('region').innerHTML='<option value="all">All regions</option>'+regions.map(r=>`<option value="${esc(r)}">${esc(r)}</option>`).join('');
  if(regions.includes(currentRegion))$('region').value=currentRegion;
  renderList();renderDetail();renderBreadcrumb();
}

function renderList(){
  const q=$('search').value,region=$('region').value;
  const onlyModelled=state.scene==='body'&&$('coverage-filter').value==='modelled';
  const visible=activeRecords().filter(r=>matchesQuery(r,q)&&(region==='all'||(r.region||'Eye')===region)&&(!savedOnly||bookmarks.has(r.id))&&(!onlyModelled||isModelled(state,r)));
  const gaps=visible.filter(r=>!isModelled(state,r)).length;
  $('list-count').textContent=`${visible.length} entries${gaps?' · '+gaps+' gaps':''}`;
  const groups=new Map();
  visible.forEach(r=>{const key=r.region||'Eye';if(!groups.has(key))groups.set(key,[]);groups.get(key).push(r);});
  $('structure-list').innerHTML=visible.length?[...groups].map(([region,records])=>`<div class="list-group-title">${esc(region)}</div>${records.map(r=>`<button class="structure-item ${r.id===state.selected?'selected':''} ${isModelled(state,r)?'':'coverage-gap'}" data-structure="${esc(r.id)}" aria-pressed="${r.id===state.selected}"><span class="item-dot"></span><span>${esc(r.name)}${isModelled(state,r)?'':'<small class="gap-badge">Not modelled here</small>'}</span><span class="item-arrow" aria-hidden="true">${bookmarks.has(r.id)?'☆':'›'}</span></button>`).join('')}`).join(''):`<div class="empty-state">${onlyModelled?'No modelled structures match these filters. Choose “All entries + gaps” to include missing coverage.':savedOnly?'No bookmarks match this view. Select a structure and use ☆ to save it.':'No structures match. Try a common name such as “collarbone” or clear the region filter.'}</div>`;
  $('structure-list').querySelectorAll('[data-structure]').forEach(b=>{
    const record=activeRecords().find(r=>r.id===b.dataset.structure);
    if(state.scene==='knee'&&!state.tissues.includes(record.tissue))b.children[1].insertAdjacentHTML('beforeend','<small class="hidden-group-badge">Hidden group · select to show</small>');
    b.addEventListener('click',()=>select(b.dataset.structure));
  });
}

function renderBreadcrumb(){
  const r=selectedRecord(),pin=selectedLandmark(state,lower);
  $('crumb-detail').textContent=state.scene==='eye'?`/ Left eye${r?' / '+r.name:''}`:state.scene==='lower-body'?`/ Lower body${r?' / '+r.name:''}`:state.scene==='bones'?`/ Individual bones${r?' / '+r.name:''}`:state.scene==='knee'?`/ Left knee · partial${r?' / '+r.name:''}`:r?'/ '+r.name:'';
  $('selection-label').hidden=!r;$('selection-label').textContent=r?(r.name+(!isModelled(state,r)?' · not modelled here':pin?' · '+pin.label:'')):'';
}

const introDrawing='<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="48" opacity=".3"/><circle cx="60" cy="25" r="7"/><path d="M53 37q7-3 14 0l7 26-7 8-1 31m-13-31 1 31m-1-65-14 27m28-27 14 27M48 49h24M55 56v18m10-18v18"/><path d="M8 60h104M60 8v104" opacity=".2" stroke-dasharray="2 3"/><circle cx="60" cy="60" r="30" opacity=".2"/></svg>';

function appendBonePath(record){
  if(state.body==='male'&&['body','bones'].includes(state.scene)&&['FMA13322','FMA13395','FMA23130','FMA23464','FMA23467'].includes(record?.sourceConcept)){
    $('detail-content').insertAdjacentHTML('beforeend',`<a class="primary-button depth-button" style="display:block;text-decoration:none;margin-top:20px" href="shoulder.html#view=overview&structure=shoulder-${record.sourceConcept.toLowerCase()}">Explore shoulder & upper-arm anatomy →</a><p class="small-note">Uses the same BodyParts3D reference coordinates. This bone retains its complete source geometry.</p>`);
  }
  const origins=state.scene==='bones'?{'bone-fma24474':'bone-right','bone-fma24475':'bone-left'}:
    state.scene==='lower-body'?{'lower-femurr':'lower-right','lower-femurl':'lower-left'}:
    state.scene==='body'&&state.body==='male'?{'right-femur':'body-male-right','left-femur':'body-male-left'}:{};
  const origin=origins[record?.id];
  if(origin)$('detail-content').insertAdjacentHTML('beforeend',`<a class="primary-button depth-button" style="display:block;text-decoration:none;margin-top:20px" href="${bonePathHref(origin)}">Explore bone → tissue → cell</a><p class="small-note">Opens separate teaching diagrams and human research figures; not a measured section through this source mesh.</p>`);
}
function renderDetail(){
  const r=selectedRecord(),isEye=state.scene==='eye';
  if(state.scene==='knee'){
    renderKneeDetail($('detail-content'),{record:r,state,tab:selectedTab,bookmarked:bookmarks.has(r?.id),sourceCard,isolated:!!viewer?.isolated,
      onTab:tab=>{selectedTab=tab;renderDetail();$(tab+'-tab').focus({preventScroll:true});},onBookmark:()=>toggleBookmark(r.id),
      onFocus:()=>{if(viewer&&!currentLoad)viewer.focus();else toast('The 3D view is not ready yet.');},
      onIsolate:()=>{if(viewer&&!currentLoad){viewer.isolate(!viewer.isolated);renderDetail();}else toast('The 3D view is not ready yet.');},
      onFrame:all=>{if(viewer&&!currentLoad){viewer.frameKnee(all);renderDetail();}else toast('The 3D view is not ready yet.');},onReturn:returnBody});
    return;
  }
  if(state.scene==='bones'){
    renderBonesDetail($('detail-content'),{record:r,records:bones,state,tab:selectedTab,bookmarked:bookmarks.has(r?.id),sourceCard,isolated:!!viewer?.isolated,
      onSelect:async(id,clearScope=false)=>{if(clearScope){delete state.group;$('search').value='';$('region').value='all';}await select(id);},
      onTab:tab=>{selectedTab=tab;renderDetail();$(tab+'-tab').focus({preventScroll:true});},
      onBookmark:()=>toggleBookmark(r.id),
      onFocus:()=>{if(viewer&&!currentLoad)viewer.focus();else toast('The 3D view is not ready yet.');},
      onIsolate:()=>{if(viewer&&!currentLoad){viewer.isolate(!viewer.isolated);renderDetail();}else toast('The 3D view is not ready yet.');},
      onOverview:record=>record?openBoneOverview(record):returnBody(),onAll:showAllBones});
    appendBonePath(r);
    return;
  }
  if(r&&state.scene==='body'&&!isModelled(state,r)){
    renderMissingDetail($('detail-content'),{record:r,body:state.body,lower,bookmarked:bookmarks.has(r.id),sourceCard,
      onBookmark:()=>toggleBookmark(r.id),onReference:changeBody,onRegional:enterLower});
    return;
  }
  if(state.scene==='lower-body'){
    renderLowerDetail($('detail-content'),{record:r,state,tab:selectedTab,bookmarked:bookmarks.has(r?.id),sourceCard,
      onTab:tab=>{selectedTab=tab;renderDetail();$(tab+'-tab').focus({preventScroll:true});},onBookmark:()=>toggleBookmark(r.id),
      onFocus:()=>{if(viewer&&!currentLoad)viewer.focus();else toast('The 3D view is not ready yet.');},
      onIsolate:()=>{if(viewer&&!currentLoad){viewer.isolate(!viewer.isolated);renderDetail();}else toast('The 3D view is not ready yet.');},
      onLandmark:setLandmark,onReturn:returnBody,onSelect:select,isolated:!!viewer?.isolated});
    appendBonePath(r);
    return;
  }
  if(!r){
    $('detail-content').innerHTML=`<p class="detail-kicker">${isEye?'AN EARLY DEPTH EXPERIMENT':'THE HUMAN BODY, CONNECTED'}</p><h2 class="detail-title">${isEye?'A closer look.':'Every structure<br>has a story.'}</h2><p class="detail-intro">${isEye?'Explore a small selection of source-derived eye structures. This sample tests selection and an illustrative cutaway.':'Select a structure in the model or the list. Explore its shape, learn its name, and see the evidence behind it.'}</p><div class="detail-illustration">${introDrawing}<span>Begin with the whole.</span></div>${isEye?`<label class="cutaway-toggle"><input type="checkbox" id="cutaway" ${viewer?.cutaway?'checked':''}>Show illustrative cutaway</label><p class="small-note">Clipping reveals open mesh surfaces. This is a geometry preview, not a histological section. The retinal pathway connects separate tissue, cell and molecular views.</p>${sourceCard('hra')}<button class="primary-button" id="retina-path">Explore retinal tissue →</button><button class="secondary-button" id="return-body">← Return to the body</button>`:`<div class="tips"><div class="tip"><span>01</span><div><b>Find your bearings</b>Rotate the body, switch layers, or search by name.</div></div><div class="tip"><span>02</span><div><b>Look closer</b>Select a structure, then focus or isolate it.</div></div><div class="tip"><span>03</span><div><b>Follow the evidence</b>Open Sources for provenance and review status.</div></div></div><div class="next-card"><span class="eyebrow">NEXT DEPTH EXPERIMENT</span><h3>Through the eye.</h3><p>Explore the eye, then follow the retinal pathway into tissue, a rod cell and an experimental protein structure.</p><button class="text-button" id="detail-eye">Explore the eye sample ↗</button></div>`}`;
    $('retina-path')?.addEventListener('click',()=>enterPath());
    $('detail-eye')?.addEventListener('click',enterEye);$('return-body')?.addEventListener('click',returnBody);
    $('cutaway')?.addEventListener('change',e=>viewer?.setCutaway(e.target.checked));
    return;
  }
  const bookmarked=bookmarks.has(r.id);
  const sourceId=isEye||state.body==='female'?'hra':'bodyparts3d';
  const summary=isEye?(eyeSummaries[r.id]||'A named structure from the HRA left-eye reference. The final teaching presentation requires expert review.'):r.summary;
  $('detail-content').innerHTML=`<p class="detail-kicker">${isEye?'LEFT EYE · ORGAN SAMPLE':esc((r.region||'Body').toUpperCase())}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarked}" aria-label="${bookmarked?'Remove bookmark':'Bookmark structure'}">${bookmarked?'★':'☆'}</button></div><span class="structure-tag"><span class="dot"></span>${isEye?'HRA left-eye reference':r.layer==='skin'?'External surface':'Skeletal structure'}</span><div class="detail-tabs" role="tablist" aria-label="Structure details"><button id="about-tab" role="tab" aria-selected="${selectedTab==='about'}" class="${selectedTab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${selectedTab==='sources'}" class="${selectedTab==='sources'?'active':''}">Sources</button></div><div role="tabpanel">${selectedTab==='about'?`<p class="detail-copy">${esc(summary)}</p>${state.body==='female'&&r.femaleNote?`<p class="review-note">${esc(r.femaleNote)}</p>`:''}<dl class="metadata"><div><dt>Reference</dt><dd>${isEye?'HRA female · left eye':state.body==='male'?'BodyParts3D · male':'HRA · female'}</dd></div><div><dt>Representation</dt><dd>Reconstructed geometry</dd></div><div><dt>Side</dt><dd>${isEye?'Left':esc(r.side)}</dd></div><div><dt>Scale</dt><dd>${isEye?'Organ':'Gross anatomy'}</dd></div></dl><div class="button-row"><button class="primary-button" id="focus-selection">Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${!!viewer?.isolated}">${viewer?.isolated?'Show context':'Isolate'}</button></div>${isEye?`<label class="cutaway-toggle"><input type="checkbox" id="cutaway" ${viewer?.cutaway?'checked':''}>Show illustrative cutaway</label><p class="small-note">Open surfaces are a clipping effect, not real tissue sections.</p>`:''}${r.id==='eye-retina'?'<button class="primary-button depth-button" id="retina-path">Explore retinal tissue →</button>':''}<p class="review-note">Source-linked draft. Human Atlas medical and visual review is pending.</p><p class="small-note">${isEye?'The retinal pathway connects separate microscopy, schematic and molecular datasets.':'Left and right refer to the reference body. Grouped entries can contain several bones.'}</p>`:`${sourceCard(sourceId)}${!isEye&&r.reference!=='hra'?sourceCard(r.reference):isEye?sourceCard('nei'):''}<dl class="metadata"><div><dt>Project approval</dt><dd>Not yet reviewed</dd></div><div><dt>Expert reviewer</dt><dd>Not assigned</dd></div><div><dt>Content version</dt><dd>0.3.0 · draft</dd></div></dl><p class="small-note">Upstream review is recorded separately from approval of our derived geometry, labels and explanations.</p><p class="inline-code">${esc(isEye?r.sourceMesh:r.sourceConcept)}<br>${esc(r.id)}</p><a class="text-button" href="data/provenance.json" target="_blank" rel="noopener">Full provenance record ↗</a>`}</div>`;
  $('retina-path')?.addEventListener('click',()=>enterPath());
  appendBonePath(r);
  if(state.scene==='body'&&state.body==='male'&&r.layer==='skeleton'&&bones.some(b=>b.overviewId===r.id)){
    $('detail-content').insertAdjacentHTML('beforeend','<button class="secondary-button depth-button" id="detail-bones">Inspect individual source entries →</button>');
    $('detail-bones').addEventListener('click',()=>enterBones(null,r.id));
  }
  $('bookmark').addEventListener('click',()=>{
    if(bookmarks.has(r.id))bookmarks.delete(r.id);else bookmarks.add(r.id);
    try{localStorage.setItem('human-atlas-bookmarks-v1',JSON.stringify([...bookmarks]));toast(bookmarks.has(r.id)?'Bookmarked in this browser':'Bookmark removed');}catch{toast('Bookmarks are available for this session; browser storage is unavailable.');}
    renderDetail();renderList();
  });
  $('about-tab').addEventListener('click',()=>{selectedTab='about';renderDetail();});
  $('sources-tab').addEventListener('click',()=>{selectedTab='sources';renderDetail();});
  $('focus-selection')?.addEventListener('click',()=>{if(viewer&&!currentLoad)viewer.focus();else toast('The 3D view is not ready yet.');});
  $('isolate-selection')?.addEventListener('click',()=>{if(viewer&&!currentLoad){viewer.isolate(!viewer.isolated);renderDetail();}else toast('The 3D view is not ready yet.');});
  $('cutaway')?.addEventListener('change',e=>viewer?.setCutaway(e.target.checked));
}

const eyeSummaries={
 'eye-cornea':'The transparent front surface of the eye helps bend incoming light.',
 'eye-lens':'The lens helps focus incoming light onto the retina.',
 'eye-retina':'Light-sensitive tissue at the back of the eye. Its photoreceptors convert light into electrical signals.',
 'eye-iris':'The iris controls how much light enters through the pupil.',
 'eye-sclera':'The sclera is the outer white coat of the eye.',
 'eye-optic-choroid':'A named vascular layer in the HRA eye reference, situated between sclera and retina.',
 'eye-ciliary-body':'The ciliary body is shown as a separate structure in the HRA reference.'
};

async function select(id,{writeHash=true}={}){
  if(state.scene==='knee')state=normaliseKneeSelection({...state,selected:id},knee);
  if(state.scene==='bones'&&bones.some(r=>r.id===id)){
    const previousGroup=state.group;
    state=normaliseBonesSelection({...state,selected:id},bones);
    if(previousGroup&&!state.group){$('search').value='';$('region').value='all';}
  }
  const r=activeRecords().find(x=>x.id===id);if(!r)return;
  state.selected=id;delete state.landmark;viewer?.setLandmark(null);selectedTab='about';
  if(state.scene==='body'&&state.layer!==r.layer){state.layer=r.layer;await loadScene();}
  applyModelSelection();renderShell();
  if(writeHash)updateHash();
  announce(`${r.name} selected. ${!isModelled(state,r)?'Not modelled in this reference. Separate reference options are in the information panel.':state.scene==='eye'?'Eye sample; review pending.':r.summary}`);
}

function reportError(error){
  $('viewer-loading').hidden=true;$('viewer-error').hidden=false;
  $('viewer-error-detail').textContent=error?.message?.includes('WebGL')?'This browser could not start WebGL. Use a browser with WebGL 2 support.':'The model or graphics context was unavailable. You can retry while continuing to use the structure list.';
  $('asset-status').textContent='3D unavailable · text remains accessible';
}

async function loadScene(){
  const ticket=++loadTicket;currentLoad=true;
  $('viewer-loading').hidden=false;$('viewer-error').hidden=true;renderShell();
  try{
    if(!viewer){
      const {AtlasViewer}=await import('./viewer.js');
      if(ticket!==loadTicket)return;
      viewer=new AtlasViewer($('viewer'),{assets,
        onPick:id=>select(id),onOrientation:label=>$('orientation-label').textContent=label,
        onReady:metrics=>{sessionMetrics=metrics;$('asset-status').textContent=`${Math.round(metrics.triangles/1000)}k triangles · source-derived`;}
      });
    }
    const loaded=await viewer.load(state);
    if(ticket!==loadTicket||!loaded)return;
    currentLoad=false;$('viewer-loading').hidden=true;
    applyModelSelection();
    viewer.setLandmark(selectedLandmark(state,lower),{focus:!!state.landmark});
    renderDetail();
  }catch(error){if(ticket===loadTicket){currentLoad=false;reportError(error);}}
}

async function changeBody(body){
  state=switchReference(state,body,data);$('search').value='';$('region').value='all';
  $('coverage-filter').value='all';
  if(state.selected)announce(`${selectedRecord().name}. ${body==='female'?'HRA female':'BodyParts3D male'} reference; ${isModelled(state,selectedRecord())?'geometry available':'not modelled here'}. This is a separate source body.`);
  updateHash();await loadScene();
}
async function changeLayer(layer){
  state={body:state.body,scene:'body',layer,selected:null};
  updateHash();await loadScene();
}
function toggleBookmark(id){
  const retainFocus=document.activeElement?.id==='bookmark';
  if(bookmarks.has(id))bookmarks.delete(id);else bookmarks.add(id);
  try{localStorage.setItem('human-atlas-bookmarks-v1',JSON.stringify([...bookmarks]));toast(bookmarks.has(id)?'Bookmarked in this browser':'Bookmark removed');}
  catch{toast('Bookmarks are available for this session; browser storage is unavailable.');}
  renderDetail();renderList();
  if(retainFocus)$('bookmark')?.focus({preventScroll:true});
}
function setLandmark(id){
  const retainFocus=document.activeElement?.matches('[data-landmark],#clear-landmark');
  const point=selectedRecord()?.landmarks?.find(p=>p.id===id);
  if(point)state.landmark=point.id;else delete state.landmark;
  viewer?.setLandmark(point,{focus:!!point&&!currentLoad});
  updateHash();renderDetail();renderBreadcrumb();
  if(retainFocus){const target=point?document.querySelector(`[data-landmark="${point.id}"]`):document.querySelector('[data-landmark]');target?.focus({preventScroll:true});}
  announce(point?point.label+' selected. Source vertex marker; review pending.':'Landmark cleared.');
}
async function enterLower(selected=null){
  if(state.scene==='body')previousBodyView={...state};
  state={body:'female',layer:'skeleton',scene:'lower-body',selected:typeof selected==='string'&&lower.some(r=>r.id===selected)?selected:null};
  $('search').value='';$('region').value='all';
  updateHash();goPage('explore');await loadScene();
}
async function enterKnee(){
  if(state.scene==='body')previousBodyView={...state};
  state=normaliseKneeSelection({scene:'knee',selected:null},knee);selectedTab='about';
  $('search').value='';$('region').value='all';
  updateHash();goPage('explore');await loadScene();
}
function changeKneeTissue(tissue,visible){
  state=setKneeTissue(state,tissue,visible,knee);
  applyModelSelection();updateHash();renderShell();
  $('knee-tissue-'+tissue)?.focus({preventScroll:true});
  announce(`${tissue==='attachment'?'Attachment annotations (not ligaments)':tissue} ${visible?'shown':'hidden'}.`);
}
async function enterBones(selected=null,group=null){
  if(state.scene==='body')previousBodyView={...state};
  const value={body:'male',layer:'skeleton',scene:'bones',selected:typeof selected==='string'?selected:null};
  if(typeof group==='string')value.group=group;
  state=normaliseBonesSelection(value,bones);selectedTab='about';
  $('search').value='';$('region').value='all';
  updateHash();goPage('explore');await loadScene();
}
function showAllBones(){
  delete state.group;$('search').value='';$('region').value='all';updateHash();renderShell();
}
async function openBoneOverview(record){
  state=overviewForBone(record);previousBodyView=null;
  $('search').value='';$('region').value='all';$('coverage-filter').value='all';
  updateHash();goPage('explore');await loadScene();
}
async function enterEye(){
  if(!eye.length){toast('The eye asset is still being prepared.');return;}
  if(state.scene==='body')previousBodyView={...state};
  state={body:'female',layer:'skeleton',scene:'eye',selected:null};$('search').value='';$('region').value='all';
  updateHash();goPage('explore');await loadScene();
}
async function returnBody(){
  state=previousBodyView||{body:'male',layer:'skeleton',scene:'body',selected:null};previousBodyView=null;
  $('search').value='';$('region').value='all';updateHash();goPage('explore');await loadScene();
}

function renderJourney(){
  if(!visionPath)visionPath=new VisionPath($('journey-page'),{
    sources,announce,toast,
    onBody:returnBody,
    onEye:async()=>{await enterEye();await select('eye-retina');}
  });
  visionPath.mount();
}
function enterPath(stage='retina',part){
  const path=normalisePath({stage,part});
  history.pushState(null,'',encodePath(path));
  goPage('journey');
}

function renderProject(){
  const femaleCount=data.filter(r=>r.available.female).length;
  const approved=data.filter(canPublish).length;
  const totalMB=assets.reduce((n,a)=>n+a.bytes,0)/1e6;
  const phaseRows=[
    ['0','Scope, sources & asset audit','In progress','Coverage gaps and review appointments remain open.'],
    ['1','Whole-body skin & skeleton','Coverage navigation improved','All 50 entries remain searchable in either reference; 39 female gaps are explicit. Complete female geometry, device and expert acceptance pending.'],
    ['2','Eye → tissue → cell → protein','Interactive draft','Retinal layers, human microscopy, rod compartments and experimental 6CMO model. Scientific and device review remain open.'],
    ['3','Detailed skeleton & joints','Shoulder-joint layers added','201 male source entries, a separate female lower-body reference, partial joint studies and a 15-target bone-to-tissue pathway with human evidence. Complete coverage, fine landmarks and scientific/device acceptance remain open.'],
    ['4','Regional muscles, vessels & nerves','Upper-limb nerve study added','BodyParts3D shoulder/arm and thigh studies, plus a separate original-right Open3DModel nerve/knee study. Complete coverage and expert/device acceptance remain open.'],
    ['5–7','Organs, cells & mechanisms','Pancreas, liver, respiratory, heart & other drafts','Separate male/female liver, respiratory, heart and urinary references; blood/bile, alveolar, circulation and nephron concepts; original human renal microscopy; human 20S and D37 attachment experiments. Broader systems and independent acceptance remain open.'],
    ['8–10','Learning, production & maintenance','Study and correction tools added','Thirty-one guided routes with 156 steps, 120 draft self-checks, browser-local progress and local correction exports. Independent beta, device/operations acceptance and production release remain open.']
  ];
  $('project-page').innerHTML=`<div class="page-heading"><div><span class="eyebrow">SOURCES & COVERAGE · 27 OCTOBER 2026</span><h1>Built on evidence.<br>Honest about the gaps.</h1><p>This is a research prototype with an early multiscale eye pathway. Imported source models are distinguished from medical approval of our final geometry, labels and educational content.</p></div><button class="secondary-button" id="project-back">← Back to exploring</button></div><div class="metric-grid"><div class="metric"><strong>50</strong><span>Candidate structure entries</span></div><div class="metric"><strong>${femaleCount}/50</strong><span>Entries available in female reference</span></div><div class="metric"><strong>${approved}</strong><span>Human Atlas expert approvals</span></div><div class="metric"><strong>${totalMB.toFixed(1)} MB</strong><span>All packaged anatomy assets</span></div></div><div class="two-columns"><section class="content-card"><span class="eyebrow">REFERENCE BODIES</span><h2>Each reference keeps its identity.</h2><h3>Male · BodyParts3D 4.0</h3><p>Skin and skeletal geometry share the same source coordinates. The overview uses the source's reduced meshes. The 50 entries include groups, such as ribs and hand bones; they are not 50 individual bones.</p><h3>Female · HRA release v1.3</h3><p>A distinct reconstructed surface with selected spine, pelvic and patellar structures. Missing cranial, thoracic and limb coverage is an open asset task. Long-bone fragments from knee samples are excluded from whole-bone selections.</p><p class="review-note">The female source contains six labelled lumbar vertebra objects. This is a source-specific numbering and variation issue for expert review, not a general statement about female anatomy.</p><h3>Female lower body · BMFToolkit</h3><p>63 separately selectable source meshes and 29 mapped landmarks. The authors mirrored the right-side bones and adjusted their pose. This reference retains all source triangles and has its own coordinate system; it does not fill gaps in the HRA whole-body model.</p><button class="text-button" id="project-lower">Explore bones & landmarks ↗</button></section><section class="content-card"><span class="eyebrow">RELEASE GATE</span><h2>Review comes before approval.</h2><p>Every entry remains a draft. Public source reviewers are credited upstream; they have not approved this app or been engaged for the project.</p><ul><li>Anatomist: selection, laterality, relationships and final meshes.</li><li>Medical illustrator: optimized scene and label readability.</li><li>Histologist / eye specialist: retinal pilot and tissue context.</li><li>Cell / structural biologist: the cellular and molecular pilot.</li></ul><p class="small-note">Reviewer appointments and budgets are not yet secured. No reviewer identity or sign-off is invented.</p></section></div><section class="content-card"><span class="eyebrow">VERSION 0.43.0</span><h2>What is ready to inspect?</h2><div class="table-scroll"><table class="data-table"><thead><tr><th>Phase</th><th>Module</th><th>Status</th><th>Remaining gate</th></tr></thead><tbody>${phaseRows.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td><span class="status-tag pending">${r[2]}</span></td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div></section><section class="content-card"><span class="eyebrow">CANDIDATE CURRICULUM</span><h2>The first 50 entries.</h2><p>Available means a mapped model can be inspected. It does not mean medical approval. Structure identifiers stay stable as the atlas grows.</p><div class="table-scroll"><table class="data-table"><thead><tr><th>Structure</th><th>Region</th><th>Male</th><th>Female</th><th>Review</th></tr></thead><tbody>${data.map(r=>`<tr><td><button class="text-button" data-open="${esc(r.id)}">${esc(r.name)}</button></td><td>${esc(r.region)}</td><td><span class="status-tag">Available</span></td><td><button class="text-button status-tag ${r.available.female?'':'gap'}" data-open="${esc(r.id)}" data-open-body="female" aria-label="Open ${esc(r.name)} in the female reference: ${r.available.female?'available':'coverage gap'}">${r.available.female?'Available ↗':'Gap ↗'}</button></td><td><span class="status-tag pending">Draft</span></td></tr>`).join('')}</tbody></table></div><div class="download-links"><a href="data/structures.json" download="human-atlas-structure-register.json">Download structure register</a><a href="data/provenance.json" download="human-atlas-provenance.json">Download provenance</a><a href="data/review-register.json" download="human-atlas-review-register.json">Download review gates</a><a href="data/phase-status.json" download="human-atlas-phase-status.json">Download phase status</a></div></section><section class="content-card"><span class="eyebrow">PROVENANCE & RIGHTS</span><h2>Trace every source.</h2><div class="source-list">${sources.map(s=>sourceCard(s.id)).join('')}</div><h3>Required attribution</h3><p>BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. This prototype changes format, coordinates, grouping, normals and display materials. The current official licence page states CC BY 4.0; downloaded OBJ comments still carry the older CC BY-SA 2.1 Japan notice, recorded in the audit.</p><p>HRA / HuBMAP CCF 3D Reference Object Library: Kristen Browne, Heidi Schlehlein, Bruce W. Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner (2022), CC BY 4.0. The female united source is <a href="https://doi.org/10.48539/HBM245.CNSG.248" target="_blank" rel="noopener">HBM245.CNSG.248</a>. Our derivatives select meshes, simplify the surface and change materials. The eye sample is extracted from that same united source.</p><p>BMFToolkit © Manish Sreenivasa and Daniel Gonzalez-Alvarado (2017), zlib licence; accompanying author preprint v2 (2018). Underlying CT images courtesy of the U.S. National Library of Medicine. Our derivative preserves all source triangles and landmark vertex positions, rotates axes and changes format/materials. <a href="sources/BMFToolkit-LICENSE.txt" target="_blank" rel="noopener">Source licence</a> · <a href="data/lower-body-evidence.json" target="_blank" rel="noopener">Landmark audit</a>.</p><p>Three.js r180 © Three.js authors, MIT. <a href="vendor/LICENSE" target="_blank" rel="noopener">Licence</a>. Reference texts are linked for fact-checking; textbook images and passages are not reproduced.</p><div class="download-links"><a href="sources/3d-vh-f-united.md" target="_blank" rel="noopener">Original HRA metadata</a><a href="data/assets.json" download="human-atlas-asset-manifest.json">Asset checksums</a></div></section><section class="content-card"><span class="eyebrow">TESTING & OPEN WORK</span><h2>Evidence, not assumptions.</h2><p>Data and geometry integrity are checked during packaging. Browser interaction, Safari rendering and touch performance have not yet been verified on Pascal's Mac or iPad. These remain acceptance gates.</p>${sessionMetrics?`<p>This session's most recent model load: ${(sessionMetrics.milliseconds/1000).toFixed(2)} s for ${(sessionMetrics.bytes/1e6).toFixed(2)} MB. This is an in-browser observation, not a cold-load benchmark or a device qualification.</p>`:''}<ul>${provenance.limitations.map(x=>`<li>${esc(x)}</li>`).join('')}</ul><p class="small-note">This version has no patient data, AI service or account database. Bookmarks stay in the current browser; clearing browser data removes them.</p></section>`;
  const detailedCard=document.createElement('section');
  detailedCard.className='content-card';
  detailedCard.innerHTML=`<span class="eyebrow">INDIVIDUAL MALE SKELETON · 0.4.0</span><h2>From regional groups to named bones.</h2><p>${bones.length} selectable source entries include 24 vertebrae, 24 ribs, 27 bones in each hand and 26 in each foot. The three parts of the sternum are separate entries; this is not a claim to a complete adult bone count.</p><p>Every retained source vertex and triangle is preserved after the documented coordinate conversion. An exactly duplicated hyoid payload is included once. Four unavailable foot sesamoid meshes, unmapped coccyx/ear ossicles, upstream mesh reduction and review limits remain explicit.</p><button class="primary-button" id="project-bones">Explore individual source entries →</button><div class="download-links"><a href="data/male-bones-evidence.json" target="_blank" rel="noopener">Source, licence and duplicate audit</a><a href="data/male-bones.json" target="_blank" rel="noopener">Individual-entry register</a></div>`;
  $('project-page').querySelector('.metric-grid').after(detailedCard);
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">DOWNLOADABLE ATLAS FOUNDATION</span><h2>Study locally. Keep full source detail.</h2><p>A portable prototype bundles the existing atlas and the full-quality tongue source. A local launcher keeps core study assets on your computer, with separate browser/device and scientific review still open.</p><a class="text-button" href="offline.html">Explore the offline edition →</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">GROUPED TEETH &amp; GINGIVA</span><h2>Keep every source triangle. Keep the labels honest.</h2><p>Four upper/lower source groups remain full-quality in the offline edition. The source register keeps tissue references separate from surface identity and invented tooth numbering.</p><a class="text-button" href="dental.html">Explore the dental source audit →</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">MAJOR SALIVARY GLANDS</span><h2>Six exact sources. A separate tissue comparison.</h2><p>Compare explicitly named bilateral parotid, submandibular and sublingual sources, with full-quality local 3D and qualified primary histology references.</p><a class="text-button" href="salivary.html">Explore the source audit →</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">TONGUE → PAPILLAE &amp; TASTE BUDS</span><h2>Different projections. Distinct cells.</h2><p>Five exact source objects retained for offline use, shown here as faithful static projections. Thirteen original tissue concepts distinguish papillae, trench, serous glands and a separate taste-bud enlargement.</p><a class="text-button" href="oral.html">Explore tongue &amp; oral tissue ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">ESOPHAGUS → WALL &amp; EPITHELIUM</span><h2>A layered wall. One lining.</h2><p>Revisit the existing source surface, then compare thirteen original wall and epithelial concepts. Distinguish muscle layers, gland and duct, basal cells and extracellular support, with source limits visible.</p><a class="text-button" href="esophagus.html">Explore the esophagus study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card" id="retention-card"><span class="eyebrow">REFERENCE FILES · VERSION 0.40</span><h2>Source files stay traceable.</h2><p>Three duplicate reference files now use existing shared copies. Original models, study images, molecular files, editable downloads and attribution are preserved. Exact source bytes and their earlier locations remain recorded.</p><div class="download-links"><a href="data/runtime-retention.json">Source locations & byte checks ↗</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">FEMALE SOURCE COVERAGE · ALL 50 ENTRIES</span><h2>Every gap, accounted for.</h2><p>Compare the pinned 11/50 overview coverage with a bounded inventory of the current assembly. Seven gaps have qualified source candidates; 32 have no named candidate in this search. Regional knee objects and iliac tissues remain distinct from complete whole-body bones.</p><a class="text-button" href="female-coverage.html">Inspect the female coverage inventory ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">PHASE 1 REVISIT · QUALIFIED SOURCE AUDIT</span><h2>Sternum. Read the source carefully.</h2><p>Two current female HRA assembly objects retain original geometry. Completeness, an identifier conflict and intersecting source surfaces remain visible. The older whole-body reference stays at 11/50 entries.</p><a class="text-button" href="sternum.html">Inspect the sternum source audit ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">VAGINA → MUCOSA &amp; CELLS</span><h2>Folded mucosa. Layered lining.</h2><p>One identified HRA source surface and twelve separate tissue concepts. Explore folded mucosa, selected epithelial cell groups and supporting tissues, with the neighboring unidentified source object excluded.</p><a class="text-button" href="vagina.html">Explore the vaginal study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">URETHRA → REGIONAL LINING</span><h2>Different linings. Explicit source coverage.</h2><p>One identified historical prostatic region, one unidentified source object and twelve separate tissue concepts. Compare urothelial, columnar and squamous examples without assigning a universal lining map.</p><a class="text-button" href="urethra.html">Explore the urethra study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">PROSTATE → GLANDS & STROMA</span><h2>Source regions. Separate cellular relationships.</h2><p>Fourteen current HRA source objects, one unresolved identity and twelve original tissue concepts. Compare luminal and basal cells, extracellular basal support and fibromuscular stroma.</p><a class="text-button" href="prostate.html">Explore the prostate study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">PAIRED REPRODUCTIVE STUDIES</span><h2>A muscular duct. A folded secretory gland.</h2><p>Four source surfaces and twenty-four separate tissue concepts. Compare the ductus deferens wall with seminal vesicle folds and secretory cells, without joining source lumens or inferring function.</p><a class="text-button" href="deferens.html">Explore ductus deferens ↗</a> · <a class="text-button" href="seminal.html">Explore seminal vesicle ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">EPIDIDYMIS → LINING & CELLS</span><h2>One coiled duct. Distinct cell surfaces.</h2><p>Two coarse source surfaces and twelve separate teaching concepts. Compare principal and basal cells, nonmotile stereocilia, epithelial polarity and the surrounding wall.</p><a class="text-button" href="epididymis.html">Explore the epididymis study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">TESTES → TISSUES & CELLS</span><h2>Supporting cells, germ cells and distinct boundaries.</h2><p>Two source organ surfaces and twelve separate teaching concepts. Compare seminiferous tissue, Sertoli support and junctions, selected germ cells and interstitial Leydig cells.</p><a class="text-button" href="testis.html">Explore the testis study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">OVARIES → TISSUES & CELLS</span><h2>From whole organs to follicular relationships.</h2><p>Two original source surfaces, with twelve separate tissue and cell concepts. Compare ovarian regions, the oocyte coat, follicular wall, fluid space and supporting cells.</p><a class="text-button" href="ovary.html">Explore the ovary study ↗</a></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">UTERUS & TUBES → TISSUES & CELLS</span><h2>Lining, glands and folded surfaces.</h2><p>Eighteen source objects, with one missing identity and a donor-wording conflict kept explicit. Explore a separate twelve-part uterine-wall, cervical and tube-lining concept, without cycle staging or transport simulation.</p><a class="text-button" href="uterus.html">Explore the uterus & tube study ↗</a></section><section class="content-card"><span class="eyebrow">SPINAL CORD → TISSUE & ROUTES</span><h2>Segments, sensory entry and motor exit.</h2><p>All29 female and30 male source cord segments, with missingS5 explicit. A separate twelve-target diagram distinguishes gray/white matter, horns, roots, ganglion cell bodies and pathway directions. Cord segments are distinct from vertebral levels.</p><a class="text-button" href="spinal.html">Explore the spinal-cord study ↗</a></section><section class="content-card"><span class="eyebrow">SHOULDER & PECTORAL-GIRDLE JOINTS · 0.12.0</span><h2>Reveal the socket, capsule and disc.</h2><p>25 Open3DModel selections cover the glenohumeral, acromioclavicular and right sternoclavicular regions: five bones, three continuous capsules, six articular-cartilage surfaces, first costal cartilage, a glenoid labrum, two discs and seven ligament objects.</p><p>Reveal the socket or discs by hiding covering objects in place. Nine transparent source annotations are withheld, and parent tissue objects remain intact. This is the same pinned source as the nerve study, separate from BodyParts3D; no joint motion, measured cartilage thickness or tissue mechanics is simulated.</p><a class="primary-button" href="joints.html">Explore shoulder-joint layers →</a><div class="download-links"><a href="data/joints-evidence.json" target="_blank" rel="noopener">Source and coverage</a><a href="data/joints-check.json" target="_blank" rel="noopener">Integrity and geometry checks</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">SEPARATE RIGHT UPPER-LIMB REFERENCE · 0.11.0</span><h2>From a plexus to a named nerve.</h2><p>47 Open3DModel source selections include 13 plexus root, trunk, division-group and cord objects, 18 nerve/root/branch objects and 16 bone, muscle/head and vessel context objects. Explore the five major nerve routes, reveal the plexus, or hide overlying muscles.</p><p>This teaching reconstruction remains separate from the BodyParts3D shoulder. All decoded positions, normals and triangles are retained; grouped divisions and combined axillary geometry keep their source identities. No axon tracking, skin territory or nerve-conduction simulation is shown.</p><a class="primary-button" href="upper.html">Explore upper-limb nerves →</a><div class="download-links"><a href="data/upper-evidence.json" target="_blank" rel="noopener">Source and coverage</a><a href="data/upper-check.json" target="_blank" rel="noopener">Integrity and geometry checks</a></div></section>');
  detailedCard.insertAdjacentHTML('afterend','<section class="content-card"><span class="eyebrow">RIGHT SHOULDER & UPPER ARM · 0.10.0</span><h2>Look beneath the deltoid.</h2><p>40 selections share the existing male source frame: 16 muscle, part and head entries covering 11 named muscles, five bones, 11 selected arteries and eight selected veins. Reveal the rotator cuff, compare muscle heads, or inspect the selected vessel routes with bone context.</p><p>All source vertices and ordered triangles are retained. Whole vessel source extents are retained, including superficial veins extending beyond the arm. This partial study has no complete vessel tree, nerves or resolved shoulder-joint soft tissues. Vessel links describe usual anatomical routes; no blood flow, motion or muscle mechanics is simulated.</p><a class="primary-button" href="shoulder.html">Explore shoulder & upper arm →</a><div class="download-links"><a href="data/shoulder-evidence.json" target="_blank" rel="noopener">Source and coverage</a><a href="data/shoulder-check.json" target="_blank" rel="noopener">Integrity and geometry checks</a></div></section>');
  detailedCard.insertAdjacentHTML('afterend','<section class="content-card"><span class="eyebrow">BONE → TISSUE → OSTEOCYTE · 0.8.0</span><h2>From a bone to the spaces around its cells.</h2><p>Three linked teaching maps provide 15 selections: shaft compartments, a secondary osteon, and an osteocyte with its surrounding lacuna and canaliculi. Plain-language and detailed views link to their sources.</p><p>Compare with unchanged human THG/SHG and X-ray nano-CT research figures. Specimens, preparation, source colour, voxel spacing and review limits remain explicit. No histological section or cell reconstruction is added to the 3D skeleton.</p><a class="primary-button" href="bone.html">Follow the bone pathway →</a><div class="download-links"><a href="data/bone-tissue-evidence.json" target="_blank" rel="noopener">Evidence and specimen context</a><a href="data/bone-tissue-check.json" target="_blank" rel="noopener">Engineering checks</a></div></section>');
  detailedCard.insertAdjacentHTML('afterend','<section class="content-card"><span class="eyebrow">KIDNEY → NEPHRON → CELL INTERFACE · 0.13.0</span><h2>Follow another route into the body.</h2><p>Explore 87 female and 79 male HRA source selections in separate urinary references. Reveal kidney layers, compare collecting surfaces and inspect explicit source-label conflicts. Two original diagrams connect nephron organisation to the filtration interface, with two unchanged human research figures and their MCD/control specimen context.</p><p>The urethra, renal blood vessels and measured microscopic geometry are absent. The diagrams and microscopy are separate representations, with no registration into the organ mesh.</p><a class="primary-button" href="urinary.html">Explore the urinary pathway →</a></section><section class="content-card"><span class="eyebrow">EXPERIMENTAL MOLECULES · SEPARATE REFERENCES</span><h2>A protein core. A viral attachment contact.</h2><p>Inspect original human 20S proteasome PDB 5LE5 coordinates and the D37 fiber-knob/glycan complex PDB 3N0I. Exact chains, source constructs, missing residues and absent components remain explicit. The D37 lesson is a separate infection topic at the eye surface.</p><a class="primary-button" href="molecular.html">Open molecular studies →</a><div class="download-links"><a href="learn.html">Guided routes & draft practice</a><a href="review.html">Current gates & local corrections</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">HEART & CIRCULATION · 0.14.0</span><h2>Four chambers. Four valves. Separate references.</h2><p>Each HRA heart has 14 exact source selections: chamber surfaces, a septum, valves and papillary muscle/head surfaces. Reveal internal objects, inspect their original labels and switch between separate female/male reconstructions. No surface is moved.</p><p>A 14-step adult circulation concept map links eight chamber/valve counterparts and marks six concept-only steps. Separate great-vessel, coronary and conduction meshes are absent. Papillary interpretation and two male identifier mismatches remain explicit; no blood-flow or valve-motion simulation is supplied.</p><a class="primary-button" href="heart.html">Explore the heart study →</a><div class="download-links"><a href="data/heart-evidence.json">Sources & coverage</a><a href="data/heart-check.json">Engineering checks</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">RESPIRATORY STUDY · 0.15.0</span><h2>From branching airways to a cell interface.</h2><p>Explore 63 female and 65 male HRA source selections: segment surfaces under five lobe groups, airway surfaces, laryngeal/tracheobronchial cartilage and five regional hilar patches per reference. Source-label conflicts and four withheld aggregate hilar meshes remain explicit.</p><p>An original 11-target alveolar schematic distinguishes type I epithelium, type II surfactant production, extracellular and endothelial interfaces, blood and airspace macrophages. Ventilation, gas diffusion and perfusion are separate concepts, without measured rates or registration to the lung surfaces.</p><a class="primary-button" href="lungs.html">Explore respiratory anatomy →</a><div class="download-links"><a href="data/lungs-evidence.json">Sources & coverage</a><a href="data/lungs-check.json">Engineering checks</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">BRAIN → NEURAL TISSUE</span><h2>Source regions. Cells and signals.</h2><p>Twenty selected region objects per body reference, derived from the same mirrored and resized Allen atlas. Explore a separate twelve-target tissue and signalling concept, with explicit source limits and no functional localisation.</p><a class="text-button" href="brain.html">Explore the brain study ↗</a></section><section class="content-card"><span class="eyebrow">PITUITARY → HYPOTHALAMIC ROUTES</span><h2>Anterior cells. Posterior neural release.</h2><p>One male source gland and twelve separate teaching concepts. Compare portal-blood regulation of anterior cells with the posterior neural route, keeping hypothalamic hormone synthesis distinct from storage and release.</p><a class="text-button" href="pituitary.html">Explore the pituitary study ↗</a></section><section class="content-card"><span class="eyebrow">ADRENAL → DISTINCT ENDOCRINE SIGNALS</span><h2>Cortex, medulla and hormone routes.</h2><p>Two male source glands and twelve separate teaching concepts. Female geometry remains unavailable. Compare cortical zones, chromaffin cells and distinct endocrine stimuli.</p><a class="text-button" href="adrenal.html">Explore the adrenal study ↗</a></section><section class="content-card"><span class="eyebrow">THYROID → FOLLICULAR CONCEPTS</span><h2>Follicles, colloid and blood-facing release.</h2><p>No gland geometry in the checked sources; both reference gaps stay explicit. Twelve original concepts distinguish lining and cavity, polarity, thyroglobulin storage, T3/T4 release and C-cell versus parathyroid endocrine identities.</p><a class="text-button" href="thyroid.html">Explore the thyroid concepts ↗</a></section><section class="content-card"><span class="eyebrow">THYMUS → T-CELL DEVELOPMENT</span><h2>Development, selection and tolerance.</h2><p>Two source lobes per reference, with source age unspecified and version differences explicit. A separate 12-target concept distinguishes tissue regions, developing T cells, epithelial support and selection.</p><a class="text-button" href="thymus.html">Explore the thymus study ↗</a></section><section class="content-card"><span class="eyebrow">LYMPH NODE → LYMPH & IMMUNE AREAS</span><h2>Different entries. Distinct tissue.</h2><p>Seven source objects per HRA catalogue file, with Ce3D mouse/human provenance qualified and a vascular identity conflict unresolved. A separate 12-target map distinguishes lymph sinuses, immune areas and blood-cell entry.</p><a class="text-button" href="lymph.html">Explore the lymph-node study ↗</a></section><section class="content-card"><span class="eyebrow">SPLEEN → BLOOD & IMMUNE TISSUE</span><h2>From surface to tissue relationships.</h2><p>Five source patches per reference, with exact geometry preserved. A separate 12-target map distinguishes blood surveillance, red-pulp filtering, white-pulp immune areas and supporting tissue.</p><a class="text-button" href="spleen.html">Explore the spleen study ↗</a></section><section class="content-card"><span class="eyebrow">GALLBLADDER → BILE CONCEPTS</span><h2>Production, storage and concentration.</h2><p>Five male source surfaces and a separate 12-target route and lining concept. Female geometry and a separately identified common bile duct surface remain unavailable.</p><a class="text-button" href="biliary.html">Explore the biliary study ↗</a></section><section class="content-card"><span class="eyebrow">STOMACH → GLAND CONCEPTS</span><h2>From surface to secretory roles.</h2><p>Two reduced male source surfaces, stomach and esophagus, with female geometry explicitly unavailable. A separate 12-target concept distinguishes fundic/body gland roles and a regional pyloric/antral endocrine example.</p><a class="text-button" href="stomach.html">Explore the gastric study ↗</a></section><section class="content-card"><span class="eyebrow">LARGE INTESTINE → CRYPTS</span><h2>A different lining. A different role.</h2><p>Ten custom source surfaces per reference, with exact male flexure overlaps made explicit through guarded alternate views. An original 12-target colon concept distinguishes glands, spaces and cells, then qualitative water/sodium absorption and mucus secretion.</p><a class="text-button" href="colon.html">Explore the colon study ↗</a></section><section class="content-card"><span class="eyebrow">SMALL INTESTINE → LINING</span><h2>Different scales, distinct routes.</h2><p>Nine female and ten male source surfaces preserve original geometry. Conflicting superior-duodenum identities and the male-only papilla stay qualified. An original 12-target map separates folds, villi, cells and microvilli, with selected blood/lymph nutrient examples.</p><a class="text-button" href="intestine.html">Explore the intestine study ↗</a></section><section class="content-card"><span class="eyebrow">PANCREAS · 0.17.0</span><h2>One gland. Two destinations.</h2><p>Five source regions per reference: head, neck, body, tail and uncinate. Source topology remains qualified, with no invented ducts, vessels or microscopic geometry.</p><p>An original 12-target map separates acinar enzymes and ductal bicarbonate toward the intestine from islet hormones toward capillary blood. Cell symbols are illustrative, without a fixed human islet arrangement or source registration.</p><a class="primary-button" href="pancreas.html">Explore pancreas & secretion concepts →</a><div class="download-links"><a href="data/pancreas-evidence.json">Sources & coverage</a><a href="data/pancreas-check.json">Engineering checks</a></div></section>');
  detailedCard.insertAdjacentHTML('beforebegin','<section class="content-card"><span class="eyebrow">LIVER STUDY · 0.16.0</span><h2>One organ. Blood and bile take different routes.</h2><p>26 HRA source selections per reference: capsule, named segment patches, caudate/quadrate surfaces, region annotations and ligaments. Missing segment identities and the male porta/bare-area exact overlap stay explicit. Source surfaces are not measured functional volumes.</p><p>An original 13-target portal-to-central diagram separates sinusoidal blood, hepatocyte bile canaliculi, portal ducts, endothelial exchange, Kupffer cells and stellate cells. No missing vessels, ducts, microscopy or registered cell geometry is invented.</p><a class="primary-button" href="liver.html">Explore liver, blood & bile →</a><div class="download-links"><a href="data/liver-evidence.json">Sources & coverage</a><a href="data/liver-check.json">Engineering checks</a></div></section>');
  const kneeCard=document.createElement('section');kneeCard.className='content-card';
  kneeCard.innerHTML=`<span class="eyebrow">REGIONAL KNEE · 0.4.1 · PARTIAL</span><h2>See tissue coverage, including what is missing.</h2><p>Four source bone objects, femoral cartilage, one grouped meniscus object and two source-named attachment patches retain their original HRA coordinates, normals and 16,900 triangles. Tissue visibility, search, bookmarks, focus, isolation and stable links are available.</p><p>Attachment patches are not complete ligaments. Tibial/patellar cartilage, separately labelled menisci and other joint tissues are missing. Regional long-bone objects do not fill whole-body coverage. No motion is simulated and the full joint requirement remains open.</p><p>Kristen Browne and Heidi Schlehlein (2022), Knee Female Left v1.1, HuBMAP / NLM Visible Human Female, CC BY 4.0. The pinned container is release v1.3; its metadata links an earlier v1.2 file. Original source bytes and the distinction are preserved.</p><button class="primary-button" id="project-knee">Inspect the partial left knee →</button><div class="download-links"><a href="data/knee-evidence.json" target="_blank" rel="noopener">Coverage, licence & candidate-source audit</a><a href="data/knee-source-check.json" target="_blank" rel="noopener">Exact source comparison</a></div>`;
  detailedCard.after(kneeCard);
  $('project-knee').addEventListener('click',enterKnee);
  $('project-bones').addEventListener('click',()=>enterBones());
  detailedCard.insertAdjacentHTML('afterend', '<section class="content-card"><span class="eyebrow">NERVES & KNEE TISSUES · 0.7.0</span><h2>A separate source, in its own context.</h2><p>Open3DModel supplies 12 nerve/segment/branch entries and selected knee tissues, including three ligament bodies, cartilage and separate main meniscal objects. The 38 objects retain one source coordinate frame.</p><p>Only the original right side is displayed. These objects are not registered onto the whole-body models. MCL/capsular overlays are withheld, and independent review remains open.</p><a class="primary-button" href="limb.html">Explore nerves & knee →</a><div class="download-links"><a href="data/limb-evidence.json" target="_blank" rel="noopener">Evidence and coverage</a><a href="sources/open3d-limb/CREDIT.md" target="_blank" rel="noopener">CC BY-SA 4.0 · attribution</a></div></section>');
  detailedCard.insertAdjacentHTML('afterend', '<section class="content-card"><span class="eyebrow">SELECTED RIGHT-THIGH MUSCLES & VESSELS · 0.6.0</span><h2>Look beneath the surface.</h2><p>14 muscle/head entries, 12 artery/vein objects and five bones share the male skeleton’s source coordinate frame. Hide groups or individual objects, inspect deeper geometry, search, isolate and save links with visibility preserved.</p><p>This is a bounded regional study. The two biceps femoris heads remain parts of one muscle. The vessel tree is partial, with full source extents and sourced route links. Separate fascia, nerves, tendon boundaries and complete joint soft tissues are not included; blood flow, mechanics and muscle motion are not simulated.</p><a class="primary-button" href="thigh.html">Explore the right thigh →</a><div class="download-links"><a href="data/thigh-evidence.json" target="_blank" rel="noopener">Sources and coverage</a><a href="data/thigh-check.json" target="_blank" rel="noopener">Integrity evidence</a></div></section>');
  $('project-back').addEventListener('click',()=>goPage('explore'));
  $('project-lower').addEventListener('click',enterLower);
  $('project-page').querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',async()=>{
    const record=data.find(r=>r.id===b.dataset.open);
    state={body:b.dataset.openBody||'male',layer:record.layer,scene:'body',selected:record.id};$('search').value='';$('region').value='all';$('coverage-filter').value='all';updateHash();goPage('explore');await loadScene();
  }));
}

async function init(){
  try{
    [data,sources,assets,eye,provenance,lower,bones,knee]=await Promise.all(['structures','sources','assets','eye','provenance','lower-body','male-bones','knee'].map(async name=>{
      const response=await fetch(`data/${name}.json`);if(!response.ok)throw new Error('Could not load '+name);return response.json();
    }));
    [...data,...eye,...lower,...bones,...knee].forEach(r=>allIds.add(r.id));
    state=normaliseKneeSelection(normaliseBonesSelection(normaliseBodyView(normaliseLowerSelection(parseView(location.hash,allIds),lower),data),bones),knee);
    if(state.scene==='eye')state.body='female';
    const r=selectedRecord();if(!r)state.selected=null;else if(state.scene==='body')state.layer=r.layer;
    bookmarks=new Set([...bookmarks].filter(id=>allIds.has(id)));
    document.querySelectorAll('[data-page]').forEach(b=>b.addEventListener('click',()=>{goPage(b.dataset.page);if(b.dataset.page==='explore'){updateHash();if(!viewer&&!currentLoad)loadScene();}}));
    document.querySelectorAll('[data-body]').forEach(b=>b.addEventListener('click',()=>changeBody(b.dataset.body)));
    document.querySelectorAll('[data-layer]').forEach(b=>b.addEventListener('click',()=>changeLayer(b.dataset.layer)));
    $('search').addEventListener('input',renderList);$('region').addEventListener('change',renderList);
    $('coverage-filter').addEventListener('change',renderList);
    $('saved-filter').addEventListener('click',()=>{savedOnly=!savedOnly;$('saved-filter').setAttribute('aria-pressed',String(savedOnly));renderList();});
    $('review-status').addEventListener('click',()=>goPage('project'));
    $('help-button').addEventListener('click',()=>$('help-dialog').showModal());
    $('close-help').addEventListener('click',()=>$('help-dialog').close());
    $('eye-entry').addEventListener('click',enterEye);
    $('lower-body-entry').addEventListener('click',enterLower);
    $('male-bones-entry').addEventListener('click',()=>enterBones());
    $('knee-entry').addEventListener('click',enterKnee);
    $('bones-scope-clear').addEventListener('click',showAllBones);
    document.querySelectorAll('[data-path-stage]').forEach(b=>b.addEventListener('click',()=>enterPath(b.dataset.pathStage)));
    $('pathway-entry').addEventListener('click',()=>enterPath());
    $('body-home').addEventListener('click',()=>{if(state.scene!=='body')returnBody();else{state.selected=null;delete state.landmark;viewer?.setLandmark(null);viewer?.select(null);viewer?.reset();updateHash();renderShell();}});
    $('reset-view').addEventListener('click',()=>{viewer?.reset();renderDetail();});
    $('front-view').addEventListener('click',()=>viewer?.orient(false));
    $('back-view').addEventListener('click',()=>viewer?.orient(true));
    $('zoom-in').addEventListener('click',()=>viewer?.zoom(.8));
    $('zoom-out').addEventListener('click',()=>viewer?.zoom(1.25));
    $('retry-view').addEventListener('click',()=>{if(graphicsLost)location.reload();else loadScene();});
    $('viewer').addEventListener('atlas-error',e=>{graphicsLost=true;reportError(new Error(e.detail));});
    $('copy-view').addEventListener('click',async()=>{
      try{await navigator.clipboard.writeText(location.origin+location.pathname+encodeView(state));toast('View link copied. Access stays private.');}
      catch{toast('Copy the address from your browser to save this view.');}
    });
    $('structure-list').addEventListener('keydown',e=>{
      if(!['ArrowUp','ArrowDown','Home','End'].includes(e.key))return;
      const buttons=[...$('structure-list').querySelectorAll('button')];if(!buttons.length)return;
      const index=buttons.indexOf(document.activeElement);let next=e.key==='Home'?0:e.key==='End'?buttons.length-1:e.key==='ArrowDown'?Math.min(index+1,buttons.length-1):Math.max(index-1,0);
      e.preventDefault();buttons[next].focus();
    });
    document.addEventListener('keydown',e=>{
      const editing=['INPUT','TEXTAREA','SELECT'].includes(e.target.tagName);if(editing||e.ctrlKey||e.metaKey||e.altKey)return;
      if(e.key==='/'&&!$('help-dialog').open){e.preventDefault();goPage('explore');updateHash();if(!viewer&&!currentLoad)loadScene();$('search').focus();}
      if(page!=='explore')return;
      if(e.key.toLowerCase()==='r'&&!$('help-dialog').open)viewer?.reset();
      if(e.key==='Escape'&&!$('help-dialog').open){state.selected=null;delete state.landmark;viewer?.setLandmark(null);viewer?.select(null);viewer?.isolate(false);updateHash();renderShell();}
    });
    window.addEventListener('hashchange',async()=>{
      if(isVisionHash(location.hash)){goPage('journey');return;}
      state=normaliseKneeSelection(normaliseBonesSelection(normaliseBodyView(normaliseLowerSelection(parseView(location.hash,allIds),lower),data),bones),knee);if(state.scene==='eye')state.body='female';
      const r=selectedRecord();if(!r)state.selected=null;else if(state.scene==='body')state.layer=r.layer;
      goPage('explore');await loadScene();
    });
    if(isVisionHash(location.hash)){renderShell();goPage('journey');}else await loadScene();
  }catch(error){reportError(error);$('structure-list').innerHTML='<p class="empty-state">The structure register could not load. Please reload the page.</p>';}
}
init();

// Keep the body structure list available after changing an in-page regional scene.
document.querySelectorAll('#atlas-studies button.regional-entry').forEach(button=>button.addEventListener('click',()=>{document.getElementById('atlas-studies').open=false;}));
