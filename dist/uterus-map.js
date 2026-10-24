import {uterusParts} from './uterus-content.js';
export function uterusMap(){
 const box=(id,x,y,w,lines,fill='#ddc9bf')=>{const r=uterusParts.find(p=>p.id==='ut-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="84" rx="12" fill="${fill}" stroke="#b9aa9b"/>${lines.map((s,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1420" role="group" aria-labelledby="ut-title ut-desc"><title id="ut-title">Uterine wall and separate cervical and tube-lining concepts</title><desc id="ut-desc">Original unscaled tissue concepts, separate from gross source surfaces. A uterine-wall patch distinguishes surface epithelium, glands, stroma, functional and basal regions, and deeper smooth muscle. The basal and functional distinction is qualitative without a universally sharp boundary. A separate cervical mucus example and folded uterine-tube lining distinguish ciliated cells, secretory cells and tube smooth muscle. No connected patent organ lumen, cycle calendar, embryo transport, pregnancy or clinical model is supplied.</desc><defs><linearGradient id="ut-lining" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ecd8cc"/><stop offset="1" stop-color="#d5b7ad"/></linearGradient></defs><rect width="900" height="1420" fill="#f6f5eb"/><g fill="#4f5141" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">UTERUS & TUBES · TISSUES AND CELLS</text><text x="35" y="61" font-size="12">Original concepts · not registered to source surfaces · no calibrated proportions</text>
 <text x="35" y="112" font-size="14" letter-spacing="1.5">ILLUSTRATIVE UTERINE-WALL PATCH</text><text x="75" y="156" font-size="12">Cavity side · surface epithelium faces this space</text>
 <rect x="65" y="185" width="770" height="225" rx="5" fill="url(#ut-lining)"/>
 <path d="M65 185H150V300Q150 337 170 337Q190 337 190 300V185H305V334Q305 376 328 376Q351 376 351 334V185H480V306Q480 345 502 345Q524 345 524 306V185H835" fill="none" stroke="#a87d74" stroke-width="15"/>
 <path d="M65 185H150V300Q150 337 170 337Q190 337 190 300V185H305V334Q305 376 328 376Q351 376 351 334V185H480V306Q480 345 502 345Q524 345 524 306V185H835" fill="none" stroke="#f6f5eb" stroke-width="6"/>
 <g fill="#b89083" opacity=".7"><ellipse cx="115" cy="270" rx="5" ry="3"/><ellipse cx="240" cy="228" rx="5" ry="3"/><ellipse cx="260" cy="327" rx="5" ry="3"/><ellipse cx="418" cy="276" rx="5" ry="3"/><ellipse cx="415" cy="361" rx="5" ry="3"/><ellipse cx="580" cy="330" rx="5" ry="3"/><ellipse cx="108" cy="372" rx="5" ry="3"/></g>
 <text x="615" y="252" font-size="13">Functional region</text><text x="615" y="365" font-size="13">Basal region</text><path d="M792 220V285M792 335V390" stroke="#a9897e" stroke-width="2" stroke-dasharray="5 5"/>
 <path d="M65 410H835V454H65Z" fill="#b6c7b1"/><g stroke="#7e9a7e" stroke-width="4" opacity=".7"><path d="M85 426Q155 414 225 426T365 426T505 426T645 426T805 426" fill="none"/><path d="M90 443Q160 430 230 443T370 443T510 443T650 443T810 443" fill="none"/></g>
 <text x="35" y="485" font-size="12">Gland profiles sit within stroma; smooth muscle lies deeper. No universal sharp basal/functional boundary.</text>
 ${box('endometrium',35,515,260,['Endometrium','The uterine lining'])}
 ${box('surface',320,515,260,['Surface epithelium','Faces the cavity side'])}
 ${box('gland',605,515,260,['Endometrial gland','Epithelial gland in stroma'])}
 ${box('stroma',35,620,260,['Endometrial stroma','Support around glands'])}
 ${box('functionalis',320,620,260,['Functional region','Cyclically changing tissue'])}
 ${box('basalis',605,620,260,['Basal region','Supports lining renewal'])}
 ${box('myometrium',35,725,395,['Myometrium','Uterine smooth muscle'],'#c6d2bd')}
 ${box('cervical-mucus',470,725,395,['Separate cervical example','Mucus-secreting epithelium'],'#d8cfb9')}
 <text x="35" y="854" font-size="12">Wall and cervical concepts are separate; no complete surface coat, cycle calendar or hormone simulation.</text>
 <text x="35" y="904" font-size="14" letter-spacing="1.5">UTERINE-TUBE LINING · A SEPARATE FOLDED PROFILE</text>
 <text x="65" y="944" font-size="12">Luminal side · folds increase lining surface</text>
 <path d="M65 1055Q100 1055 127 1016Q157 938 187 994Q205 1045 245 1034Q277 1025 291 984Q314 941 339 1007Q360 1045 397 1041Q429 1039 454 986Q478 953 502 1012Q524 1055 563 1046H835V1080H65Z" fill="#e2c6b7" stroke="#ad8b7e" stroke-width="3"/>
 <g stroke="#7e9c9b" stroke-width="2"><path d="M135 987L128 976M143 976L136 965M152 968L149 954M162 965L164 951M172 968L179 956"/></g>
 <g fill="#c3d5d3" stroke="#8ba8a4"><rect x="631" y="976" width="35" height="63" rx="5"/><rect x="679" y="976" width="35" height="63" rx="5" fill="#d6b5a6"/></g><g stroke="#7e9c9b" stroke-width="2"><path d="M636 977V963M644 977V961M652 977V962M660 977V964"/></g><circle cx="648" cy="1020" r="5" fill="#8ba8a4"/><circle cx="696" cy="1020" r="5" fill="#ab8678"/><g fill="#c8957d"><circle cx="690" cy="986" r="3"/><circle cx="699" cy="989" r="3"/></g><text x="615" y="1066" font-size="11">Cell symbols · no fixed proportions</text>
 ${box('tubal-folds',35,1110,395,['Tubal mucosal folds','Folded lining, not a gland'],'#ddc9bf')}
 ${box('ciliated',470,1110,395,['Tubal ciliated cell','Apical cilia at the lining'],'#c5d7d3')}
 ${box('secretory',35,1215,395,['Tubal secretory cell','Contributes to tubal fluid'],'#ddc9bf')}
 ${box('tubal-muscle',470,1215,395,['Tubal smooth muscle','Wall muscle, separate tissue'],'#c6d2bd')}
 <text x="35" y="1340" font-size="12">No connected patent organ lumens, measured transport, pregnancy model or microscopic source registration.</text><text x="35" y="1370" font-size="12">Folds and cells vary by region and state. Colours and profiles are illustrative.</text></g></svg>`;
}
