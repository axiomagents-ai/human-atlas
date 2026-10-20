export const KNEE_TISSUES = ['bone', 'cartilage', 'meniscus', 'attachment'];
export const DEFAULT_KNEE_TISSUES = ['bone', 'cartilage', 'meniscus'];
export const KNEE_LABELS = {bone:'Bones · regional',cartilage:'Femoral cartilage',meniscus:'Menisci · grouped',attachment:'Attachment patches · not ligaments'};
export const KNEE_COLOURS = {bone:0xd8c7a7,cartilage:0x86b2aa,meniscus:0xc68d64,attachment:0xa56488};

export function kneeMeshVisible(tissue, tissues = DEFAULT_KNEE_TISSUES) {
  return !tissue || tissues.includes(tissue);
}

export function normaliseKneeSelection(state, records) {
  if(state.scene !== 'knee')return state;
  const requested = Array.isArray(state.tissues) ? state.tissues :
    typeof state.tissues === 'string' ? state.tissues.split(',') : DEFAULT_KNEE_TISSUES;
  const record=records.find(r=>r.id===state.selected);
  // A selected deep link is meaningful even when its group was omitted.
  const tissues=KNEE_TISSUES.filter(t=>requested.includes(t)||record?.tissue===t);
  return {body:'female',layer:'skeleton',scene:'knee',selected:record?.id||null,tissues};
}

export function setKneeTissue(state, tissue, visible, records) {
  if(!KNEE_TISSUES.includes(tissue))return normaliseKneeSelection(state,records);
  const value=normaliseKneeSelection(state,records);
  const record=records.find(r=>r.id===value.selected);
  if(!visible&&record?.tissue===tissue)value.selected=null;
  value.tissues=KNEE_TISSUES.filter(t=>t===tissue?visible:value.tissues.includes(t));
  return value;
}

