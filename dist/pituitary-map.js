import {pituitaryParts} from './pituitary-content.js';
export function pituitaryMap(){
 const box=(id,x,y,w,lines,fill='#c6d2bd')=>{const r=pituitaryParts.find(p=>p.id==='pi-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="90" rx="12" fill="${fill}" stroke="#a7b7a0"/>${lines.map((s,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 const arrow=(x,y)=>`<path d="M${x} ${y}v19" fill="none" stroke="#708b77" stroke-width="3" marker-end="url(#pi-arrow)"/>`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1020" role="group" aria-labelledby="pi-title pi-desc"><title id="pi-title">Pituitary tissue identities and two hypothalamic routes</title><desc id="pi-desc">Original concept. Left: hypothalamic releasing and inhibiting signals reach anterior endocrine tissue through portal blood. Right: hypothalamic neurons synthesize oxytocin and vasopressin, transported in axons to posterior storage and release. Pituicytes are posterior glia. Five selected anterior cell and hormone examples are shown separately. Sizes, cell arrangement and hormone amounts are not measured.</desc><defs><marker id="pi-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#708b77"/></marker></defs><rect width="900" height="1020" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">PITUITARY · DISTINCT TISSUES AND CONNECTIONS</text><text x="35" y="61" font-size="12">Original concept · no source tissue registration, calibrated cells or measured hormone output</text>
 <text x="35" y="99" font-size="12">PORTAL BLOOD → ANTERIOR CELLS</text><text x="470" y="99" font-size="12">NEURAL ROUTE → POSTERIOR RELEASE</text>
 ${box('regulators',35,115,395,['Releasing and inhibiting signals','Hypothalamic control of anterior cells'])}
 ${box('hypothalamic-neuron',470,115,395,['Hypothalamic hormone synthesis','Neurons make oxytocin and vasopressin'],'#d7c3b0')}
 ${arrow(230,209)}${arrow(665,209)}
 ${box('portal',35,240,395,['Hypophyseal portal route','Blood connects two capillary beds'])}
 ${box('posterior',470,240,395,['Posterior neural tissue','Hypothalamic axons and terminals'],'#d7c3b0')}
 ${arrow(230,334)}${arrow(665,334)}
 ${box('anterior',35,365,395,['Anterior glandular tissue','Hormone-secreting epithelial cells'])}
 ${box('release',470,365,395,['Posterior storage and release','Oxytocin / vasopressin → blood'],'#d7c3b0')}
 ${box('pituicyte',35,495,830,['Pituicyte · specialised posterior glial cell','Different from the hypothalamic neurons and their axons'],'#d5cabb')}
 <text x="35" y="632" font-size="14" letter-spacing="1.5">SELECTED ANTERIOR CELL–OUTPUT PAIRINGS</text>
 ${box('somatotroph',35,660,260,['Somatotroph','Growth hormone (GH)'])}
 ${box('lactotroph',320,660,260,['Lactotroph / mammotroph','Prolactin'])}
 ${box('corticotroph',605,660,260,['Corticotroph','ACTH'])}
 ${box('thyrotroph',35,780,395,['Thyrotroph','Thyroid-stimulating hormone (TSH)'])}
 ${box('gonadotroph',470,780,395,['Gonadotroph','FSH and LH'])}
 <text x="35" y="914" font-size="12">These are selected pairings, without fixed cell proportions or a complete cell inventory.</text>
 <text x="35" y="945" font-size="12">Hypothalamic synthesis differs from posterior release. No universal activating signal or clinical assessment.</text>
 </g></svg>`;
}
