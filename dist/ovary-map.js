import {ovaryParts} from './ovary-content.js';
export function ovaryMap(){
 const box=(id,x,y,w,lines,fill='#d9c4b7')=>{const r=ovaryParts.find(p=>p.id==='ov-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="84" rx="12" fill="${fill}" stroke="#b8ad9a"/>${lines.map((s,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 const mural=Array.from({length:14},(_,i)=>{const a=i*Math.PI*2/14;return `<circle cx="${450+164*Math.cos(a)}" cy="${930+164*Math.sin(a)}" r="6" fill="#b08e83"/>`;}).join('');
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1630" role="group" aria-labelledby="ov-title ov-desc"><title id="ov-title">Ovarian tissue and one generic antral follicle relationship example</title><desc id="ov-desc">Original unscaled concepts, separate from gross source ovaries. Cortex and a vascular medullary region blend without a sharp boundary; supporting stroma occurs in both. In a separate antral follicle example, the oocyte has a zona pellucida and is supported by a cumulus cluster connected to the granulosa wall. The basal boundary separates granulosa from surrounding theca interna and more fibrous outer theca. Vascular symbols stay outside the basal boundary. The antrum is fluid space. No source follicle count, fixed cell ratios, stage series, cycle timing, ovarian reserve or pregnancy assessment.</desc><defs><radialGradient id="ov-region"><stop stop-color="#e3dcc7"/><stop offset=".52" stop-color="#e3dcc7"/><stop offset="1" stop-color="#d9bbb0"/></radialGradient><radialGradient id="ov-outer"><stop offset=".78" stop-color="#c9b69b"/><stop offset="1" stop-color="#f6f5eb"/></radialGradient></defs><rect width="900" height="1630" fill="#f6f5eb"/><g fill="#4b5344" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">OVARIES · TISSUE AND FOLLICULAR RELATIONSHIPS</text><text x="35" y="61" font-size="12">Original concepts · no source registration, measured dimensions or source follicle counts</text>
 <text x="35" y="110" font-size="14" letter-spacing="1.5">GENERIC TISSUE MAP · INDISTINCT REGIONAL TRANSITION</text>
 <ellipse cx="450" cy="245" rx="265" ry="102" fill="url(#ov-region)" stroke="#c1aa9b" stroke-width="2"/>
 <g stroke="#ad9188" stroke-width="3" fill="none"><path d="M645 245Q540 255 440 241Q400 221 370 176M475 244Q465 276 410 310M526 251Q545 221 579 191"/><path d="M640 257Q555 271 483 258" stroke="#98a9ac"/></g>
 <g stroke="#b8a194" stroke-width="2"><path d="M258 223l12 -3M310 280l11 5M566 295l13 -3M345 215l9 4M482 184l13 2M382 264l11 4"/></g>
 <text x="244" y="199" font-size="12">Cortical region</text><text x="465" y="226" font-size="12">Medullary area</text><text x="35" y="365" font-size="12">Stroma and a blood supply occur in both regions. Vessels are symbols, not a traced source tree.</text>
 ${box('cortex',35,395,395,['Ovarian cortex','Outer region containing follicles'])}
 ${box('medulla',470,395,395,['Medullary region','Prominent vessels and support'],'#d5d2b9')}
 ${box('stroma',35,500,395,['Ovarian stroma','Support around follicles'],'#d5d2b9')}
 ${box('follicle',470,500,395,['Follicle concept','Oocyte and supporting cells'])}
 <text x="35" y="633" font-size="14" letter-spacing="1.5">ONE GENERIC ANTRAL EXAMPLE · RELATIONSHIPS, NOT A TIMELINE</text>
 <text x="35" y="666" font-size="12">Illustrative cells and layer widths · no fixed ratios, reserve, meiotic phase or cycle day</text>
 <circle cx="450" cy="930" r="245" fill="url(#ov-outer)"/>
 <circle cx="450" cy="930" r="212" fill="#becdb1"/>
 <circle cx="450" cy="930" r="180" fill="#d7b7ab" stroke="#938273" stroke-width="3"/>
 <circle cx="450" cy="930" r="150" fill="#faf8ee"/>
 ${mural}
 <path d="M285 915Q317 904 337 923Q420 913 438 963Q450 1020 397 1042Q350 1055 310 1020Q298 985 279 976Z" fill="#d7b7ab" stroke="#b89a8e" stroke-width="1.5"/>
 <g fill="#ae8f85"><circle cx="312" cy="949" r="5"/><circle cx="322" cy="1010" r="5"/><circle cx="343" cy="1029" r="5"/><circle cx="404" cy="1015" r="5"/><circle cx="423" cy="974" r="5"/><circle cx="394" cy="936" r="5"/></g>
 <circle cx="365" cy="975" r="43" fill="#e4cd9e"/><circle cx="365" cy="975" r="33" fill="#eacbc0" stroke="#af8c7e" stroke-width="1.5"/><circle cx="365" cy="975" r="10" fill="#af9a87"/>
 <g stroke="#ac897f" stroke-width="3" fill="none"><path d="M335 774q-13 12 -12 25M583 775q12 14 11 25M611 1026q-12 15 -13 26M321 1082q14 10 24 8"/></g>
 <text x="456" y="895" font-size="14">Antral fluid space</text><path d="M401 988L488 1041" stroke="#a79685" stroke-width="1.5"/><text x="497" y="1045" font-size="12">Oocyte coat</text>
 <text x="35" y="747" font-size="12">Outer theca blends</text><text x="35" y="767" font-size="12">with surrounding stroma</text><path d="M180 765L250 813" stroke="#b7a894" stroke-width="1.5"/>
 <text x="665" y="755" font-size="12">Vascular symbols</text><text x="665" y="775" font-size="12">outside basal boundary</text><path d="M659 781L602 812" stroke="#b7a894" stroke-width="1.5"/>
 <text x="35" y="1175" font-size="12">The cumulus cluster connects the oocyte region to the wall; the oocyte is not freely floating.</text>
 ${box('oocyte',35,1210,260,['Oocyte','Germ-cell component'])}
 ${box('granulosa',320,1210,260,['Granulosa cells','Inner cellular compartment'])}
 ${box('zona',605,1210,260,['Zona pellucida','Coat around the oocyte'],'#dfd1ad')}
 ${box('basal-lamina',35,1315,260,['Follicular basal boundary','Between granulosa and theca'],'#d5d2b9')}
 ${box('theca-interna',320,1315,260,['Theca interna','Outer to basal boundary'],'#c6d2bd')}
 ${box('theca-externa',605,1315,260,['Theca externa','More fibrous outer support'],'#d5c6aa')}
 ${box('antrum',35,1420,395,['Follicular antrum','Fluid-filled space'],'#e3ddc9')}
 ${box('cumulus',470,1420,395,['Cumulus cluster','Granulosa support joined to wall'])}
 <text x="35" y="1545" font-size="12">A histological section need not include the oocyte and cumulus. This is a selected conceptual plane.</text><text x="35" y="1575" font-size="12">No source-registered cells, complete developmental series, ovarian-reserve or pregnancy model.</text></g></svg>`;
}
