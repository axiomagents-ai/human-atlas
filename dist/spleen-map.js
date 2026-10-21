import {splenicParts} from './spleen-content.js';
// Original relationship diagram: panels group concepts, not calibrated tissue or a vascular circuit.
export function splenicMap(){
 const p=(id,body)=>{const r=splenicParts.find(p=>p.id==='sp-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill}" stroke="#b1b9a3"/>${lines.map((s,i)=>`<text x="${x+14}" y="${y+27+i*22}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1000" role="group" aria-labelledby="sp-title sp-desc"><title id="sp-title">Spleen: blood surveillance and tissue relationships</title><desc id="sp-desc">Original concept groups supporting tissue, red-pulp cords and sinuses, and white-pulp immune areas. It is not a measured tissue section, universal cell layout or complete microvascular route. The spleen surveys blood rather than filtering afferent lymph.</desc><defs><marker id="sp-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b8a79"/></marker></defs><rect width="900" height="1000" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif">
 <text x="35" y="34" font-size="14" letter-spacing="2">SPLEEN · BLOOD, SUPPORT AND PULP</text><text x="35" y="59" font-size="11" fill="#72816e">Original relationship map · compartments and symbols are illustrative, not a measured section</text>
 ${p('blood',box(35,82,830,70,'#dbc0ad',['Blood surveillance','Blood-cell filtering and blood-borne immune recognition · not a lymph-filtering node']))}
 <text x="35" y="190" font-size="14" letter-spacing="1.5">01 SUPPORTING TISSUE</text>
 ${p('capsule',box(35,210,390,75,'#d6cfb4',['Capsule','Connective tissue around the organ']))}
 ${p('trabeculae',box(475,210,390,75,'#d6cfb4',['Trabeculae','Connective tissue extends inward']))}
 <path d="M430 247H466" stroke="#91a58b" stroke-width="3" marker-end="url(#sp-arrow)"/>
 <text x="35" y="325" font-size="14" letter-spacing="1.5">02 PULP CONTEXTS · DISTINCT TISSUE RELATIONSHIPS</text>
 <rect x="25" y="345" width="410" height="540" rx="20" fill="#efe0d5" stroke="#d6c4b4"/>
 <rect x="465" y="345" width="410" height="540" rx="20" fill="#e6e9d9" stroke="#c7cfb6"/>
 ${p('red-pulp',box(45,365,370,70,'#cfad98',['Red pulp','Blood-cell filtering context']))}
 ${p('cords',box(45,465,170,100,'#ddbb97',['Splenic cords','Cell-containing','tissue']))}
 ${p('sinuses',box(245,465,170,100,'#b5ccc6',['Splenic sinuses','Endothelial-lined','blood spaces']))}
 <text x="70" y="593" font-size="12">Tissue and blood space are different concepts.</text>
 ${p('macrophage',`<rect class="focus" x="45" y="620" width="370" height="100" rx="12" fill="#e5d1b7" stroke="#b1b9a3"/><circle cx="85" cy="666" r="22" fill="#b4b98e"/><circle cx="88" cy="663" r="9" fill="#7f8b68"/><text x="125" y="655" font-size="14">Red-pulp macrophage</text><text x="125" y="679" font-size="13">Helps remove damaged</text><text x="125" y="700" font-size="13">blood cells · illustrative symbol</text>`)}
 <path d="M330 570V605H427V770H403" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#sp-arrow)"/>
 ${p('outflow',box(45,750,355,85,'#b8c9c5',['Venous outflow','Sinuses drain toward the splenic vein','Destination only · no measured flow']))}
 ${p('white-pulp',box(485,365,370,70,'#bdcbaa',['White pulp','Blood-associated lymphoid tissue']))}
 ${p('pals',box(485,465,370,90,'#d0d8bd',['Periarteriolar lymphoid sheath · PALS','T-cell-rich area around a blood arteriole','Lymphoid tissue, not a lymph vessel']))}
 ${p('follicle',box(485,590,370,90,'#c8d7c8',['B-cell follicle','Associated with white pulp','Germinal centre may be present']))}
 ${p('arteriole',box(485,735,370,100,'#d4b69b',['Central arteriole','Blood-vessel concept','Central does not mean centred in a follicle']))}
 <text x="495" y="710" font-size="12">Relationships, without a fixed circular arrangement.</text>
 <text x="45" y="915" font-size="12">No mandatory open/closed microcirculation route, marginal-zone ring or fixed cell count is drawn.</text>
 <text x="45" y="942" font-size="12">Capsule, pulp, vascular spaces and cells have no segmented counterparts in these source surfaces.</text>
 <text x="45" y="969" font-size="12">No immune simulation, calibrated thickness, filtration rate or source tissue registration.</text>
 </g></svg>`;
}
