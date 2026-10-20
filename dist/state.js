export const BODY_VALUES = ['male', 'female'];
export const LAYER_VALUES = ['skin', 'skeleton'];

export function parseView(hash, ids = new Set()) {
  const q = new URLSearchParams(hash.replace(/^#/, ''));
  const body = BODY_VALUES.includes(q.get('body')) ? q.get('body') : 'male';
  const layer = LAYER_VALUES.includes(q.get('layer')) ? q.get('layer') : 'skeleton';
  return { body, layer, scene: q.get('scene') === 'eye' ? 'eye' : 'body',
    selected: ids.has(q.get('structure')) ? q.get('structure') : null };
}

export function encodeView(state) {
  const q = new URLSearchParams({ body: state.body, layer: state.layer });
  if (state.scene === 'eye') q.set('scene', 'eye');
  if (state.selected) q.set('structure', state.selected);
  return '#' + q.toString();
}

export function matchesQuery(record, query) {
  const text = [record.name, record.sourceName, record.sourceConcept, record.region, ...(record.synonyms || [])].join(' ').toLowerCase();
  return query.toLowerCase().trim().split(/\s+/).every(term => text.includes(term));
}

export function canPublish(record) {
  return record.reviewStatus === 'approved' && Boolean(record.expertReviewer) && Boolean(record.expertReviewedAt);
}
