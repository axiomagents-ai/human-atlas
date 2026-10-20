const esc = value => String(value ?? '').replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export function normaliseBonesSelection(state, records) {
  if (state.scene !== 'bones') return state;
  const value = { ...state, body: 'male', layer: 'skeleton' };
  delete value.landmark;
  const record = records.find(r => r.id === value.selected);
  value.selected = record?.id || null;
  if (typeof value.group !== 'string' || !records.some(r => r.overviewId === value.group) ||
      (record && value.group && record.overviewId !== value.group)) delete value.group;
  return value;
}

export function bonesForView(state, records) {
  return state.group ? records.filter(r => r.overviewId === state.group) : records;
}

export function overviewForBone(record) {
  return { body: 'male', layer: 'skeleton', scene: 'body', selected: record?.overviewId || null };
}

export function renderBonesDetail(container, { record, records, state, tab, bookmarked, sourceCard, isolated,
  onSelect, onTab, onBookmark, onFocus, onIsolate, onOverview, onAll }) {
  if (!record) {
    const examples = ['bone-fma12525', 'bone-fma9165', 'bone-fma24436', 'bone-fma24483']
      .map(id => records.find(r => r.id === id)).filter(Boolean);
    container.innerHTML = `<p class="detail-kicker">MALE · SOURCE-IDENTIFIED SKELETON</p>
      <h2 class="detail-title">A name for<br>each selection.</h2>
      <p class="detail-intro">Find individual vertebrae, ribs and hand or foot bones. This is the same BodyParts3D reference frame as the overview, with each source-identified entry selectable on its own.</p>
      <div class="lower-intro"><span class="eyebrow">TRY A STRUCTURE</span>${examples.map(r => `<button class="structure-item" data-bone-example="${esc(r.id)}">${esc(r.name)} <span>›</span></button>`).join('')}</div>
      <p class="review-note"><b>${records.length} source entries, not a complete bone count.</b> The three sternum parts are separate selections. One exact duplicate hyoid file is omitted. Four catalogue foot sesamoid meshes are unavailable; coccyx and ear ossicles have no separate entries in this packet.</p>
      <p class="small-note">Original upstream reduced meshes are retained without further decimation. Fine landmarks, cartilage and ligaments are not added. Independent medical and browser/device review remain open.</p>
      ${state.group ? '<button class="secondary-button" id="bones-all">Show all detailed entries</button>' : ''}
      <button class="secondary-button" id="bones-overview">← Whole-body overview</button>${sourceCard('bodyparts3d')}`;
    container.querySelectorAll('[data-bone-example]').forEach(b => b.addEventListener('click', () => onSelect(b.dataset.boneExample, true)));
    container.querySelector('#bones-all')?.addEventListener('click', onAll);
    container.querySelector('#bones-overview').addEventListener('click', () => onOverview());
    return;
  }
  container.innerHTML = `<p class="detail-kicker">${esc(record.region.toUpperCase())} · ${esc(record.category.toUpperCase())}</p>
    <div class="title-row"><h2 class="detail-title">${esc(record.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarked}" aria-label="${bookmarked ? 'Remove bookmark' : 'Bookmark structure'}">${bookmarked ? '★' : '☆'}</button></div>
    <span class="structure-tag"><span class="dot"></span>BodyParts3D · male reference</span>
    <div class="detail-tabs" role="tablist" aria-label="Structure details"><button id="about-tab" role="tab" aria-selected="${tab === 'about'}" class="${tab === 'about' ? 'active' : ''}">Overview</button><button id="sources-tab" role="tab" aria-selected="${tab === 'sources'}" class="${tab === 'sources' ? 'active' : ''}">Sources</button></div>
    <div role="tabpanel">${tab === 'about' ? `<p class="detail-copy">${esc(record.summary)}</p>
      <dl class="metadata"><div><dt>Side</dt><dd>${esc(record.side)}</dd></div><div><dt>Type</dt><dd>${esc(record.category)}</dd></div><div><dt>Representation</dt><dd>Source-derived reconstruction</dd></div><div><dt>Triangles</dt><dd>${record.triangles.toLocaleString()} · retained from source</dd></div></dl>
      <div class="button-row"><button class="primary-button" id="focus-selection">Focus</button><button class="secondary-button" id="isolate-selection" aria-pressed="${isolated}">${isolated ? 'Show context' : 'Isolate'}</button></div>
      <button class="secondary-button" id="bones-overview">← ${record.overviewId ? 'Open overview entry' : 'Whole-body overview'}</button>
      ${record.excludedDuplicateMeshes.length ? '<p class="review-note">The source supplies identical hyoid geometry twice. This detailed scene keeps one copy, while recording both catalogue files. It does not show two hyoid bones.</p>' : ''}
      <p class="review-note">Source-linked draft. Final shape, laterality, labels and source fidelity await independent anatomical review.</p>
      <p class="small-note">No landmark pins, measured fine detail, joint cartilage or ligament geometry are implied by this view. Source colour is replaced by an illustrative material.</p>` : `${sourceCard('bodyparts3d')}${sourceCard(record.reference)}
      <dl class="metadata"><div><dt>Source concept</dt><dd>${esc(record.sourceConcept)}</dd></div><div><dt>Exact source name</dt><dd>${esc(record.sourceName)}</dd></div><div><dt>Retained source files</dt><dd>${esc(record.sourceMeshes.join(', '))}</dd></div><div><dt>Content version</dt><dd>${esc(record.contentVersion)} · draft</dd></div><div><dt>Expert approval</dt><dd>None · reviewer not assigned</dd></div></dl>
      <p class="small-note">${esc(record.identityEvidence)}. Millimetres/Z-up were converted to metres/Y-up using the same transform as the overview. Original ordered triangles and vertices are retained, with Float32 encoding and recalculated shading normals.</p>
      <p class="small-note">The official current licence is CC BY 4.0. Older OBJ header notices are preserved in the audit. This upstream 99%-reduction release is not a high-resolution scan.</p>
      <div class="download-links"><a href="data/male-bones-evidence.json" target="_blank" rel="noopener">Dataset and duplicate audit ↗</a><a href="data/male-bones.json" target="_blank" rel="noopener">Individual-entry register ↗</a></div>`}</div>`;
  container.querySelector('#bookmark').addEventListener('click', onBookmark);
  container.querySelector('#about-tab').addEventListener('click', () => onTab('about'));
  container.querySelector('#sources-tab').addEventListener('click', () => onTab('sources'));
  container.querySelector('#focus-selection')?.addEventListener('click', onFocus);
  container.querySelector('#isolate-selection')?.addEventListener('click', onIsolate);
  container.querySelector('#bones-overview')?.addEventListener('click', () => onOverview(record));
}
