import {testisParts} from './testis-content.js';
export function testisMap(){
 const card=(id,x,y,w,lines,fill='#d9c4b7')=>{const p=testisParts.find(p=>p.id==='te-s-'+id);return `<g data-part="${p.id}" role="button" tabindex="0" aria-label="${p.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="84" rx="12" fill="${fill}" stroke="#b8ad9a"/>${lines.map((t,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${t}</text>`).join('')}</g>`;};
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1780" role="group" aria-labelledby="te-title te-desc"><title id="te-title">Testicular tissue and a separate seminiferous epithelial relationship example</title><desc id="te-desc">Original unscaled concepts separate from gross source surfaces. A capsule surrounds a selected tissue context, with a coiled seminiferous tubule, interstitium, Leydig cells and vascular symbols. The separate enlarged epithelial strip shows two adjacent Sertoli cells continuous from basal lamina toward the lumen. Germ-cell symbols are separate cells supported at their interface. Spermatogonia are beside the basal lamina. Short paired junction marks between Sertoli cells lie above, distinct from the basal lamina; these illustrate the blood-testis barrier. Selected primary spermatocyte and spermatid examples are shown nearer the lumen without a complete stage sequence, fixed count or radial conveyor. Myoid cells and interstitial vessels stay outside the basal lamina. No source cell registration, sperm count, puberty state, hormone measurement or fertility assessment.</desc><rect width="900" height="1780" fill="#f6f5eb"/><g fill="#4b5344" font-family="Arial,sans-serif">
 <text x="35" y="35" font-size="14" letter-spacing="2">TESTES · TISSUE AND CELL RELATIONSHIPS</text><text x="35" y="61" font-size="12">Original concepts · no source registration, measured dimensions or cell counts</text>
 <text x="35" y="110" font-size="14" letter-spacing="1.5">SELECTED TISSUE CONTEXT · UNCALIBRATED</text>
 <ellipse cx="450" cy="255" rx="270" ry="115" fill="#e4ddc7" stroke="#bca68d" stroke-width="13"/>
 <path d="M260 252Q260 170 320 187Q370 207 317 258Q267 307 330 319Q395 332 383 265Q372 197 430 187Q486 180 472 245Q455 312 515 320Q579 324 565 258Q550 202 613 204Q660 211 635 285" fill="none" stroke="#bb9e92" stroke-width="20" stroke-linecap="round"/>
 <path d="M260 252Q260 170 320 187Q370 207 317 258Q267 307 330 319Q395 332 383 265Q372 197 430 187Q486 180 472 245Q455 312 515 320Q579 324 565 258Q550 202 613 204Q660 211 635 285" fill="none" stroke="#f5eee2" stroke-width="8" stroke-linecap="round"/>
 <g fill="#bcad86" stroke="#a59776"><circle cx="397" cy="235" r="9"/><circle cx="521" cy="275" r="9"/><circle cx="599" cy="277" r="9"/></g>
 <path d="M405 283q30-30 37-57M512 216q15 25 30 35" stroke="#ad8f85" stroke-width="4" fill="none"/>
 <text x="35" y="397" font-size="12">Tubule, cells and vessels are selected symbols; their number and proportions are not measured.</text>
 ${card('capsule',35,430,395,['Fibrous capsule','Outer supporting coat'],'#d5c6aa')}
 ${card('tubule',470,430,395,['Seminiferous tubule','Coiled epithelial tube'])}
 ${card('interstitium',35,535,395,['Interstitial tissue','Outside the tubules'],'#dfd7b9')}
 ${card('leydig',470,535,395,['Leydig cells','Interstitial endocrine cells'],'#d3c4a0')}
 <text x="35" y="672" font-size="14" letter-spacing="1.2">ENLARGED EPITHELIAL STRIP · RELATIONSHIPS, NOT A TIMELINE</text>
 <text x="35" y="705" font-size="12">Separate germ cells at a Sertoli-cell interface · illustrative positions and widths</text>
 <rect x="220" y="760" width="460" height="430" fill="#f0e9df"/>
 <rect x="220" y="760" width="460" height="80" fill="#faf8ee"/>
 <text x="370" y="800" font-size="14">Luminal space</text>
 <path d="M220 1190L220 850Q280 824 333 845Q400 867 450 842L448 900Q435 948 452 980L460 1035Q446 1070 450 1110L449 1190Z" fill="#c7d1bd" stroke="#96a18b" stroke-width="2"/>
 <path d="M449 1190L450 1110Q446 1070 460 1035L452 980Q435 948 448 900L450 842Q500 867 560 845Q622 825 680 850L680 1190Z" fill="#dbe0ca" stroke="#a7af97" stroke-width="2"/>
 <ellipse cx="318" cy="1140" rx="25" ry="19" fill="#aab79a" stroke="#879575"/><ellipse cx="575" cy="1140" rx="25" ry="19" fill="#bdc6a8" stroke="#95a17f"/>
 <g stroke="#f0e9df" stroke-width="9"><circle cx="449" cy="1169" r="20" fill="#cbb0a3"/><circle cx="453" cy="1005" r="32" fill="#dbc5b6"/><circle cx="448" cy="891" r="16" fill="#b59e8b"/></g>
 <circle cx="449" cy="1169" r="9" fill="#9f8275"/><circle cx="453" cy="1005" r="15" fill="#b09a88"/><circle cx="448" cy="891" r="8" fill="#8f7d6d"/>
 <g stroke="#986e58" stroke-width="5"><path d="M442 1101L442 1120M457 1101L457 1120"/><path d="M443 1105L456 1105M443 1115L456 1115" stroke-width="2"/></g>
 <path d="M218 1196H682" stroke="#8f7f69" stroke-width="6"/>
 <g fill="#c7b79e" stroke="#ad9d82"><ellipse cx="275" cy="1230" rx="39" ry="9"/><ellipse cx="385" cy="1230" rx="39" ry="9"/><ellipse cx="500" cy="1230" rx="39" ry="9"/><ellipse cx="615" cy="1230" rx="39" ry="9"/></g>
 <g stroke="#b2a38d" stroke-width="1.5" fill="none"><path d="M450 1109L730 1090M448 1169L730 1157M220 1196L150 1245M318 1140L148 1075M453 1005L730 979M448 891L730 869"/></g>
 <text x="730" y="1084" font-size="12">Sertoli junction</text><text x="730" y="1104" font-size="12">above basal lamina</text>
 <text x="730" y="1153" font-size="12">Basal germ cell</text><text x="35" y="1262" font-size="12">Basal lamina</text><text x="35" y="1069" font-size="12">Sertoli nucleus</text><text x="730" y="973" font-size="12">Primary spermatocyte</text><text x="730" y="863" font-size="12">Spermatid example</text>
 <text x="35" y="1307" font-size="12">The blood-testis barrier is formed by Sertoli-cell junctions, distinct from the basal lamina.</text>
 ${card('basal-lamina',35,1340,260,['Basal lamina','Extracellular basal support'],'#d7c8b0')}
 ${card('myoid',320,1340,260,['Peritubular myoid cells','Outside the basal lamina'],'#d1c3a8')}
 ${card('sertoli',605,1340,260,['Sertoli cells','Basal-to-luminal support'],'#c7d1bd')}
 ${card('junction',35,1445,260,['Sertoli-cell junction','Blood-testis barrier'],'#ddc6b6')}
 ${card('spermatogonium',320,1445,260,['Spermatogonium','Basal germ-cell example'])}
 ${card('spermatocyte',605,1445,260,['Primary spermatocyte','Selected meiotic-cell example'])}
 ${card('spermatid',35,1550,395,['Spermatid','Later germ-cell example'])}
 ${card('lumen',470,1550,395,['Tubular lumen','Space, distinct from epithelium'],'#e5dfcb')}
 <text x="35" y="1680" font-size="12">Selected cell examples only. Germ-cell stage and position vary; no uniform radial conveyor is implied.</text><text x="35" y="1710" font-size="12">No source-registered histology, fixed cell ratios, sperm counts, measured hormones or fertility model.</text></g></svg>`;
}
