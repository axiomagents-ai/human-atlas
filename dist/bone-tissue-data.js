// Source-linked teaching schematics. No coordinates are specimen measurements.
export const boneStages = [
  {id:'shaft',name:'Shaft & cortex',scale:'Organ → tissue',title:'Inside a long bone.',intro:'Start with a simplified section through an adult shaft. Select the compact cortex to move into its microscopic organisation.'},
  {id:'osteon',name:'An osteon',scale:'Tissue · micrometre scale',title:'Layers around a canal.',intro:'This teaching section shows a secondary osteon, one organisation found in adult compact bone. The surrounding cortex also contains other lamellar arrangements.'},
  {id:'cell',name:'Cell & surrounding space',scale:'Cell · micrometre scale',title:'The cell and its home.',intro:'An osteocyte is a living cell. A lacuna and canaliculi are spaces in the matrix that accommodate its body and processes.'},
  {id:'evidence',name:'Human evidence',scale:'Published microscopy',title:'Compare with real tissue.',intro:'Two human studies, two imaging methods. The original figures keep their own labels, colours and scale bars.'}
];

export const boneParts = [
  {id:'bt-cortex',stage:'shaft',name:'Compact cortex',text:'Dense bone tissue forms the wall of the shaft.',detail:'This compartment map shows a shaft cross-section, not the internal structure of the selected 3D surface mesh.',sources:['openstax-bone','leeds-bone-types'],next:'osteon'},
  {id:'bt-periosteum',stage:'shaft',name:'Periosteum',text:'A connective-tissue covering on the outer bone surface.',detail:'Its thickness is exaggerated here. This diagram is a shaft section; articular surfaces have a different covering.',sources:['openstax-bone']},
  {id:'bt-endosteum',stage:'shaft',name:'Endosteum',text:'A thin lining along internal bone surfaces.',detail:'The coloured inner ring marks a lining, not a thick separate wall.',sources:['openstax-bone']},
  {id:'bt-marrow',stage:'shaft',name:'Medullary cavity',text:'The central marrow-containing space in the shaft.',detail:'No marrow cell types or donor-specific marrow distribution are drawn.',sources:['openstax-bone']},
  {id:'bt-central-canal',stage:'osteon',name:'Central (Haversian) canal',text:'A channel through an osteon that carries vessels and nerves.',detail:'The two coloured vessel profiles are illustrative. The number, size and positions are not measurements.',sources:['leeds-bone-types','histologyguide-bone']},
  {id:'bt-lamellae',stage:'osteon',name:'Concentric lamellae',text:'Layers of mineralised matrix surround the central canal.',detail:'A transverse teaching view of a secondary osteon. Ring count and circular shape are illustrative.',sources:['leeds-bone-types','histologyguide-bone']},
  {id:'bt-cement-line',stage:'osteon',name:'Cement line',text:'A boundary around a secondary osteon.',detail:'The human THG study uses boundary contrast to distinguish bone structural units. Actual boundaries are irregular.',sources:['histologyguide-bone','genthial2017']},
  {id:'bt-lacunae',stage:'osteon',name:'Osteocyte lacunae',text:'Small spaces in the matrix that house osteocyte cell bodies.',detail:'The dark oval spaces are not drawings of nuclei. Continue to distinguish the cell from the space.',sources:['leeds-bone-types','yu2020'],next:'cell'},
  {id:'bt-canaliculi',stage:'osteon',name:'Canaliculi',text:'Fine matrix channels accommodate osteocyte processes.',detail:'The lines simplify a branching three-dimensional network into a flat teaching map.',sources:['leeds-bone-types','yu2020'],next:'cell'},
  {id:'bt-interstitial',stage:'osteon',name:'Interstitial lamellae',text:'Lamellar matrix occupies spaces between osteons.',detail:'The surrounding fragments illustrate why compact bone is not simply a regular array of identical circles.',sources:['histologyguide-bone','leeds-bone-types']},
  {id:'bt-cell-body',stage:'cell',name:'Osteocyte cell body',text:'The body of a bone cell sits within a lacuna.',detail:'This is a cell-type-specific schematic. It is not a segmented living cell from either evidence figure.',sources:['leeds-bone','yu2020']},
  {id:'bt-lacuna',stage:'cell',name:'Lacuna · space',text:'The cavity in mineralised matrix around the cell body.',detail:'Space and cell are drawn in different colours. The gap is enlarged for readability.',sources:['yu2020','leeds-bone']},
  {id:'bt-process',stage:'cell',name:'Cell process',text:'A thin cellular extension runs into a canaliculus.',detail:'The green extension belongs to the cell. Its shape and branching are illustrative.',sources:['yu2020','leeds-bone']},
  {id:'bt-canaliculus',stage:'cell',name:'Canaliculus · channel',text:'A narrow matrix channel around a cell process.',detail:'The light channel is distinct from its cellular content. The X-ray study reconstructs porosity, not living-cell membranes.',sources:['yu2020']},
  {id:'bt-matrix',stage:'cell',name:'Mineralised matrix',text:'The surrounding extracellular bone material.',detail:'Only a small local relationship is drawn; collagen fibrils and mineral crystals are not individually resolved.',sources:['leeds-bone','yu2020']}
].map(r=>({...r,representation:'schematic',reviewStatus:'draft',expertReviewer:null,expertReviewedAt:null,contentVersion:'0.8.0'}));

export const boneOrigins = {
  'body-male-right':{label:'Male reference · right femur',href:'index.html#body=male&layer=skeleton&scene=body&structure=right-femur'},
  'body-male-left':{label:'Male reference · left femur',href:'index.html#body=male&layer=skeleton&scene=body&structure=left-femur'},
  'bone-right':{label:'Individual male right femur',href:'index.html#body=male&layer=skeleton&scene=bones&structure=bone-fma24474'},
  'bone-left':{label:'Individual male left femur',href:'index.html#body=male&layer=skeleton&scene=bones&structure=bone-fma24475'},
  'lower-right':{label:'Separate female lower-body reference · right femur',href:'index.html#body=female&layer=skeleton&scene=lower-body&structure=lower-femurr'},
  'lower-left':{label:'Separate female lower-body reference · left femur',href:'index.html#body=female&layer=skeleton&scene=lower-body&structure=lower-femurl'}
};
export const boneFigures = ['cortex','network'];
export const boneItems = stage => boneParts.filter(r=>r.stage===stage);
export function normaliseBonePath(value={}) {
  const stage=boneStages.some(s=>s.id===value.stage)?value.stage:'shaft';
  const items=boneItems(stage);
  return {stage,part:items.some(p=>p.id===value.part)?value.part:items[0]?.id||null,
    origin:Object.hasOwn(boneOrigins,value.origin)?value.origin:'body-male-right',
    figure:stage==='evidence'&&boneFigures.includes(value.figure)?value.figure:'cortex',
    level:value.level==='detail'?'detail':'plain'};
}
export function parseBonePath(hash='') {
  const p=new URLSearchParams(hash.replace(/^#/,''));
  return normaliseBonePath(Object.fromEntries(p));
}
export function encodeBonePath(value) {
  const s=normaliseBonePath(value),p=new URLSearchParams({stage:s.stage,origin:s.origin,level:s.level});
  if(s.part)p.set('part',s.part);
  if(s.stage==='evidence')p.set('figure',s.figure);
  return '#'+p;
}
export function bonePathHref(origin='body-male-right') {
  return 'bone.html'+encodeBonePath({origin});
}
