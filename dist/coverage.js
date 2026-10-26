// Coverage describes this pinned reference, never the presence of anatomy in a person.
export function isModelled(state, record) {
  return Boolean(record && (state.scene !== 'body' || record.available?.[state.body]));
}

export function modelSelectionId(state, records) {
  const record = records.find(r => r.id === state.selected);
  return isModelled(state, record) ? record.id : null;
}

export function coverageCounts(records, body) {
  const modelled = records.filter(r => r.available?.[body]).length;
  return { modelled, missing: records.length - modelled, total: records.length };
}

export function normaliseBodyView(state, records) {
  if (state.scene !== 'body') return state;
  const value = { ...state };
  delete value.landmark;
  delete value.group;
  const record = records.find(r => r.id === value.selected);
  value.selected = record?.id || null;
  if (record) value.layer = record.layer;
  return value;
}

export function switchReference(state, body, records) {
  return normaliseBodyView({
    body: body === 'female' ? 'female' : 'male',
    layer: state.layer,
    scene: 'body',
    selected: state.scene === 'body' ? state.selected : null
  }, records);
}

// Same named bone and side, in a separate reference. Not spatial registration.
const regionalLinks = {
  'left-hip': 'lower-pelvisl', 'right-hip': 'lower-pelvisr',
  'left-femur': 'lower-femurl', 'right-femur': 'lower-femurr',
  'left-patella': 'lower-patellal', 'right-patella': 'lower-patellar',
  'left-tibia': 'lower-tibial', 'right-tibia': 'lower-tibiar',
  'left-fibula': 'lower-fibulal', 'right-fibula': 'lower-fibular'
};

export function regionalAlternative(record, records) {
  const target = records.find(r => r.id === regionalLinks[record?.id]);
  return target && target.side === record.side &&
    target.name.toLowerCase() === record.name.toLowerCase() ? target : null;
}

const esc = value => String(value ?? '').replace(/[&<>"']/g, c =>
  ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

export function renderMissingDetail(container, { record, body, lower, bookmarked, sourceCard, onBookmark, onReference, onRegional }) {
  const alternative = regionalAlternative(record, lower);
  const bodyName = body === 'female' ? 'Female' : 'Male';
  container.innerHTML = `<p class="detail-kicker">${esc(record.region.toUpperCase())} · COVERAGE GAP</p>
    <div class="title-row"><h2 class="detail-title">${esc(record.name)}</h2><button class="bookmark-button" id="bookmark" aria-pressed="${bookmarked}" aria-label="${bookmarked ? 'Remove bookmark' : 'Bookmark structure'}">${bookmarked ? '★' : '☆'}</button></div>
    <span class="structure-tag gap-tag">Not modelled in this reference</span>
    <p class="detail-copy">${esc(record.summary)}</p>
    <p class="review-note"><b>${bodyName} whole-body coverage gap.</b> There is no mapped geometry for this entry in the pinned ${body === 'female' ? 'HRA v1.3 female' : 'BodyParts3D male'} reference. This describes our current dataset, not an anatomical absence. No substitute bone is displayed.</p>
    <section class="reference-options" aria-label="Separate references"><span class="eyebrow">EXPLORE ANOTHER REFERENCE</span>
    ${record.available.male ? '<button class="primary-button" id="gap-male">Open male reference →</button><p class="small-note">BodyParts3D adult male. The same named entry opens in a different source body; geometry and proportions are not registered or interchangeable.</p>' : ''}
    ${alternative ? `<button class="secondary-button" id="gap-regional">Open female lower-body reference →</button><p class="small-note">BMFToolkit · ${esc(alternative.name)}. The authors constructed bilateral symmetry from right-side female bones. This separate regional model is not aligned to HRA and does not fill its whole-body gap.</p>` : ''}</section>
    ${body === 'female' && record.id === 'sternum' ? '<p class="review-note"><b>New qualified source audit.</b> Two objects from the current HRA female assembly can be inspected separately. Whole-sternum completeness and a manubrium identifier conflict remain unresolved; they do not fill this reference gap.</p><a class="text-button" href="sternum.html">Inspect the female sternum source audit →</a>' : ''}
    ${body === 'female' ? `<a class="text-button gap-inventory-link" href="female-coverage.html#entry=${encodeURIComponent(record.id)}">Inspect current-source inventory →</a>` : ''}
    <dl class="metadata"><div><dt>Side</dt><dd>${esc(record.side)}</dd></div><div><dt>Stable entry</dt><dd>${esc(record.id)}</dd></div><div><dt>Geometry here</dt><dd>Not available</dd></div><div><dt>Project approval</dt><dd>Draft · no expert approval</dd></div></dl>
    ${sourceCard(body === 'female' ? 'hra' : 'bodyparts3d')}${sourceCard(record.reference)}
    <a class="text-button" href="data/coverage-evidence.json" target="_blank" rel="noopener">Coverage and reference-link evidence ↗</a>`;
  container.querySelector('#bookmark').addEventListener('click', onBookmark);
  container.querySelector('#gap-male')?.addEventListener('click', () => onReference('male'));
  container.querySelector('#gap-regional')?.addEventListener('click', () => onRegional(alternative.id));
}
