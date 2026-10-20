import { parseView, encodeView, matchesQuery, canPublish } from './state.js';

const $ = id => document.getElementById(id);
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let data, sources, assets, eye, provenance, viewer, state, selectedTab='about', page='explore';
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
function activeRecords(){return state.scene==='eye'?eye:data.filter(r=>r.available[state.body]);}
function selectedRecord(){return activeRecords().find(r=>r.id===state.selected);}
function goPage(next){
  page=next;
  ['explore','journey','project'].forEach(p=>{$(p+'-page').hidden=p!==next;document.querySelector(`[data-page="${p}"]`).classList.toggle('active',p===next);});
  if(next==='project')renderProject();
  if(next==='journey')renderJourney();
  if(next==='explore')requestAnimationFrame(()=>viewer?.resize());
  if(next!=='explore')window.scrollTo({top:0,behavior:'instant'});
}

function renderShell(){
  const isEye=state.scene==='eye';
  document.querySelectorAll('[data-body]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.body===state.body)));
  document.querySelectorAll('[data-layer]').forEach(b=>{
    const active=!isEye&&b.dataset.layer===state.layer;b.setAttribute('aria-pressed',String(active));b.classList.toggle('selected',active);
  });
  document.querySelector('.sidebar-heading h1').textContent=isEye?'Inside the eye':'Explore anatomy';
  $('dataset-line').textContent=isEye?'HRA · isolated female left eye':state.body==='male'?'BodyParts3D 4.0 · adult male reference':'HRA v1.3 · adult female reference';
  $('skeleton-note').textContent=state.body==='female'?'Selected regions only':'Bones & regional groups';
  $('stage-subtitle').textContent=isEye?'Female left-eye sample / geometry preview':`${state.body==='male'?'Male':'Female'} reference / ${state.layer==='skin'?'external surface':state.body==='female'?'selected skeletal regions':'skeletal overview'}`;
  $('female-notice').hidden=isEye||state.body!=='female'||state.layer!=='skeleton';
  $('coverage-caption').textContent=isEye?`${eye.length} source meshes · review pending`:`${activeRecords().length} of 50 candidate entries available`;
  const currentRegion=$('region').value;
  const regions=[...new Set(activeRecords().map(r=>r.region||'Eye'))];
  $('region').innerHTML='<option value="all">All regions</option>'+regions.map(r=>`<option value="${esc(r)}">${esc(r)}</option>`).join('');
  if(regions.includes(currentRegion))$('region').value=currentRegion;
  renderList();renderDetail();renderBreadcrumb();
}

function renderList(){
  const q=$('search').value,region=$('region').value;
  const visible=activeRecords().filter(r=>matchesQuery(r,q)&&(region==='all'||(r.region||'Eye')===region)&&(!savedOnly||bookmarks.has(r.id)));
  $('list-count').textContent=`${visible.length} entries`;
  const groups=new Map();
  visible.forEach(r=>{const key=r.region||'Eye';if(!groups.has(key))groups.set(key,[]);groups.get(key).push(r);});
  $('structure-list').innerHTML=visible.length?[...groups].map(([region,records])=>`<div class="list-group-title">${esc(region)}</div>${records.map(r=>`<button class="structure-item ${r.id===state.selected?'selected':''}" data-structure="${esc(r.id)}" aria-pressed="${r.id===state.selected}"><span class="item-dot"></span><span>${esc(r.name)}</span><span class="item-arrow" aria-hidden="true">${bookmarks.has(r.id)?'☆':'›'}</span></button>`).join('')}`).join(''):`<div class="empty-state">${savedOnly?'No bookmarks match this view. Select a structure and use ☆ to save it.':'No structures match. Try a common name such as “collarbone” or clear the region filter.'}</div>`;
  $('structure-list').querySelectorAll('[data-structure]').forEach(b=>b.addEventListener('click',()=>select(b.dataset.structure)));
}

function renderBreadcrumb(){
  const r=selectedRecord();
  $('crumb-detail').textContent=state.scene==='eye'?`/ Left eye${r?' / '+r.name:''}`:r?'/ '+r.name:'';
  $('selection-label').hidden=!r;$('selection-label').textContent=r?.name||'';
}

const introDrawing='<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="48" opacity=".3"/><circle cx="60" cy="25" r="7"/><path d="M53 37q7-3 14 0l7 26-7 8-1 31m-13-31 1 31m-1-65-14 27m28-27 14 27M48 49h24M55 56v18m10-18v18"/><path d="M8 60h104M60 8v104" opacity=".2" stroke-dasharray="2 3"/><circle cx="60" cy="60" r="30" opacity=".2"/></svg>';

function renderDetail(){
  const r=selectedRecord(),isEye=state.scene==='eye';
  if(!r){
    $('detail-content').innerHTML=`<p class="detail-kicker">${isEye?'AN EARLY DEPTH EXPERIMENT':'THE HUMAN BODY, CONNECTED'}</p><h2 class="detail-title">${isEye?'A closer look.':'Every structure<br>has a story.'}</h2><p class="detail-intro">${isEye?'Explore a small selection of source-derived eye structures. This sample tests selection and an illustrative cutaway.':'Select a structure in the model or the list. Explore its shape, learn its name, and see the evidence behind it.'}</p><div class="detail-illustration">${introDrawing}<span>Begin with the whole.</span></div>${isEye?`<label class="cutaway-toggle"><input type="checkbox" id="cutaway" ${viewer?.cutaway?'checked':''}>Show illustrative cutaway</label><p class="small-note">Clipping reveals open mesh surfaces. This is a geometry preview, not a histological section. Tissue and cellular levels remain planned.</p>${sourceCard('hra')}<button class="secondary-button" id="return-body">← Return to the body</button>`:`<div class="tips"><div class="tip"><span>01</span><div><b>Find your bearings</b>Rotate the body, switch layers, or search by name.</div></div><div class="tip"><span>02</span><div><b>Look closer</b>Select a structure, then focus or isolate it.</div></div><div class="tip"><span>03</span><div><b>Follow the evidence</b>Open Sources for provenance and review status.</div></div></div><div class="next-card"><span class="eyebrow">NEXT DEPTH EXPERIMENT</span><h3>Through the eye.</h3><p>An early organ sample. The route into tissue, cells and molecules is still being prepared.</p><button class="text-button" id="detail-eye">Explore the eye sample ↗</button></div>`}`;
    $('detail-eye')?.addEventListener('click',enterEye);$('return-body')?.addEventListener('click',returnBody);
    $('cutaway')?.addEventListener('change',e=>viewer?.setCutaway(e.target.checked));
    return;
  }
  const bookmarked=bookmarks.has(r.id);
  const sourceId=isEye||state.body==='female'?'hra':'bodyparts3d';
  const summary=isEye?(eyeSummaries[r.id]||'A named structure from the HRA left-eye reference. The final teaching presentation requires expert review.'):r.summary;
  $('detail-content').innerHTML=`<p class="detail-kicker">${isEye?'LEFT EYE · ORGAN SAMPLE':esc((r.region||'Body').toUpperCase())}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarked}" aria-label="${bookmarked?'Remove bookmark':'Bookmark structure'}">${bookmarked?'★':'☆'}</button></div><span class="structure-tag"><span class="dot"></span>${isEye?'HRA left-eye reference':r.layer==='skin'?'External surface':'Skeletal structure'}</span><div class="detail-tabs" role="tablist" aria-label="Structure details"><button id="about-tab" role="tab" aria-selected="${selectedTab==='about'}" class="${selectedTab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${selectedTab==='sources'}" class="${selectedTab==='sources'?'active':''}">Sources</button></div><div role="tabpanel">${selectedTab==='about'?`<p class="detail-copy">${esc(summary)}</p>${state.body==='female'&&r.femaleNote?`<p class="review-note">${esc(r.femaleNote)}</p>`:''}<dl class="metadata"><div><dt>Reference</dt><dd>${isEye?'HRA female · left eye':state.body==='male'?'BodyParts3D · male':'HRA · female'}</dd></div><div><dt>Representation</dt><dd>Reconstructed geometry</dd></div><div><dt>Side</dt><dd>${isEye?'Left':esc(r.side)}</dd></div><div><dt>Scale</dt><dd>${isEye?'Organ':'Gross anatomy'}</dd></div></dl><div class="button-row"><button class="primary-button" id="focus-selection">Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${!!viewer?.isolated}">${viewer?.isolated?'Show context':'Isolate'}</button></div>${isEye?`<label class="cutaway-toggle"><input type="checkbox" id="cutaway" ${viewer?.cutaway?'checked':''}>Show illustrative cutaway</label><p class="small-note">Open surfaces are a clipping effect, not real tissue sections.</p>`:''}<p class="review-note">Source-linked draft. Human Atlas medical and visual review is pending.</p><p class="small-note">${isEye?'Tissue → cell → molecule scenes are planned. This sample stops at eye structures.':'Left and right refer to the reference body. Grouped entries can contain several bones.'}</p>`:`${sourceCard(sourceId)}${!isEye&&r.reference!=='hra'?sourceCard(r.reference):isEye?sourceCard('nei'):''}<dl class="metadata"><div><dt>Project approval</dt><dd>Not yet reviewed</dd></div><div><dt>Expert reviewer</dt><dd>Not assigned</dd></div><div><dt>Content version</dt><dd>0.1.0 · draft</dd></div></dl><p class="small-note">Upstream review is recorded separately from approval of our derived geometry, labels and explanations.</p><p class="inline-code">${esc(isEye?r.sourceMesh:r.sourceConcept)}<br>${esc(r.id)}</p><a class="text-button" href="data/provenance.json" target="_blank" rel="noopener">Full provenance record ↗</a>`}</div>`;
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
 'eye-choroid':'A named vascular layer in the HRA eye reference, situated between sclera and retina.',
 'eye-ciliary-body':'The ciliary body is shown as a separate structure in the HRA reference.'
};

async function select(id,{writeHash=true}={}){
  const r=activeRecords().find(x=>x.id===id);if(!r)return;
  state.selected=id;selectedTab='about';
  if(state.scene==='body'&&state.layer!==r.layer){state.layer=r.layer;await loadScene();}
  viewer?.select(id);renderShell();
  if(writeHash)updateHash();
  announce(`${r.name} selected. ${state.scene==='body'?r.summary:'Eye sample; review pending.'}`);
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
    viewer.select(state.selected);
    renderDetail();
  }catch(error){if(ticket===loadTicket){currentLoad=false;reportError(error);}}
}

