export const BODY_VALUES = ['male', 'female'];
export const LAYER_VALUES = ['skin', 'skeleton'];

export function parseView(hash, ids = new Set()) {
  const q = new URLSearchParams(hash.replace(/^#/, ''));
  const body = BODY_VALUES.includes(q.get('body')) ? q.get('body') : 'male';
  const layer = LAYER_VALUES.includes(q.get('layer')) ? q.get('layer') : 'skeleton';
  const scene = ['eye','lower-body','bones','knee'].includes(q.get('scene')) ? q.get('scene') : 'body';
  const value = { body:['lower-body','knee'].includes(scene)?'female':scene==='bones'?'male':body,
    layer:['lower-body','bones','knee'].includes(scene)?'skeleton':layer, scene,
    selected: ids.has(q.get('structure')) ? q.get('structure') : null };
  if(scene==='lower-body' && /^[A-Za-z0-9]{2,16}$/.test(q.get('landmark')||''))value.landmark=q.get('landmark');
  if(scene==='bones' && /^[a-z0-9-]{1,60}$/.test(q.get('group')||''))value.group=q.get('group');
  if(scene==='knee' && q.has('tissues'))value.tissues=q.get('tissues');
  return value;
}

export function encodeView(state) {
  const q = new URLSearchParams({ body: state.body, layer: state.layer });
  if (['eye','lower-body','bones','knee'].includes(state.scene)) q.set('scene', state.scene);
  if (state.selected) q.set('structure', state.selected);
  if (state.scene === 'lower-body' && state.landmark)q.set('landmark',state.landmark);
  if (state.scene === 'bones' && state.group)q.set('group',state.group);
  if (state.scene === 'knee' && Array.isArray(state.tissues))q.set('tissues',state.tissues.join(','));
  return '#' + q.toString();
}

export function matchesQuery(record, query) {
  const text = [record.name, record.sourceName, record.sourceConcept, record.region, ...(record.synonyms || [])].join(' ').toLowerCase();
  return query.toLowerCase().trim().split(/\s+/).every(term => text.includes(term));
}

export function canPublish(record) {
  return record.reviewStatus === 'approved' && Boolean(record.expertReviewer) && Boolean(record.expertReviewedAt);
}
