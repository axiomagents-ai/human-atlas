import { layers, rodParts, stages, defaultPath, normalisePath, parsePath, encodePath, isVisionHash } from './pathway-data.js';
import { retinaSVG, rodSVG } from './pathway-visuals.js';

const esc=value=>String(value??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));

export class VisionPath {
  constructor(element,options){this.el=element;this.options=options;this.state=defaultPath();this.zoom=1;this.microPanel='longitudinal';this.renderTicket=0;}
  mount(){
    if(isVisionHash(location.hash))this.state=parsePath(location.hash);
    this.state=normalisePath(this.state);
    history.replaceState(null,'',encodePath(this.state));
    this.render();
  }
  leave(){this.renderTicket++;this.el.replaceChildren();}
  go(stage){this.state=normalisePath({stage});this.zoom=1;history.pushState(null,'',encodePath(this.state));this.render();this.el.querySelector('h1')?.focus({preventScroll:true});}
  setPart(part){
    const restoreFocus=this.el.querySelector('#path-detail-content')?.contains(document.activeElement)?document.activeElement?.dataset.part:null;
    this.state=normalisePath({...this.state,part});
    history.replaceState(null,'',encodePath(this.state));
    this.el.querySelectorAll('[data-part]').forEach(e=>{const selected=e.dataset.part===this.state.part;e.classList.toggle('selected',selected);e.setAttribute('aria-pressed',String(selected));});
    this.renderDetail();
    if(restoreFocus)this.el.querySelector(`#path-detail-content [data-part="${this.state.part}"]`)?.focus({preventScroll:true});
    const record=this.items().find(p=>p.id===this.state.part);this.options.announce(`${record.name}. ${record.text}`);
  }
  items(){return this.state.stage==='retina'?layers:this.state.stage==='rod'?rodParts:[];}
  sourceLinks(ids){return ids.map(id=>{const s=this.options.sources.find(s=>s.id===id);return s?`<a href="${esc(s.url)}" target="_blank" rel="noopener noreferrer">${esc(s.title)} ↗</a>`:'';}).join('');}
  async render(){
    const ticket=++this.renderTicket;
    const s=this.state,stage=stages.find(x=>x.id===s.stage),index=stages.indexOf(stage),isMolecule=s.stage==='molecule';
    const modes=s.stage==='retina'?[['map','Layer map'],['microscopy','Human tissue image']]:s.stage==='rod'?[['map','Cell map'],['microscopy','Human electron microscopy'],['study','2025 study figure']]:[];
    this.el.innerHTML=`<div class="path-heading"><div><span class="eyebrow">PATH 01 · FROM LIGHT TO SIGHT</span><h1 tabindex="-1">${stage.title}</h1><p>${stage.intro}</p></div><button class="secondary-button" id="path-body">← Whole body</button></div>
      <p class="small-note">LEARNING PATHS · Eye → retina → rod → protein &nbsp; <a href="bone.html">New: Bone → tissue → osteocyte ↗</a></p>
      <nav class="path-nav" aria-label="Eye pathway stages"><button id="path-eye"><span>01</span><strong>Eye</strong><small>3D organ reference ↗</small></button>${stages.map(x=>`<button data-stage="${x.id}" ${s.stage===x.id?'aria-current="step"':''}><span>${x.number}</span><strong>${x.name}</strong><small>${x.unit}</small></button>`).join('')}</nav>
      <div class="scale-context"><span class="context-icon" aria-hidden="true">↳</span><p><b>${isMolecule?'A change of dataset and scale.':'A related view at a different scale.'}</b> ${isMolecule?'1 Å = 0.1 nm. These coordinates come from a separate laboratory experiment.':'These views are not a continuous scan of the HRA eye. Each has its own source and specimen context.'}</p><span class="status-tag pending">Draft · review pending</span></div>
      <div class="path-workspace ${isMolecule?'molecular-workspace':''}"><section class="path-canvas" aria-label="${esc(stage.name)} visual explorer"><div class="visual-bar"><div class="visual-modes" aria-label="Representation">${modes.map(([id,name])=>`<button data-mode="${id}" aria-pressed="${s.mode===id}">${name}</button>`).join('')}${isMolecule?'<span class="eyebrow">EXPERIMENTAL MODEL · PDB 6CMO</span>':''}</div>${!isMolecule?'<div class="visual-zoom" aria-label="Image magnification"><button id="path-zoom-out" aria-label="Reduce image magnification">−</button><button id="path-zoom-reset" aria-label="Reset image magnification">100%</button><button id="path-zoom-in" aria-label="Increase image magnification">+</button></div>':''}</div><div class="representation-label">${isMolecule?'Cryo-EM coordinate model · 4.5 Å overall resolution':s.mode==='map'?'Schematic · shapes, colours and proportions are illustrative':s.stage==='retina'?'Adult human retina · confocal fluorescence · source scale bar: 25 µm':s.mode==='study'?'Published Figure 2 · multiple modalities and a schematic':'Human mid-peripheral retina · transmission electron microscopy'}</div><div id="path-visual" class="path-visual ${isMolecule?'molecular-visual':''}" tabindex="${isMolecule?'-1':'0'}" aria-label="${isMolecule?'Molecular viewport':'Scrollable visual. Use magnification buttons, then scroll to inspect.'}"></div><div id="visual-caption" class="visual-caption"></div></section><aside class="path-detail" aria-label="Selected structure explanation"><div id="path-detail-content"></div></aside></div>
      <div class="path-footer"><button class="secondary-button" id="previous-stage">← ${index===0?'Eye reference':stages[index-1].name}</button><span>${index+2} of 4 · anatomy to molecular data</span>${index<2?`<button class="primary-button" id="next-stage">${stages[index+1].name} →</button>`:'<button class="secondary-button" id="restart-path">Return to retinal tissue</button>'}</div>
      <section class="path-evidence"><details><summary>Sources, specimen context & what this view cannot show</summary><div id="path-evidence-body">Loading source record…</div></details></section>`;
    this.el.querySelector('#path-body').addEventListener('click',this.options.onBody);
    this.el.querySelector('#path-eye').addEventListener('click',this.options.onEye);
    this.el.querySelectorAll('[data-stage]').forEach(b=>b.addEventListener('click',()=>this.go(b.dataset.stage)));
    this.el.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>{this.state.mode=b.dataset.mode;this.zoom=1;history.replaceState(null,'',encodePath(this.state));this.render();}));
    this.el.querySelector('#previous-stage').addEventListener('click',()=>index===0?this.options.onEye():this.go(stages[index-1].id));
    this.el.querySelector('#next-stage')?.addEventListener('click',()=>this.go(stages[index+1].id));
    this.el.querySelector('#restart-path')?.addEventListener('click',()=>this.go('retina'));
    this.el.querySelector('#path-zoom-in')?.addEventListener('click',()=>this.setZoom(Math.min(3,this.zoom+.25)));
    this.el.querySelector('#path-zoom-out')?.addEventListener('click',()=>this.setZoom(Math.max(1,this.zoom-.25)));
    this.el.querySelector('#path-zoom-reset')?.addEventListener('click',()=>this.setZoom(1));
    this.renderVisual();this.renderDetail();
    try {
      if(!this.evidence){const r=await fetch('data/pathway-evidence.json');if(!r.ok)throw Error();this.evidence=await r.json();}
      if(ticket!==this.renderTicket)return;
      this.renderEvidence();
    } catch {if(ticket===this.renderTicket)this.el.querySelector('#path-evidence-body').innerHTML='<p>The source record could not load. <a href="data/pathway-evidence.json" target="_blank" rel="noopener">Open it directly</a> or reload the page.</p>';}
  }
  renderVisual(){
    const s=this.state,host=this.el.querySelector('#path-visual'),caption=this.el.querySelector('#visual-caption');
    if(s.stage==='molecule'){
      host.innerHTML='<iframe src="molecule.html" title="Interactive Mol* viewer of PDB 6CMO, an engineered rhodopsin–Gi complex" loading="lazy" allow="fullscreen"></iframe>';
      caption.innerHTML='Drag to rotate; scroll or pinch to zoom. Select a residue to inspect its identity. Use “Find rhodopsin construct” to locate author chain R. <a href="assets/pathway/6cmo.cif" download>Original coordinate file</a>.';return;
    }
    if(s.mode==='map'){
      host.innerHTML=`<div class="visual-inner">${s.stage==='retina'?retinaSVG(s.part):rodSVG(s.part)}</div>`;
      caption.innerHTML=s.stage==='retina'?'A map of common retinal layers, not a measured section. Layer thickness, cell shapes and cell numbers are not proportional; regional specialisations such as the fovea are outside this map.':'A teaching schematic, not a reconstructed cell. Compartments are not to scale, and fine processes and many organelles are omitted. The accessory extension reflects Lewis et al. (2025).';
      host.querySelectorAll('[data-part]').forEach(g=>{g.addEventListener('click',()=>this.setPart(g.dataset.part));g.addEventListener('keydown',e=>{if(e.key==='Enter'||e.key===' '){e.preventDefault();this.setPart(g.dataset.part);}});});
    } else if(s.stage==='retina') {
      host.innerHTML='<div class="visual-inner microscopy-inner"><svg class="source-figure confocal-figure" xmlns="http://www.w3.org/2000/svg" viewBox="185 620 145 278" role="img" aria-label="Adult human retina, Figure 1H left panel. White nuclear labels form bands; green Bassoon labels synaptic regions. The original 25 micrometre scale bar and layer abbreviations are visible."><image href="assets/pathway/cowan-2020-figure1.jpg" width="740" height="1204"/></svg></div>';
      caption.innerHTML='Cowan et al. (2020), Figure 1H, <b>adult retina panel only</b>. Green: Bassoon; white: Hoechst. Viewport framing preserves the original labels and scale bar. Web figure resolution limits useful magnification. <a href="assets/pathway/cowan-2020-figure1.jpg" target="_blank" rel="noopener">Open the complete figure ↗</a> · <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>.';
    } else if(s.mode==='study') {
      host.innerHTML='<div class="visual-inner study-figure"><img src="assets/pathway/lewis-2025-figure2.png" alt="Lewis 2025 Figure 2: human rod TEM above, microtubule and cilium immunofluorescence below left, mouse and human schematics below right."></div>';
      caption.innerHTML='Lewis et al. (2025), complete Figure 2, unchanged. Panel a: TEM (bars 0.4 µm); b: fluorescence (bars 2 µm); c: <b>schematics of mouse and human rods</b>. The schematic has no measured scale. <a href="assets/pathway/lewis-2025-figure2.png" target="_blank" rel="noopener">Open original figure ↗</a> · CC BY 4.0.';
    } else {
      const longitudinal=this.microPanel==='longitudinal';
      host.innerHTML=`<div class="micro-switch"><button data-panel="longitudinal" aria-pressed="${longitudinal}">Along the rods · 1 µm bar</button><button data-panel="cross" aria-pressed="${!longitudinal}">Across the rods · 5 µm bar</button></div><div class="visual-inner microscopy-inner"><svg class="source-figure tem-figure" xmlns="http://www.w3.org/2000/svg" viewBox="${longitudinal?'265 0 735 750':'0 750 1000 470'}" role="img" aria-label="${longitudinal?'Human rod longitudinal TEM, original Figure 1b, with yellow arrows indicating accessory inner segments and a 1 micrometre scale bar.':'Human rod tangential TEM, original Figure 1c. Original pseudocolours identify paired outer and accessory inner segments. The scale bar is 5 micrometres.'}"><image href="assets/pathway/lewis-2025-figure1.png" width="1000" height="1220"/></svg></div>`;
      host.querySelectorAll('[data-panel]').forEach(b=>b.addEventListener('click',()=>{this.microPanel=b.dataset.panel;this.zoom=1;this.renderVisual();}));
      caption.innerHTML=`Lewis et al. (2025), Figure 1${longitudinal?'b':'c'}, <b>human retina</b>. Original ${longitudinal?'yellow arrows mark accessory inner segments':'pseudocolours distinguish paired compartments; they are not natural tissue colours'}. The complete figure also contains mouse panel a. <a href="assets/pathway/lewis-2025-figure1.png" target="_blank" rel="noopener">Open complete figure ↗</a> · CC BY 4.0.`;
    }
    this.setZoom(this.zoom);
  }
  setZoom(zoom){
    this.zoom=zoom;const inner=this.el.querySelector('.visual-inner');if(inner)inner.style.width=`${zoom*100}%`;
    const label=this.el.querySelector('#path-zoom-reset');if(label)label.textContent=`${Math.round(zoom*100)}%`;
    if(zoom===1){const host=this.el.querySelector('#path-visual');host.scrollTop=0;host.scrollLeft=0;}
  }
  renderDetail(){
    const s=this.state,host=this.el.querySelector('#path-detail-content');
    if(s.stage==='molecule'){
      host.innerHTML=`<span class="eyebrow">A RESEARCH SPECIMEN</span><h2>Rhodopsin–Gᵢ complex</h2><p>Rhodopsin helps rods respond to dim light. In native rods it signals through transducin; this experiment instead paired a rhodopsin construct with Gᵢ.</p><dl class="path-metadata"><div><dt>Accession</dt><dd>6CMO</dd></div><div><dt>Method</dt><dd>Single-particle cryo-EM</dd></div><div><dt>Overall resolution</dt><dd>4.5 Å</dd></div><div><dt>Coordinates</dt><dd>Experimental model</dd></div><div><dt>Entry revision</dt><dd>2.2 · 28 May 2025</dd></div></dl><div class="context-card"><b>What you are looking at</b><p>Human rhodopsin is part of a chimera with a bacterial protein. The full model also contains human, rat, bovine and synthetic components.</p><p><b>No retinal ligand is modelled in this entry.</b> It is not a complete molecular snapshot of a living rod.</p></div><div class="path-source-links">${this.sourceLinks(['pdb6cmo','kang2018','uniprot-rho'])}</div><p class="small-note">A ribbon is a representation of protein structure. Colours distinguish components; they are not natural colours.</p><button class="text-button" id="show-molecular-evidence">See chain identities & limitations ↓</button>`;
      host.querySelector('#show-molecular-evidence').addEventListener('click',()=>{const d=this.el.querySelector('.path-evidence details');d.open=true;d.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'});});return;
    }
    const record=this.items().find(p=>p.id===s.part);
    host.innerHTML=`<span class="eyebrow">${s.stage==='retina'?'RETINAL LAYER':'ROD COMPARTMENT'}</span><h2>${esc(record.name)}</h2><p class="path-detail-copy">${esc(record.text)}</p>${record.research?'<div class="research-card"><b>A newer human-specific observation</b><p>The 2025 paper provides microscopy evidence for this structure. Its proposed support function remains an interpretation.</p></div>':''}${s.mode!=='map'?'<p class="image-context-note">This selection refers to the teaching map. The published image retains its own labels; it is not automatically segmented.</p>':''}${record.next?`<button class="primary-button depth-button" data-deeper="${record.next}">${record.next==='rod'?'Explore a rod cell':'Inspect the rhodopsin complex'} <span aria-hidden="true">→</span></button><p class="small-note">Opens a separate source view, not a literal zoom into this specimen.</p>`:''}<div class="part-list" aria-label="${s.stage==='retina'?'Retinal layers':'Rod compartments'}">${this.items().map(r=>`<button data-part="${r.id}" class="${r.id===s.part?'selected':''}" aria-pressed="${r.id===s.part}"><span class="part-marker" ${r.color?`style="background:${r.color}"`:''}></span><span>${esc(r.name)}</span>${r.research?'<small>2025</small>':''}</button>`).join('')}</div><div class="path-source-links">${this.sourceLinks(record.sources)}</div><p class="small-note">Claim and artwork review: pending. Source checking is recorded separately from independent approval.</p>`;
    host.querySelectorAll('[data-part]').forEach(b=>b.addEventListener('click',()=>this.setPart(b.dataset.part)));
    host.querySelector('[data-deeper]')?.addEventListener('click',e=>this.go(e.currentTarget.dataset.deeper));
  }
  renderEvidence(){
    const host=this.el.querySelector('#path-evidence-body'),e=this.evidence,m=e.molecule;
    host.innerHTML=`<div class="evidence-columns"><section><h3>Different specimens, connected concepts</h3><p>${esc(e.transitionRule)}</p><p>Neither the microscopy nor the protein structure comes from the HRA reference body. No cross-specimen alignment is claimed.</p><h3>Schematic limits</h3><p>${esc(e.schematics)}</p></section><section><h3>Human tissue and cell images</h3>${e.microscopy.map(r=>`<p><b>${esc(r.modality)}</b> · ${esc(r.panel)}</p><p>${esc(r.specimen)} ${esc(r.preparation||r.limitation)}</p>`).join('')}<p>Complete original figures remain available from their captions. Figure viewports only frame the relevant source panels; image pixels, labels and scale bars are unchanged.</p></section></div><h3>6CMO · component identities</h3><div class="table-scroll"><table class="data-table"><thead><tr><th>Author chain</th><th>mmCIF label</th><th>Component</th><th>Origin</th></tr></thead><tbody>${m.chains.map(c=>`<tr><td>${c.author}</td><td>${c.label}</td><td>${esc(c.name)}</td><td>${c.organisms.map(esc).join(', ')}</td></tr>`).join('')}</tbody></table></div><p>A glycan is also present (label chain G, author chain C). The archive reports ${m.modelledPolymerResidues.toLocaleString()} modelled of ${m.depositedPolymerResidues.toLocaleString()} deposited polymer residues; ${m.missingPolymerResidues} are unmodelled. These missing parts are not reconstructed by this app.</p><ul>${m.limits.map(x=>`<li>${esc(x)}</li>`).join('')}</ul><h3>Attribution and reusable evidence</h3><p>Confocal image: Cowan et al. (2020), Cell, DOI <a href="https://doi.org/10.1016/j.cell.2020.08.013" target="_blank" rel="noopener">10.1016/j.cell.2020.08.013</a>. Electron microscopy and published comparison: Lewis et al. (2025), Communications Biology 8, 63, DOI <a href="https://doi.org/10.1038/s42003-025-07473-6" target="_blank" rel="noopener">10.1038/s42003-025-07473-6</a>. © respective authors; <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>. Viewport framing is identified beside each image.</p><p>Coordinates: PDB 6CMO, Kang et al., CC0 1.0. Viewer: Mol* contributors, version 5.7.0, <a href="vendor/molstar/LICENSE" target="_blank" rel="noopener">MIT licence</a>.</p><div class="download-links"><a href="data/pathway-evidence.json" download>Specimen & evidence record</a><a href="data/pathway-assets.json" download>Asset provenance & checksums</a><a href="https://files.rcsb.org/pub/pdb/validation_reports/cm/6cmo/6cmo_full_validation.pdf" target="_blank" rel="noopener">wwPDB validation report ↗</a></div><p class="review-note">This pilot remains a private research draft. Its derived diagrams, teaching text and browser interactions have not received independent scientific approval.</p>`;
  }
}