async function changeBody(body){
  state={body,layer:state.layer,scene:'body',selected:null};$('search').value='';$('region').value='all';
  updateHash();await loadScene();
}
async function changeLayer(layer){
  state.scene='body';state.layer=layer;state.selected=null;
  updateHash();await loadScene();
}
async function enterEye(){
  if(!eye.length){toast('The eye asset is still being prepared.');return;}
  if(state.scene!=='eye')previousBodyView={...state};
  state={body:'female',layer:'skeleton',scene:'eye',selected:null};$('search').value='';$('region').value='all';
  updateHash();goPage('explore');await loadScene();
}
async function returnBody(){
  state=previousBodyView||{body:'male',layer:'skeleton',scene:'body',selected:null};previousBodyView=null;
  $('search').value='';$('region').value='all';updateHash();goPage('explore');await loadScene();
}

function renderJourney(){
  $('journey-page').innerHTML=`<div class="page-heading"><div><span class="eyebrow">LEARNING PATHS · IN DEVELOPMENT</span><h1>A little closer.<br>A deeper understanding.</h1><p>The atlas will connect distinct scientific views at each scale. Every transition will explain what changes, what the image represents, and how it relates to the body.</p></div><button class="secondary-button" id="journey-back">← Explore the body</button></div><article class="journey-card"><div class="journey-art"><img src="assets/eye-preview.png" alt="Orthographic rendering of the source-derived left-eye geometry sample"></div><div class="journey-copy"><span class="eyebrow">PATH 01 · TECHNICAL PILOT</span><h2>From light to sight.</h2><p>Begin with a small left-eye sample. Inspect named components and try the illustrative cutaway. The later retina, photoreceptor and molecular scenes will use their own reviewed datasets.</p><div class="path-steps"><span class="available">Eye sample</span><i>→</i><span>Retinal tissue</span><i>→</i><span>Photoreceptor</span><i>→</i><span>Molecule</span></div><button class="primary-button" id="journey-eye">Open eye sample ↗</button><p class="small-note">Only the eye geometry preview is available. This is not yet a complete lesson.</p></div></article><div class="two-columns"><section class="content-card"><span class="eyebrow">WHY START THIS PILOT EARLY?</span><h2>Test the difficult transition.</h2><p>Whole-body exploration provides the spatial framework. The eye pilot tests how we will move into a tissue section, a particular cell type and molecular data before expanding that approach to other organs.</p></section><section class="content-card"><span class="eyebrow">SCIENTIFIC CONTEXT</span><h2>Separate views. Clear connections.</h2><p>These levels will not be presented as one continuous scan. Microscopy, cell reconstructions and molecular structures will each carry their own specimen context, scale, source and review record.</p>${sourceCard('nei')}</section></div>`;
  $('journey-back').addEventListener('click',()=>goPage('explore'));
  $('journey-eye').addEventListener('click',enterEye);
}

