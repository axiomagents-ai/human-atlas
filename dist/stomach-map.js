import {gastricParts} from './stomach-content.js';
export function gastricMap(){
 const p=(id,body)=>{const r=gastricParts.find(p=>p.id==='st-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${fill}" stroke="#aebbab"/>${lines.map((s,i)=>`<text x="${x+13}" y="${y+25+i*20}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 940" role="group" aria-labelledby="st-title st-desc"><title id="st-title">Gastric pits, glands and secretory roles</title><desc id="st-desc">Original fundic/body gland concept with separate cell examples and a separate pyloric/antral G-cell endocrine inset. Pits, glands, cells and products are distinct. Exocrine products reach the gastric lumen; gastrin enters blood. No measured tissue, universal gland layout or source registration.</desc><defs><marker id="st-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6e8e7d"/></marker></defs><rect width="900" height="940" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="32" font-size="14" letter-spacing="1.5">STOMACH · PITS, GLANDS AND SECRETORY ROLES</text><text x="35" y="55" font-size="11" fill="#72816e">Original concept · fundic/body example · no measured dimensions or organ registration</text>
 ${p('lumen',box(35,80,380,68,'#e9dfbf',['Gastric lumen','Contents and digestive secretions']))}
 ${p('mucus',box(460,80,400,68,'#cfdfd6',['Mucus–bicarbonate protection','Qualitative context · no pH or thickness']))}
 ${p('surface',box(35,185,245,75,'#d9c8b1',['Surface mucous cell','Lines surface and pits']))}
 ${p('pit',box(35,285,245,75,'#dfc6aa',['Gastric pit','Surface indentation']))}
 ${p('gland',box(35,385,245,75,'#dab39a',['Fundic/body gland','Tubular secretory unit']))}
 <path d="M305 203H333V301Q345 321 345 342V427Q345 463 386 463Q427 463 427 427V342Q427 321 439 301V203H467V223H458V302Q446 323 446 342V427Q446 482 386 482Q326 482 326 427V342Q326 323 314 302V223H305Z" fill="#d9b59d" stroke="#a4806e" stroke-width="3" pointer-events="none"/>
 <text x="351" y="247" font-size="13">Pit space</text><text x="349" y="385" font-size="12">Gland lumen</text><text x="312" y="507" font-size="11">Illustrative gland, not a fixed cell pattern</text>
 <path d="M280 322H322 M280 422H325" stroke="#98a88e" stroke-width="2" pointer-events="none"/>
 <text x="610" y="177" font-size="12">SEPARATE CELL EXAMPLES</text>
 ${p('neck',box(610,193,250,70,'#d6dcc7',['Mucous neck cell','Pit–gland junction context']))}
 ${p('parietal',box(610,283,250,85,'#dcb4a0',['Parietal cell','Hydrochloric acid','Intrinsic factor']))}
 ${p('chief',box(610,388,250,75,'#c9becf',['Chief cell','Pepsinogen precursor']))}
 <path d="M605 230H575 M605 325H575 M605 425H575V165H250V153" fill="none" stroke="#7c9f8f" stroke-width="3" marker-end="url(#st-arrow)" pointer-events="none"/>
 <text x="610" y="498" font-size="11">Exocrine products → pit → gastric lumen</text>
 ${p('lamina',box(35,510,245,75,'#d5dfc8',['Lamina propria','Supporting connective tissue']))}
 ${p('renewal',box(310,530,270,70,'#cbc9b6',['Epithelial renewal context','No fixed niche or turnover clock']))}
 ${p('pepsinogen',box(35,630,545,85,'#dfd5bf',['Pepsinogen → pepsin context','Precursor is distinct from active enzyme','Acidic gastric environment · no activation simulation']))}
 <line x1="35" x2="860" y1="744" y2="744" stroke="#c6cdb7"/><text x="35" y="775" font-size="14" letter-spacing="1.2">SEPARATE REGION · PYLORIC / ANTRAL ENDOCRINE CONTEXT</text>
 ${p('g-cell',`<rect class="focus" x="35" y="795" width="825" height="90" rx="10" fill="#cbded3" stroke="#aebbab"/><text x="50" y="824" font-size="14">G-cell example · gastrin</text><path d="M325 834H640" stroke="#6e8e7d" stroke-width="4" marker-end="url(#st-arrow)"/><text x="355" y="819" font-size="12">Endocrine release</text><text x="670" y="839" font-size="14">Toward blood</text><text x="50" y="865" font-size="11">Not inserted into the fundic/body gland above; not secretion into gastric lumen.</text>`)}
 <text x="35" y="916" font-size="11" fill="#72816e">No universal gland inventory, cell proportions, secretion rate, pH, digestion, emptying or motility model.</text></g></svg>`;
}