const esc = value => String(value ?? '').replace(/[&<>"']/g, c =>
  ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

export function renderKneeControls(container, state, records, onChange) {
  container.hidden=state.scene!=='knee';
  if(container.hidden){container.replaceChildren();return;}
  container.innerHTML=`<fieldset><legend>SHOW SOURCE GROUPS</legend>${KNEE_TISSUES.map(t=>`<label class="knee-tissue"><input id="knee-tissue-${t}" type="checkbox" data-knee-tissue="${t}" ${state.tissues.includes(t)?'checked':''}><span>${KNEE_LABELS[t]}<small>${records.filter(r=>r.tissue===t).length} source ${t==='attachment'?'annotations':'objects'}</small></span></label>`).join('')}</fieldset><p class="small-note">Selecting an entry reveals its group. Hiding a selected group clears selection. No complete ligaments are modelled.</p>`;
  container.querySelectorAll('[data-knee-tissue]').forEach(input=>input.addEventListener('change',()=>onChange(input.dataset.kneeTissue,input.checked)));
}

export function renderKneeDetail(container, {record:r, state, tab, bookmarked, sourceCard, isolated, onTab, onBookmark, onFocus, onIsolate, onFrame, onReturn}) {
  const gaps=`<section class="knee-gaps" aria-label="Missing knee anatomy"><b>Not a complete joint</b><p>Complete ACL, PCL, MCL and LCL ligament bodies are absent. Tibial/patellar cartilage, capsule and tendons are also missing. The two attachment patches are not ligaments.</p><p>Long-bone objects stay regional; they do not fill whole-body coverage gaps. No joint motion or tissue mechanics is simulated.</p></section>`;
  const frame=`<div class="button-row"><button class="secondary-button" id="knee-frame">Frame knee</button><button class="secondary-button" id="knee-fit-all">Fit all source geometry</button></div>`;
  if(!r){
    container.innerHTML=`<p class="detail-kicker">HRA · FEMALE LEFT KNEE · PARTIAL SAMPLE</p><h2 class="detail-title">A region.<br>Not a complete joint.</h2><p class="detail-copy">Inspect source-aligned bone objects, femoral cartilage and a grouped meniscus object. Optional surface patches show what the source calls anterior and posterior cruciate entheses, not the ligament bodies.</p><p class="review-note">${state.tissues.length?'Tissue colours are editorial categories, not measured properties.':'All source groups are hidden. Enable a group or select a list entry to reveal it.'} Default framing looks closely at the knee; Fit all shows the full extent of the supplied geometry.</p>${frame}${gaps}${sourceCard('hra-knee')}<a class="text-button" href="data/knee-evidence.json" target="_blank" rel="noopener">Source, transformation and gap audit ↗</a><p class="review-note">Draft · no independent medical approval or browser/device acceptance.</p><button class="secondary-button" id="knee-return">← Return to previous body view</button>`;
  }else{
    container.innerHTML=`<p class="detail-kicker">FEMALE LEFT KNEE · ${r.tissue==='attachment'?'SOURCE ANNOTATION':'REGIONAL REFERENCE'}</p><div class="title-row"><h2 class="detail-title">${esc(r.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarked}" aria-label="${bookmarked?'Remove bookmark':'Bookmark structure'}">${bookmarked?'★':'☆'}</button></div><span class="structure-tag">${esc(KNEE_LABELS[r.tissue])}</span><div class="detail-tabs" role="tablist" aria-label="Knee structure details"><button id="about-tab" role="tab" aria-selected="${tab==='about'}" class="${tab==='about'?'active':''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${tab==='sources'}" class="${tab==='sources'?'active':''}">Sources</button></div><div role="tabpanel">${tab==='about'?`<p class="detail-copy">${esc(r.summary)}</p><p class="review-note">${esc(r.coverage)}</p><dl class="metadata"><div><dt>Reference</dt><dd>HRA · Visible Human Female · left knee</dd></div><div><dt>Representation</dt><dd>${esc(r.representation)}</dd></div><div><dt>Source geometry</dt><dd>${r.vertices.toLocaleString()} vertices · ${r.triangles.toLocaleString()} triangles</dd></div></dl><div class="button-row"><button class="primary-button" id="focus-selection">Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${isolated}">${isolated?'Show visible context':'Isolate'}</button></div>${frame}${gaps}`:`${r.sources.map(sourceCard).join('')}<dl class="metadata"><div><dt>Organ version</dt><dd>v1.1 · 6 May 2022; container release v1.3</dd></div><div><dt>Geometry</dt><dd>Original positions, normals and triangles retained. New identifiers, packaging and display materials.</dd></div><div><dt>Source identity</dt><dd>${esc(r.sourceConcept||'No ontology ID supplied; source-name annotation only')}</dd></div><div><dt>Human Atlas approval</dt><dd>Draft · reviewer not assigned</dd></div><div><dt>Content version</dt><dd>0.4.1</dd></div></dl><p class="inline-code">${esc(r.sourceName)}<br>${esc(r.id)}</p><p class="small-note">Upstream reviewer David Rowe is credited by HRA, not engaged as an app reviewer. The ASCT+B vocabulary includes structures for which this model supplies no geometry.</p><div class="download-links"><a href="data/knee-evidence.json" target="_blank" rel="noopener">Full source & gap audit</a><a href="data/knee-source-check.json" target="_blank" rel="noopener">Exact source comparison</a><a href="sources/hra-knee/knee-female-left.md" target="_blank" rel="noopener">Original metadata & licence</a></div>`}</div><p class="review-note">Source-linked draft. Final anatomy, patch interpretation and rendering await independent review.</p><button class="secondary-button" id="knee-return">← Return to previous body view</button>`;
    container.querySelector('#bookmark').addEventListener('click',onBookmark);
    container.querySelector('#about-tab').addEventListener('click',()=>onTab('about'));
    container.querySelector('#sources-tab').addEventListener('click',()=>onTab('sources'));
    container.querySelector('#focus-selection')?.addEventListener('click',onFocus);
    container.querySelector('#isolate-selection')?.addEventListener('click',onIsolate);
  }
  container.querySelector('#knee-frame')?.addEventListener('click',()=>onFrame(false));
  container.querySelector('#knee-fit-all')?.addEventListener('click',()=>onFrame(true));
  container.querySelector('#knee-return').addEventListener('click',onReturn);
}