function renderProject(){
  const femaleCount=data.filter(r=>r.available.female).length;
  const approved=data.filter(canPublish).length;
  const totalMB=assets.reduce((n,a)=>n+a.bytes,0)/1e6;
  const phaseRows=[
    ['0','Scope, sources & asset audit','In progress','Coverage gaps and review appointments remain open.'],
    ['1','Whole-body skin & skeleton','Engineering prototype','50 male entries; partial female skeleton. Device and expert acceptance pending.'],
    ['2','Eye → tissue → cell pilot','Geometry sample','Eye selection and cutaway only; deeper scenes not released.'],
    ['3','Detailed skeleton & joints','Planned','Expand individual bones, landmarks and reviewed joint relationships.'],
    ['4–7','Systems, cells & mechanisms','Planned','Add independently reviewed content modules.'],
    ['8–10','Learning, production & maintenance','Planned','Guided learning, independent beta and release operations.']
  ];
  $('project-page').innerHTML=`<div class="page-heading"><div><span class="eyebrow">SOURCES & COVERAGE · 20 OCTOBER 2026</span><h1>Built on evidence.<br>Honest about the gaps.</h1><p>This is the first private research prototype. Imported source models are distinguished from medical approval of our final geometry, labels and educational content.</p></div><button class="secondary-button" id="project-back">← Back to exploring</button></div><div class="metric-grid"><div class="metric"><strong>50</strong><span>Candidate structure entries</span></div><div class="metric"><strong>${femaleCount}/50</strong><span>Entries available in female reference</span></div><div class="metric"><strong>${approved}</strong><span>Human Atlas expert approvals</span></div><div class="metric"><strong>${totalMB.toFixed(1)} MB</strong><span>All packaged anatomy assets</span></div></div><div class="two-columns"><section class="content-card"><span class="eyebrow">REFERENCE BODIES</span><h2>Two sources. Two records.</h2><h3>Male · BodyParts3D 4.0</h3><p>Skin and skeletal geometry share the same source coordinates. The overview uses the source's reduced meshes. The 50 entries include groups, such as ribs and hand bones; they are not 50 individual bones.</p><h3>Female · HRA release v1.3</h3><p>A distinct reconstructed surface with selected spine, pelvic and patellar structures. Missing cranial, thoracic and limb coverage is an open asset task. Long-bone fragments from knee samples are excluded from whole-bone selections.</p><p class="review-note">The female source contains six labelled lumbar vertebra objects. This is a source-specific numbering and variation issue for expert review, not a general statement about female anatomy.</p></section><section class="content-card"><span class="eyebrow">RELEASE GATE</span><h2>Review comes before approval.</h2><p>Every entry remains a draft. Public source reviewers are credited upstream; they have not approved this app or been engaged for the project.</p><ul><li>Anatomist: selection, laterality, relationships and final meshes.</li><li>Medical illustrator: optimized scene and label readability.</li><li>Histologist / eye specialist: retinal pilot and tissue context.</li><li>Cell / structural biologist: future cellular and molecular scenes.</li></ul><p class="small-note">Reviewer appointments and budgets are not yet secured. No reviewer identity or sign-off is invented.</p></section></div><section class="content-card"><span class="eyebrow">VERSION 0.1.0</span><h2>What is ready to inspect?</h2><div class="table-scroll"><table class="data-table"><thead><tr><th>Phase</th><th>Module</th><th>Status</th><th>Remaining gate</th></tr></thead><tbody>${phaseRows.map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td><span class="status-tag pending">${r[2]}</span></td><td>${r[3]}</td></tr>`).join('')}</tbody></table></div></section><section class="content-card"><span class="eyebrow">CANDIDATE CURRICULUM</span><h2>The first 50 entries.</h2><p>Available means a mapped model can be inspected. It does not mean medical approval. Structure identifiers stay stable as the atlas grows.</p><div class="table-scroll"><table class="data-table"><thead><tr><th>Structure</th><th>Region</th><th>Male</th><th>Female</th><th>Review</th></tr></thead><tbody>${data.map(r=>`<tr><td><button class="text-button" data-open="${esc(r.id)}">${esc(r.name)}</button></td><td>${esc(r.region)}</td><td><span class="status-tag">Available</span></td><td><span class="status-tag ${r.available.female?'':'gap'}">${r.available.female?'Available':'Gap'}</span></td><td><span class="status-tag pending">Draft</span></td></tr>`).join('')}</tbody></table></div><div class="download-links"><a href="data/structures.json" download="human-atlas-structure-register.json">Download structure register</a><a href="data/provenance.json" download="human-atlas-provenance.json">Download provenance</a><a href="data/review-register.json" download="human-atlas-review-register.json">Download review gates</a></div></section><section class="content-card"><span class="eyebrow">PROVENANCE & RIGHTS</span><h2>Trace every source.</h2><div class="source-list">${sources.map(s=>sourceCard(s.id)).join('')}</div><h3>Required attribution</h3><p>BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International. This prototype changes format, coordinates, grouping, normals and display materials. The current official licence page states CC BY 4.0; downloaded OBJ comments still carry the older CC BY-SA 2.1 Japan notice, recorded in the audit.</p><p>HRA / HuBMAP CCF 3D Reference Object Library: Kristen Browne, Heidi Schlehlein, Bruce W. Herr II, Ellen Quardokus, Andreas Bueckle and Katy Börner (2022), CC BY 4.0. The female united source is <a href="https://doi.org/10.48539/HBM245.CNSG.248" target="_blank" rel="noopener">HBM245.CNSG.248</a>. Our derivatives select meshes, simplify the surface and change materials. The eye sample is extracted from that same united source.</p><p>Three.js r180 © Three.js authors, MIT. <a href="vendor/LICENSE" target="_blank" rel="noopener">Licence</a>. Reference texts are linked for fact-checking; textbook images and passages are not reproduced.</p><div class="download-links"><a href="sources/3d-vh-f-united.md" target="_blank" rel="noopener">Original HRA metadata</a><a href="data/assets.json" download="human-atlas-asset-manifest.json">Asset checksums</a></div></section><section class="content-card"><span class="eyebrow">TESTING & OPEN WORK</span><h2>Evidence, not assumptions.</h2><p>Data and geometry integrity are checked during packaging. Browser interaction, Safari rendering and touch performance have not yet been verified on Pascal's Mac or iPad. These remain acceptance gates.</p>${sessionMetrics?`<p>This session's most recent model load: ${(sessionMetrics.milliseconds/1000).toFixed(2)} s for ${(sessionMetrics.bytes/1e6).toFixed(2)} MB. This is an in-browser observation, not a cold-load benchmark or a device qualification.</p>`:''}<ul>${provenance.limitations.map(x=>`<li>${esc(x)}</li>`).join('')}</ul><p class="small-note">This version has no patient data, AI service or account database. Bookmarks stay in the current browser; clearing browser data removes them.</p></section>`;
  $('project-back').addEventListener('click',()=>goPage('explore'));
  $('project-page').querySelectorAll('[data-open]').forEach(b=>b.addEventListener('click',async()=>{
    const record=data.find(r=>r.id===b.dataset.open);
    state={body:'male',layer:record.layer,scene:'body',selected:record.id};$('search').value='';$('region').value='all';updateHash();goPage('explore');await loadScene();
  }));
}

