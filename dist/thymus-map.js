import {thymicParts} from './thymus-content.js';
// Original tissue/development relationships, not a calibrated section or mandatory cell itinerary.
export function thymicMap(){
 const p=(id,body)=>{const r=thymicParts.find(p=>p.id==='tm-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill}" stroke="#b1b9a3"/>${lines.map((s,i)=>`<text x="${x+14}" y="${y+27+i*22}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1040" role="group" aria-labelledby="tm-title tm-desc"><title id="tm-title">Thymus: tissue support and T-cell development</title><desc id="tm-desc">Original relationship diagram distinguishes cortex from medulla, thymocytes from epithelial stroma and positive from negative selection. Negative selection includes medulla and cortex-base context. Blood entry and exit are qualitative; no strict exclusive-location pipeline, measured cell counts or source age is inferred.</desc><defs><marker id="tm-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b8a79"/></marker></defs><rect width="900" height="1040" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif">
 <text x="35" y="34" font-size="14" letter-spacing="2">THYMUS · DEVELOPMENT, SELECTION AND TOLERANCE</text><text x="35" y="59" font-size="11" fill="#72816e">Original relationships · no measured section, source-age attribution or cell tracking</text>
 ${p('role',box(35,82,830,68,'#c5d3bb',['T-cell development','A primary lymphoid environment for maturation and self-tolerance']))}
 ${p('capsule',box(35,180,830,65,'#d5cab1',['Capsule and septa','Connective tissue support · incomplete separation of lobules']))}
 <text x="35" y="284" font-size="14" letter-spacing="1.5">01 TISSUE REGIONS</text><text x="475" y="284" font-size="14" letter-spacing="1.5">02 DIFFERENT CELL POPULATIONS</text>
 ${p('cortex',box(35,310,390,75,'#b4c0a1',['Cortex','Dense thymocyte context']))}
 ${p('medulla',box(35,415,390,75,'#d3d9bc',['Medulla','Less densely packed lymphocytes']))}
 ${p('thymocyte',`<rect class="focus" x="475" y="310" width="390" height="75" rx="12" fill="#c6d4c5" stroke="#b1b9a3"/><circle cx="512" cy="348" r="20" fill="#a1b5a1"/><circle cx="512" cy="348" r="14" fill="#6d8c78"/><text x="550" y="338" font-size="14">Thymocyte</text><text x="550" y="361" font-size="14">A developing T cell</text>`)}
 ${p('epithelium',box(475,415,390,75,'#d7c4ad',['Epithelial stroma','A distinct supporting cellular network']))}
 <text x="35" y="535" font-size="14" letter-spacing="1.5">03 RELATED SELECTION CONCEPTS · QUALITATIVE, WITHOUT EXCLUSIVE SITES</text>
 ${p('positive',box(35,565,390,95,'#c2d0ad',['Positive selection','Useful recognition of self-MHC','Cortical epithelial interactions are central']))}
 ${p('negative',box(475,565,390,95,'#d3bdab',['Negative selection','Limits strong self-reactivity','Mainly medulla and cortex-base context']))}
 ${p('hassall',box(35,690,390,85,'#dfcfb6',['Hassall corpuscles','Concentric epithelial arrangements','Medullary context · illustrative']))}
 ${p('involution',box(475,690,390,85,'#c9c5b2',['Age-related involution','General tissue change with age','No age assigned to the 3D source']))}
 <text x="35" y="818" font-size="14" letter-spacing="1.5">04 BLOOD-ASSOCIATED ENTRY AND EXIT · DESTINATION CONCEPTS</text>
 ${p('entry',box(35,840,390,85,'#b6ccbd',['Blood-borne progenitor entry','Precursors enter the thymic environment','No source vascular lumen reconstructed']))}
 ${p('exit',box(475,840,390,85,'#b6ccbd',['T-cell exit','Mature cells leave toward circulation','No output count or migration timing']))}
 <path d="M6 882H27" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#tm-arrow)"/><path d="M869 882H892" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#tm-arrow)"/>
 <text x="35" y="968" font-size="12">Card positions group relationships; they do not reconstruct a lobule or a mandatory developmental itinerary.</text>
 <text x="35" y="994" font-size="12">No fixed cell counts, receptor thresholds, measured output, immune simulation or tissue registration.</text>
 <text x="35" y="1020" font-size="12">Cortex, medulla, cells and involution are concepts, with no segmented counterparts in these lobe surfaces.</text>
 </g></svg>`;
}
