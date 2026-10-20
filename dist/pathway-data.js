export const layers = [
  {id:'rpe',name:'Retinal pigment epithelium',short:'RPE',y:62,h:38,color:'#a28267',text:'A pigmented support layer beside the photoreceptors. It is distinct from the neural retina.',sources:['webvision'],scale:'Tissue'},
  {id:'segments',name:'Photoreceptor segments',short:'Segments',y:100,h:130,color:'#cedbc7',text:'The outer and inner segments of rods and cones sit on this side of the neural retina, near the pigment epithelium.',sources:['webvision','lewis2025'],next:'rod',scale:'Tissue → cell'},
  {id:'elm',name:'External limiting membrane',short:'ELM',y:230,h:12,color:'#8fa48b',text:'A junctional boundary involving Müller cells and photoreceptors, rather than a separate sheet of cells.',sources:['webvision'],scale:'Tissue'},
  {id:'onl',name:'Outer nuclear layer',short:'ONL',y:242,h:82,color:'#dbd4e4',text:'Contains rod and cone cell bodies and nuclei. One photoreceptor extends across several named layers.',sources:['webvision','cowan2020'],next:'rod',scale:'Tissue → cell'},
  {id:'opl',name:'Outer plexiform layer',short:'OPL',y:324,h:42,color:'#e7d5bc',text:'A region of synaptic contacts involving photoreceptors, bipolar cells and horizontal cells.',sources:['webvision'],scale:'Tissue'},
  {id:'inl',name:'Inner nuclear layer',short:'INL',y:366,h:76,color:'#d7dce8',text:'Contains nuclei of bipolar, horizontal and amacrine cells, as well as Müller glia.',sources:['webvision','cowan2020'],scale:'Tissue'},
  {id:'ipl',name:'Inner plexiform layer',short:'IPL',y:442,h:77,color:'#d4e2d8',text:'A synaptic region where bipolar, amacrine and ganglion cells interact.',sources:['webvision'],scale:'Tissue'},
  {id:'gcl',name:'Ganglion cell layer',short:'GCL',y:519,h:42,color:'#dbcbd2',text:'Contains ganglion cell bodies and displaced amacrine cells.',sources:['webvision'],scale:'Tissue'},
  {id:'nfl',name:'Nerve fibre layer',short:'NFL',y:561,h:37,color:'#dadfc9',text:'Ganglion cell axons travel along this layer toward the optic nerve.',sources:['webvision'],scale:'Tissue'},
  {id:'ilm',name:'Internal limiting membrane',short:'ILM',y:598,h:12,color:'#92aba1',text:'The inner boundary of the retina, adjacent to the vitreous.',sources:['webvision'],scale:'Tissue'}
];

export const rodParts = [
  {id:'outer-segment',name:'Outer segment & discs',text:'Membrane discs hold rhodopsin, the light-sensitive receptor that starts rod phototransduction. The drawn discs are illustrative; their number is not a measurement.',sources:['uniprot-rho','lewis2025'],next:'molecule'},
  {id:'connecting-cilium',name:'Connecting cilium',text:'A narrow connection between the inner and outer segments. It is separate from the accessory inner segment.',sources:['lewis2025','cowan2020']},
  {id:'inner-segment',name:'Inner segment',text:'This region contains much of the cell’s metabolic and biosynthetic machinery, including mitochondria.',sources:['lewis2025']},
  {id:'accessory',name:'Accessory inner segment',text:'The 2025 study describes an extension alongside the outer segment, containing microtubules and, toward its base, mitochondria. Mechanical support is a proposed role.',sources:['lewis2025'],research:true},
  {id:'mitochondria',name:'Mitochondria',text:'These organelles help supply cellular energy. In the human rods studied, they occur in the inner segment and the base of its accessory extension.',sources:['nhgri-mito','lewis2025']},
  {id:'nucleus',name:'Nucleus',text:'The nucleus contains the cell’s nuclear DNA. Rod nuclei lie within the outer nuclear layer.',sources:['nhgri-nucleus','webvision']},
  {id:'terminal',name:'Synaptic terminal',text:'The rod’s terminal belongs to the outer plexiform layer, where it communicates with other retinal neurons.',sources:['webvision','cowan2020']}
];

export const stages = [
  {id:'retina',number:'02',name:'Retinal tissue',unit:'µm · tissue',title:'Read the layers.',intro:'The retina has a layered organisation. Start with the map, then compare it with a real human tissue image.'},
  {id:'rod',number:'03',name:'Rod photoreceptor',unit:'µm · cell',title:'Meet a light-sensing cell.',intro:'A rod spans several retinal layers. Explore its compartments, then inspect the microscopy behind the newer human-specific detail.'},
  {id:'molecule',number:'04',name:'Rhodopsin complex',unit:'Å · molecular model',title:'From cell to protein.',intro:'Rhodopsin sits in rod disc membranes. Here, a separate experimental structure lets you inspect a research construct containing human rhodopsin.'}
];

// Availability of an interactive view never means scientific approval.
for(const record of [...layers,...rodParts])Object.assign(record,{
  reviewStatus:'draft',expertReviewer:null,expertReviewedAt:null,contentVersion:'0.2.0'
});

export const defaultPath = () => ({stage:'retina',part:'segments',mode:'map'});
export const isVisionHash = hash => new URLSearchParams(hash.replace(/^#/, '')).get('path')==='vision';
export function normalisePath(value={}) {
  const stage=stages.some(s=>s.id===value.stage)?value.stage:'retina';
  const items=stage==='retina'?layers:stage==='rod'?rodParts:[];
  const part=items.some(p=>p.id===value.part)?value.part:items[stage==='retina'?1:0]?.id||null;
  const modes=stage==='retina'?['map','microscopy']:stage==='rod'?['map','microscopy','study']:['model'];
  return {stage,part,mode:modes.includes(value.mode)?value.mode:modes[0]};
}
export function parsePath(hash) {
  const p=new URLSearchParams(hash.replace(/^#/,''));
  return normalisePath({stage:p.get('stage'),part:p.get('part'),mode:p.get('mode')});
}
export function encodePath(value) {
  const s=normalisePath(value),p=new URLSearchParams({path:'vision',stage:s.stage,mode:s.mode});
  if(s.part)p.set('part',s.part);
  return '#'+p;
}
