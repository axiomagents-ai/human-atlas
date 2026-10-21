import {colonicParts} from './colon-content.js';
// Original colon concepts; illustrative tissue and cell insets, no measured registration.
export function colonicMap(){
 const p=(id,body)=>{const r=colonicParts.find(p=>p.id==='co-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${fill}" stroke="#aebbab"/>${lines.map((s,i)=>`<text x="${x+13}" y="${y+25+i*20}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900" role="group" aria-labelledby="co-title co-desc"><title id="co-title">Colon crypts, cells and qualitative water handling</title><desc id="co-desc">Original concept with a flat surface and downward crypt, no villi. Crypt epithelium and its lumen are distinct. Separate cell examples identify absorptive and mucus-producing cells. Water absorption crosses a lining toward tissue and blood; mucus secretion points toward the gut lumen. No measured tissue or complete transport model.</desc><defs><marker id="co-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6e8e7d"/></marker></defs><rect width="900" height="900" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="32" font-size="14" letter-spacing="1.6">COLON · CRYPTS, CELLS AND SPACES</text><text x="35" y="55" font-size="11" fill="#72816e">Original concept · illustrative insets, not measured tissue, regional histology or organ registration</text>
 ${p('lumen',box(35,80,380,68,'#e9dfbf',['Colonic lumen','Contents occupy a space, not tissue']))}
 ${p('bacteria',box(460,80,400,68,'#d5d7bc',['Bacterial context','No species or microbiome composition']))}
 ${p('surface',box(35,170,260,70,'#dab39a',['Surface epithelium','Colon concept · no villi']))}
 ${p('mucus',box(560,170,300,70,'#cfdfd6',['Mucus · secretion','Distinct from the producing cell']))}
 <path d="M55 280H330V409Q330 481 385 481Q440 481 440 409V280H850V300H460V409Q460 501 385 501Q310 501 310 409V300H55Z" fill="#dab39a" stroke="#a4806e" stroke-width="3" pointer-events="none"/>
 <text x="320" y="260" font-size="12">CRYPT OPENING</text><text x="65" y="269" font-size="11">Surface faces gut lumen ↑</text>
 ${p('crypt',box(35,336,245,77,'#dcc0a9',['Colonic crypt','Tubular epithelial gland']))}
 <path d="M280 374H308" stroke="#9da98e" stroke-width="2" pointer-events="none"/>
 ${p('crypt-lumen',`<rect class="focus" x="345" y="313" width="80" height="128" rx="20" fill="#ece4c6" stroke="#bdb59c"/><text x="354" y="356" font-size="13">Crypt</text><text x="354" y="378" font-size="13">lumen</text><text x="354" y="404" font-size="10">Space</text>`)}
 ${p('lamina',box(35,439,245,77,'#d5dfc8',['Lamina propria','Underlying connective tissue']))}
 ${p('stem',box(305,524,285,68,'#cbc9b6',['Crypt renewal context','No fixed niche or turnover clock']))}
 <text x="585" y="327" font-size="12">SEPARATE EPITHELIAL CELL EXAMPLES</text>
 ${p('colonocyte',box(610,347,250,70,'#d7bca4',['Absorptive cell · colonocyte','Microvilli are cell projections']))}
 ${p('goblet',box(610,438,250,70,'#c6d8cf',['Goblet cell','Mucus secretion → gut lumen']))}
 <path d="M600 473H570V252H710V245" fill="none" stroke="#7c9f8f" stroke-width="3" marker-end="url(#co-arrow)" pointer-events="none"/>
 <text x="610" y="548" font-size="11">Cell symbols and crypt dimensions are illustrative.</text>
 <line x1="35" x2="860" y1="620" y2="620" stroke="#c6cdb7"/><text x="35" y="651" font-size="14" letter-spacing="1.3">WATER HANDLING · QUALITATIVE DIRECTIONS</text>
 ${p('sodium',box(35,676,350,80,'#d8dbbe',['Sodium absorption context','Linked with osmotic water movement']))}
 ${p('water',`<rect class="focus" x="420" y="676" width="440" height="140" rx="10" fill="#d4e1d8" stroke="#aebbab"/><text x="435" y="701" font-size="14">Water absorption · across the lining</text><text x="435" y="727" font-size="12">Gut lumen</text><rect x="552" y="742" width="275" height="18" fill="#d8b299"/><text x="435" y="755" font-size="11">Epithelium</text><path d="M690 721V786" stroke="#6e8e7d" stroke-width="4" marker-end="url(#co-arrow)"/><text x="435" y="800" font-size="12">Underlying tissue → bloodstream</text>`)}
 <text x="35" y="840" font-size="11" fill="#72816e">Absorption and mucus secretion have different directions. No open lumen-to-vessel pipe, transport rate or motility.</text><text x="35" y="866" font-size="11" fill="#72816e">Not measured appendix, rectal or anal-canal histology; no universal cell inventory, Paneth absence or microbial claim.</text></g></svg>`;
}
