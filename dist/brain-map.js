import {brainParts} from './brain-content.js';
export function brainMap(){
 const box=(id,x,y,w,lines,fill='#c6d2bd')=>{const r=brainParts.find(p=>p.id==='br-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="90" rx="12" fill="${fill}" stroke="#a7b7a0"/>${lines.map((s,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1340" role="group" aria-labelledby="br-title br-desc"><title id="br-title">Neural tissue, neuronal components and signalling concepts</title><desc id="br-desc">Original qualitative concept. Cortical gray matter differs from underlying white matter; deeper gray nuclei also exist. An illustrative neuron shows soma, branching dendrites and axon with selected myelin segments. CNS glia differ from neurons. Axonal action potentials differ from chemical synaptic transmission; inputs can increase or decrease firing likelihood. No traced human cell, measured signal or complete circuit is supplied.</desc><defs><marker id="br-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#708b77"/></marker></defs><rect width="900" height="1340" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">BRAIN · TISSUE, CELLS AND COMMUNICATION</text><text x="35" y="61" font-size="12">Original concept · not registered to atlas regions · no measured cells or neural activity</text>
 ${box('gray',35,95,395,['Cortical gray matter','Cell bodies, dendrites and glia'])}
 ${box('white',470,95,395,['White matter','Many myelinated axons and glia'],'#ded8bd')}
 <text x="35" y="222" font-size="12">Gray matter also forms deeper nuclei; a gross region surface is not microscopic tissue.</text>
 <text x="35" y="272" font-size="14" letter-spacing="1.5">ILLUSTRATIVE NEURON · SHAPE AND BRANCHING VARY</text>
 <g stroke="#8aa187" fill="none" stroke-width="5" stroke-linecap="round"><path d="M251 390L175 340L125 320M175 340L155 290M245 407L167 430L110 465M167 430L115 405M265 374L235 315L242 291M295 370L325 320L355 305M310 410L378 410L730 410L770 375M730 410L777 443"/><path d="M368 410H715" stroke="#a18b73" stroke-width="8"/></g>
 <ellipse cx="282" cy="395" rx="43" ry="39" fill="#bfd0b8" stroke="#8aa187" stroke-width="3"/><circle cx="282" cy="395" r="14" fill="#809b81"/>
 <g fill="#ddcfab" stroke="#b6a887" stroke-width="2"><rect x="405" y="396" width="60" height="28" rx="10"/><rect x="493" y="396" width="60" height="28" rx="10"/><rect x="581" y="396" width="60" height="28" rx="10"/></g>
 <text x="399" y="466" font-size="12">Example myelin segments · not every axon is myelinated</text>
 ${box('soma',35,510,260,['Neuron cell body','Nucleus and organelles'])}
 ${box('dendrite',320,510,260,['Dendrite','Receives many inputs'])}
 ${box('axon',605,510,260,['Axon','Signals toward terminals'])}
 <text x="35" y="650" font-size="14" letter-spacing="1.5">GLIA AND MYELIN · CNS CONTEXT</text>
 ${box('glia',35,680,260,['Glial cells','Several non-neuronal types'],'#d7cbb7')}
 ${box('oligodendrocyte',320,680,260,['Oligodendrocyte','Forms CNS myelin'],'#d7cbb7')}
 ${box('myelin',605,680,260,['Myelin sheath','Insulates axon segments'],'#d7cbb7')}
 <text x="35" y="817" font-size="14" letter-spacing="1.5">ELECTRICAL AND CHEMICAL SIGNALS · DISTINCT CONCEPTS</text>
 ${box('action-potential',35,850,260,['Axonal action potential','Propagating electrical change'])}
 ${box('synapse',320,850,260,['Chemical synapse','Transmitter → receptors'])}
 ${box('response',605,850,260,['Postsynaptic response','Firing likelihood can change'])}
 <text x="35" y="984" font-size="12">A chemical input need not produce a spike; responses depend on the synapse and cell.</text>
 ${box('circuit',35,1030,830,['Neural circuit concept','Convergence, divergence and interacting excitatory / inhibitory inputs'],'#bdcfca')}
 <g stroke="#8aa187" stroke-width="2" fill="none"><path d="M220 1176L330 1205L460 1176M330 1205L460 1240M220 1240L330 1205"/></g><g fill="#a7bda7"><circle cx="220" cy="1176" r="9"/><circle cx="220" cy="1240" r="9"/><circle cx="330" cy="1205" r="11"/><circle cx="460" cy="1176" r="9"/><circle cx="460" cy="1240" r="9"/></g>
 <text x="500" y="1200" font-size="12">Relationship symbols only</text><text x="500" y="1223" font-size="12">No complete circuit or function map</text>
 <text x="35" y="1290" font-size="12">No fixed cell proportions, calibrated voltages, conduction speeds, connectome or clinical localisation.</text></g></svg>`;
}
