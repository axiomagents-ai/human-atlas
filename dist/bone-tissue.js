import {boneStages,boneParts,boneItems,boneOrigins,normaliseBonePath,parseBonePath,encodeBonePath} from './bone-tissue-data.js';
import {boneDrawing} from './bone-tissue-visuals.js';
const $=id=>document.getElementById(id);
const esc=v=>String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
let state=parseBonePath(location.hash),evidence,sources=[],zoom=1,toastTimer;
let saved=[];
try{const value=JSON.parse(localStorage.getItem('human-atlas-bone-views-v1')||'[]');if(Array.isArray(value))saved=[...new Set(value.filter(x=>typeof x==='string'&&x.startsWith('#')).map(x=>encodeBonePath(parseBonePath(x))))].slice(0,60);}catch{}
function toast(message){$('toast').textContent=message;$('toast').classList.add('show');clearTimeout(toastTimer);toastTimer=setTimeout(()=>$('toast').classList.remove('show'),3000);}
function go(value,focus){state=normaliseBonePath({...state,...value});const hash=encodeBonePath(state);if(location.hash!==hash)history.pushState(null,'',hash);render();if(focus)$(focus)?.focus({preventScroll:true});}
function sourceLinks(ids){return ids.map(id=>{
  const s=sources.find(s=>s.id===id);return s?`<div class="source-card"><a href="${esc(s.url)}" target="_blank" rel="noopener">${esc(s.title)} ↗</a><small>${esc(s.section)}</small></div>`:'';
}).join('');}
function render(){
  const stage=boneStages.find(s=>s.id===state.stage),index=boneStages.indexOf(stage),items=boneItems(state.stage),origin=boneOrigins[state.origin];
  $('origin-note').textContent=`Entry reference: ${origin.label}. The diagrams are generic teaching views. The human tissue figures come from separate donors; they are not registered to this 3D reference.`;
  $('return-reference').href=origin.href;$('return-reference').textContent='← Return to '+(state.origin.startsWith('lower')?'the separate femur reference':'the selected femur');
  $('bone-stages').innerHTML=boneStages.map((s,i)=>`<a class="bt-step" href="${encodeBonePath({...state,stage:s.id,part:null})}" ${s.id===state.stage?'aria-current="step"':''}><b>${String(i+1).padStart(2,'0')}</b><span>${esc(s.name)}</span></a>`).join('');
  $('bone-parts').innerHTML=items.length?items.map(p=>`<button class="bt-part" data-part="${p.id}" aria-pressed="${state.part===p.id}">${esc(p.name)}</button>`).join(''):'<p class="bt-empty">Compare the two source figures. Image pixels are not selectable or automatically segmented.</p>';
  $('part-count').textContent=items.length||'';
  $('stage-title').textContent=stage.title;$('stage-scale').textContent=stage.scale.toUpperCase();$('stage-intro').textContent=stage.intro;
  $('representation').textContent=state.stage==='evidence'?'PUBLISHED HUMAN EVIDENCE':'TEACHING SCHEMATIC · NOT TO SCALE';
  $('visual-context').textContent=state.stage==='evidence'?'The complete original figure is displayed. Enlarging it adds no source detail. Scale bars belong to the original panels; this viewer provides no additional measurement calibration.':'This is a separate explanatory diagram. Geometry, cell counts, thicknesses and colours are illustrative. No measured section through the selected femur is claimed.';
  $('previous-step').disabled=index===0;$('next-step').disabled=index===boneStages.length-1;
  $('previous-step').onclick=()=>go({stage:boneStages[index-1].id,part:null},'stage-title');
  $('next-step').onclick=()=>go({stage:boneStages[index+1].id,part:null},'stage-title');
  $('stage-title').tabIndex=-1;
  document.querySelectorAll('[data-level]').forEach(b=>{b.setAttribute('aria-pressed',String(state.level===b.dataset.level));b.onclick=()=>{go({level:b.dataset.level});document.querySelector(`[data-level="${state.level}"]`)?.focus({preventScroll:true});};});
  if(state.stage==='evidence')renderImage();else{$('bone-visual').innerHTML=boneDrawing(state.stage,state.part);bindParts($('bone-visual'));}
  bindParts($('bone-parts'));renderDetail();renderSaved();
}
function bindParts(host){
  host.querySelectorAll('[data-part]').forEach(b=>{
    b.addEventListener('click',()=>{go({part:b.dataset.part});const selector=host.id==='bone-parts'?'#bone-parts':'#bone-visual';document.querySelector(`${selector} [data-part="${state.part}"]`)?.focus({preventScroll:true});$('announcement').textContent=boneParts.find(p=>p.id===state.part).name;});
    b.addEventListener('keydown',e=>{
      if(b.tagName.toLowerCase()!=='button'&&['Enter',' '].includes(e.key)){e.preventDefault();b.dispatchEvent(new MouseEvent('click'));}
      if(host.id==='bone-parts'&&['ArrowDown','ArrowUp','Home','End'].includes(e.key)){
        e.preventDefault();const buttons=[...host.querySelectorAll('[data-part]')],i=buttons.indexOf(b),next=e.key==='Home'?0:e.key==='End'?buttons.length-1:(i+(e.key==='ArrowDown'?1:-1)+buttons.length)%buttons.length;buttons[next].focus();
      }
    });
  });
}
function renderDetail(){
  const p=boneParts.find(p=>p.id===state.part);
  if(p){
    $('bone-detail').innerHTML=`<span class="eyebrow">SELECTED STRUCTURE</span><h2>${esc(p.name)}</h2><p class="bt-copy">${esc(p.text)}</p>${state.level==='detail'?`<p class="bt-extra">${esc(p.detail)}</p>`:''}${p.next?`<button class="primary-button" id="go-deeper">${p.next==='osteon'?'Explore an osteon':'Distinguish cell from space'} →</button>`:''}${state.stage==='cell'?'<div class="bt-space-key"><span><i></i>Cell</span><span><i></i>Surrounding space</span></div>':''}<p class="review-note">Draft teaching schematic. Source checking is separate from independent medical approval.</p>${sourceLinks(p.sources)}`;
    $('go-deeper')?.addEventListener('click',()=>go({stage:p.next,part:null},'stage-title'));
  }else{
    const f=evidence?.figures.find(f=>f.id===state.figure);
    $('bone-detail').innerHTML=f?`<span class="eyebrow">${esc(f.modality)}</span><h2>${esc(f.title)}</h2><p class="bt-copy">${esc(f.lesson)}</p><p class="bt-extra">${esc(f.specimen)}</p>${state.level==='detail'?`<p class="bt-extra">${esc(f.preparation)}</p><p class="bt-extra">${esc(f.limitation)}</p>`:''}<p class="review-note">${esc(f.representation)}. Neither source is a living-cell recording or part of the whole-body reference.</p>${sourceLinks([f.source])}`:'<p class="bt-empty">Evidence could not load. Open the source record below for the original references.</p>';
  }
}
function renderImage(){
  zoom=1;const f=evidence?.figures.find(f=>f.id===state.figure);
  if(!f){$('bone-visual').innerHTML='<div class="bt-image-error">The evidence metadata could not load. <a href="data/bone-tissue-evidence.json">Open its source record</a> or reload to retry.</div>';return;}
  $('bone-visual').innerHTML=`<div class="bt-image-tools" role="group" aria-label="Evidence figures">${evidence.figures.map(r=>`<button data-figure="${r.id}" aria-pressed="${r.id===f.id}">${esc(r.short)}</button>`).join('')}<div class="bt-image-zoom" role="group" aria-label="Image zoom relative to fitted figure"><button id="image-minus" aria-label="Reduce image size" disabled>−</button><output id="image-zoom" aria-live="polite">1× fit</output><button id="image-plus" aria-label="Enlarge image">+</button><button id="image-fit">Fit figure</button></div></div><div class="bt-image-scroll" id="image-scroll" tabindex="0" role="region" aria-label="Published figure. Scroll or use arrow keys to pan when enlarged."><img id="evidence-image" src="${esc(f.file)}" width="${f.width}" height="${f.height}" alt="${esc(f.alt)}"></div><p class="bt-image-caption"><b>${esc(f.captionLabel)}</b> ${esc(f.caption)}<br>${esc(f.credit)} · <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a> · <a href="${esc(f.file)}" target="_blank" rel="noopener">Open complete figure ↗</a></p>`;
  $('evidence-image').addEventListener('error',()=>{$('image-scroll').innerHTML='<div class="bt-image-error">The source image could not load. Reload to retry; the original paper is linked in the explanation.</div>';});
  document.querySelectorAll('[data-figure]').forEach(b=>b.onclick=()=>{go({figure:b.dataset.figure});document.querySelector(`[data-figure="${state.figure}"]`)?.focus({preventScroll:true});});
  $('image-plus').onclick=()=>setZoom(zoom+.5);$('image-minus').onclick=()=>setZoom(zoom-.5);$('image-fit').onclick=()=>setZoom(1);
  setZoom(1);
}
function setZoom(value){zoom=Math.max(1,Math.min(4,value));const img=$('evidence-image'),viewport=$('image-scroll'),f=evidence?.figures.find(f=>f.id===state.figure);if(!img||!viewport||!f)return;const fit=Math.min(viewport.clientWidth,viewport.clientHeight*f.width/f.height,f.width);img.style.width=(fit*zoom)+'px';img.style.margin='0 auto';$('image-zoom').textContent=zoom+'× fit';$('image-minus').disabled=zoom===1;$('image-plus').disabled=zoom===4;if(zoom===1){viewport.scrollLeft=0;viewport.scrollTop=0;}}
function renderSaved(){
  const current=encodeBonePath(state),active=saved.includes(current);$('save-view').setAttribute('aria-pressed',String(active));$('save-view').textContent=active?'★ Saved view':'☆ Save view';
  $('saved-count').textContent=saved.length;$('saved-views').innerHTML=saved.length?saved.map(hash=>{const s=parseBonePath(hash),part=boneParts.find(p=>p.id===s.part),name=part?.name||evidence?.figures.find(f=>f.id===s.figure)?.short||'Human evidence';return `<a href="${esc(hash)}">${esc(name)} · ${esc(boneOrigins[s.origin].label)}</a>`;}).join(''):'<p class="bt-empty">Saved only in this browser.</p>';
}
function renderEvidence(){
  if(!evidence)return;
  $('evidence-body').innerHTML=`<div class="bt-evidence-grid"><section><h3>A deliberate change of specimen.</h3><p>${esc(evidence.transitionRule)}</p><h3>What the diagrams mean</h3><p>${esc(evidence.schematicLimits)}</p></section><section><h3>Review status</h3><p>All 15 content records and three diagrams are drafts. Expert reviewer: not assigned. Final browser, Mac and iPad acceptance: pending. No phase is formally accepted.</p><p>The source studies have their own methods and review history; they do not approve the Human Atlas presentation.</p></section></div><h3>Image and preparation context</h3>${evidence.figures.map(f=>`<section><h4>${esc(f.title)}</h4><p>${esc(f.specimen)} ${esc(f.preparation)}</p><p>${esc(f.limitation)}</p><p>${esc(f.scaleNote)}</p>${sourceLinks([f.source])}</section>`).join('')}<h3>Claim-to-source record</h3><div class="table-scroll"><table class="data-table"><thead><tr><th>Teaching target</th><th>Supporting source IDs</th><th>Review</th></tr></thead><tbody>${boneParts.map(r=>`<tr><td>${esc(r.name)}</td><td>${r.sources.map(esc).join(', ')}</td><td>Draft · unapproved</td></tr>`).join('')}</tbody></table></div><div class="download-links"><a href="data/bone-tissue-evidence.json" download>Specimen & evidence record</a><a href="data/bone-tissue-assets.json" download>Image provenance & checksums</a><a href="data/bone-tissue-check.json" target="_blank" rel="noopener">Engineering check record</a></div>`;
}
$('copy-link').onclick=async()=>{try{await navigator.clipboard.writeText(new URL('bone.html'+encodeBonePath(state),location.href).href);toast('View link copied');}catch{toast('Copy the current address from your browser to share this view.');}};
$('save-view').onclick=()=>{const hash=encodeBonePath(state);if(saved.includes(hash))saved=saved.filter(h=>h!==hash);else saved=[hash,...saved].slice(0,60);try{localStorage.setItem('human-atlas-bone-views-v1',JSON.stringify(saved));toast('Saved views updated in this browser');}catch{toast('Saved for this session; browser storage is unavailable.');}renderSaved();};
window.addEventListener('hashchange',()=>{state=parseBonePath(location.hash);render();});
window.addEventListener('resize',()=>{if(state.stage==='evidence')setZoom(zoom);});
render();
try{
  [evidence,sources]=await Promise.all(['bone-tissue-evidence','sources'].map(async f=>{const r=await fetch('data/'+f+'.json');if(!r.ok)throw new Error('Source metadata unavailable');return r.json();}));
  renderEvidence();render();
}catch{ $('evidence-body').innerHTML='<p>Source metadata could not load. <a href="data/bone-tissue-evidence.json">Open the evidence record</a> or reload to retry.</p>';toast('Source metadata could not load. Diagrams remain available.'); }
