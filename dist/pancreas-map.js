import {pancreaticParts} from './pancreas-content.js';
// Original relationship cards and cell symbols, not a tissue section or source registration.
export function pancreaticMap(){
 const p=(id,body)=>{const r=pancreaticParts.find(p=>p.id==='pc-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill}" stroke="#b1b9a3"/>${lines.map((s,i)=>`<text x="${x+14}" y="${y+27+i*21}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 770" role="group" aria-labelledby="pc-title pc-desc"><title id="pc-title">Pancreatic exocrine and endocrine destinations</title><desc id="pc-desc">Original two-lane relationship map. Acinar enzymes and ductal bicarbonate enter digestive juice toward the duodenum. Islet beta and alpha cells release hormones toward capillary blood. Cards and cell examples are not measured tissue, fixed islet organization or source geometry.</desc><defs><marker id="pc-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b8a79"/></marker></defs><rect width="900" height="770" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="40" y="35" font-size="14" letter-spacing="2">PANCREAS · TWO SECRETORY DESTINATIONS</text><text x="40" y="60" font-size="11" fill="#72816e">Original relationship map · not a measured acinus, islet, duct tree or functional simulation</text>
 <text x="40" y="105" font-size="15" letter-spacing="1.5">01 EXOCRINE · DIGESTIVE JUICE TO THE INTESTINE</text>
 ${p('acinar',box(40,140,180,95,'#ddbb97',['Acinar cells','Digestive enzyme','proteins → lumen']))}
 ${p('centroacinar',box(245,140,140,95,'#d8dfc8',['Centroacinar','cells','Duct begins here']))}
 <path d="M130 235V252H400V215H409 M385 163H409 M650 216H686" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#pc-arrow)"/>
 ${p('duct-cell',box(415,130,235,45,'#a9c1b3',['Duct epithelial cells']))}
 ${p('duct-lumen',box(415,180,235,70,'#e5dfbb',['Duct lumen','Digestive secretion']))}
 ${p('bicarbonate',box(415,265,235,66,'#d5e3d5',['Bicarbonate-rich fluid','Ductal contribution']))}
 ${p('duodenum',box(695,175,165,90,'#dcc4b4',['Duodenum','Intestinal lumen']))}
 ${p('exocrine-route','<rect x="45" y="347" width="810" height="52" fill="transparent"/><path class="focus" d="M70 365H825" fill="none" stroke="#8f9c6b" stroke-width="4" marker-end="url(#pc-arrow)"/><text x="310" y="393" font-size="13">EXOCRINE ROUTE · via ducts to intestine</text>')}
 <text x="40" y="425" font-size="11" fill="#72816e">Cards distinguish cell roles, fluid spaces and destination. They do not draw a continuous source lumen.</text><line x1="40" x2="860" y1="446" y2="446" stroke="#cbd1bd"/>
 <text x="40" y="482" font-size="15" letter-spacing="1.5">02 ENDOCRINE · HORMONES TO CAPILLARY BLOOD</text>
 ${p('islet','<rect class="focus" x="40" y="500" width="360" height="46" rx="5" fill="#eeeddf" stroke="#c2c9b4"/><text x="55" y="529" font-size="14">Islet context · illustrative cell examples</text>')}
 ${p('beta',box(60,570,160,100,'#d6b1a1',['Beta cell','Insulin']))}
 ${p('alpha',box(245,570,160,100,'#ccbaca',['Alpha cell','Glucagon']))}
 <path d="M140 670V695H430V620 M405 620H430" fill="none" stroke="#96a68c" stroke-width="3"/>
 ${p('endocrine-route','<rect x="430" y="584" width="190" height="79" fill="transparent"/><path class="focus" d="M440 620H610" fill="none" stroke="#6d9990" stroke-width="4" marker-end="url(#pc-arrow)"/><text x="442" y="604" font-size="13">Hormone release</text><text x="450" y="652" font-size="12">ENDOCRINE ROUTE</text>')}
 ${p('capillary',box(650,560,205,120,'#e5c8bc',['Capillary blood','Hormone transport']))}
 <text x="40" y="721" font-size="11" fill="#72816e">No fixed alpha/beta pattern, cell proportion, anatomical islet capsule or organ registration.</text><text x="40" y="746" font-size="11" fill="#72816e">Hormones do not use the digestive duct route shown above. No glucose response or secretion rate is calculated.</text></g></svg>`;
}
