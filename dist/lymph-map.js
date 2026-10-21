import {lymphaticParts} from './lymph-content.js';
// Original relationship map: lymph spaces, tissue areas and blood-cell entry remain distinct.
export function lymphaticMap(){
 const p=(id,body)=>{const r=lymphaticParts.find(p=>p.id==='ln-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill}" stroke="#b1b9a3"/>${lines.map((s,i)=>`<text x="${x+14}" y="${y+27+i*22}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 880" role="group" aria-labelledby="ln-title ln-desc"><title id="ln-title">Lymph node: lymph routes and immune tissue</title><desc id="ln-desc">Original relationship diagram. Simplified lymph route enters by afferent vessels, traverses sinus spaces and exits by efferent vessels. Blood lymphocyte entry via high endothelial venules remains separate. Follicles, paracortex and medullary cords are tissue, not serial lymph conduits. No measured section, flow or source registration.</desc><defs><marker id="ln-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b8a79"/></marker></defs><rect width="900" height="880" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif">
 <text x="35" y="34" font-size="14" letter-spacing="2">LYMPH NODE · FLUID SPACES AND IMMUNE TISSUE</text><text x="35" y="59" font-size="11" fill="#72816e">Original relationships · no calibrated section, fixed cell layout or source tissue registration</text>
 ${p('lymph',box(35,82,830,68,'#c4d3bb',['Lymph surveillance','Lymph drains from tissues · different from the spleen’s blood-filtering role']))}
 <text x="35" y="188" font-size="14" letter-spacing="1.5">01 SIMPLIFIED LYMPH ROUTE · SINUS SPACES</text>
 ${p('afferent',box(35,210,240,80,'#b9d1c2',['Afferent lymphatic route','Lymph enters the node']))}
 ${p('subcapsular',box(335,210,240,80,'#d6dfbc',['Subcapsular sinus','Space beneath the capsule']))}
 ${p('sinuses',box(635,210,230,80,'#bdcfcb',['Medullary sinuses','Lymph-containing spaces']))}
 <path d="M280 250H326" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#ln-arrow)"/><path d="M580 250H626" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#ln-arrow)"/><path d="M750 297V324" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#ln-arrow)"/>
 <text x="35" y="322" font-size="12">Additional sinus routes are simplified; tissue areas below are not a serial lymph pipe.</text>
 ${p('efferent',box(635,335,230,80,'#b9d1c2',['Efferent lymphatic route','Lymph leaves the node']))}
 ${p('capsule',box(35,350,540,65,'#d7cbb3',['Capsule · connective-tissue support','Trabeculae extend inward · no calibrated thickness']))}
 <text x="35" y="465" font-size="14" letter-spacing="1.5">02 SELECTED TISSUE AREAS · SEPARATE BLOOD-CELL ENTRY</text>
 ${p('follicle',box(35,490,250,90,'#d0d9b9',['B-cell follicle','Outer cortical tissue','Not a fluid chamber']))}
 ${p('paracortex',box(335,490,260,90,'#c4d4c5',['Paracortex','T-cell-rich tissue','Separate from lymph sinuses']))}
 ${p('hev',box(635,490,230,90,'#d3b9ab',['High endothelial venule','Blood-vessel context','Lymphocyte entry to tissue']))}
 <path d="M630 535H604" fill="none" stroke="#a78a7b" stroke-width="3" marker-end="url(#ln-arrow)"/>
 <text x="635" y="610" font-size="12">Blood entry differs from lymph entry.</text>
 ${p('germinal',box(35,635,250,95,'#d9c6ab',['Germinal centre','Activated follicle context','Proliferating B cells']))}
 ${p('cords',box(335,635,260,95,'#d7c3a7',['Medullary cords','Cell-containing tissue','Distinct from sinus spaces']))}
 ${p('macrophage',box(635,635,230,95,'#c7c6a6',['Macrophage context','Capture and removal','Illustrative immune-cell role']))}
 <text x="35" y="774" font-size="12">The diagram groups relationships; card position is not a fixed anatomical cell arrangement.</text>
 <text x="35" y="801" font-size="12">No cell tracking, measured filtration, immune-response simulation or connected source lumen is reconstructed.</text>
 <text x="35" y="828" font-size="12">Ce3D source provenance and unresolved vascular identity are qualified separately in the anatomy view.</text>
 </g></svg>`;
}