async function init(){
  try{
    [data,sources,assets,eye,provenance]=await Promise.all(['structures','sources','assets','eye','provenance'].map(async name=>{
      const response=await fetch(`data/${name}.json`);if(!response.ok)throw new Error('Could not load '+name);return response.json();
    }));
    [...data,...eye].forEach(r=>allIds.add(r.id));
    state=parseView(location.hash,allIds);
    if(state.scene==='eye')state.body='female';
    const r=selectedRecord();if(!r)state.selected=null;else if(state.scene==='body')state.layer=r.layer;
    bookmarks=new Set([...bookmarks].filter(id=>allIds.has(id)));
    document.querySelectorAll('[data-page]').forEach(b=>b.addEventListener('click',()=>goPage(b.dataset.page)));
    document.querySelectorAll('[data-body]').forEach(b=>b.addEventListener('click',()=>changeBody(b.dataset.body)));
    document.querySelectorAll('[data-layer]').forEach(b=>b.addEventListener('click',()=>changeLayer(b.dataset.layer)));
    $('search').addEventListener('input',renderList);$('region').addEventListener('change',renderList);
    $('saved-filter').addEventListener('click',()=>{savedOnly=!savedOnly;$('saved-filter').setAttribute('aria-pressed',String(savedOnly));renderList();});
    $('review-status').addEventListener('click',()=>goPage('project'));
    $('help-button').addEventListener('click',()=>$('help-dialog').showModal());
    $('close-help').addEventListener('click',()=>$('help-dialog').close());
    $('eye-entry').addEventListener('click',enterEye);
    $('body-home').addEventListener('click',()=>{if(state.scene==='eye')returnBody();else{state.selected=null;viewer?.select(null);viewer?.reset();updateHash();renderShell();}});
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
      if(e.key==='/'&&!$('help-dialog').open){e.preventDefault();goPage('explore');$('search').focus();}
      if(e.key.toLowerCase()==='r'&&!$('help-dialog').open)viewer?.reset();
      if(e.key==='Escape'&&!$('help-dialog').open){state.selected=null;viewer?.select(null);viewer?.isolate(false);updateHash();renderShell();}
    });
    window.addEventListener('hashchange',async()=>{
      state=parseView(location.hash,allIds);if(state.scene==='eye')state.body='female';
      const r=selectedRecord();if(!r)state.selected=null;else if(state.scene==='body')state.layer=r.layer;
      goPage('explore');await loadScene();
    });
    await loadScene();
  }catch(error){reportError(error);$('structure-list').innerHTML='<p class="empty-state">The structure register could not load. Please reload the page.</p>';}
}
init();
