import {epididymisParts} from './epididymis-content.js';
export function epididymisMap(){
 const card=(id,x,y,w,lines,fill='#d9c4b7')=>{const p=epididymisParts.find(p=>p.id==='ep-s-'+id);return `<g data-part="${p.id}" role="button" tabindex="0" aria-label="${p.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="84" rx="12" fill="${fill}" stroke="#b8ad9a"/>${lines.map((t,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${t}</text>`).join('')}</g>`;};
 const microvilli=[245,263,281,310,333,355,395,420,442,465,492,512,551,574,596,620,644,665].map((x,i)=>`<path d="M${x} 888Q${x-6} ${855-i%3*4} ${x+3} ${821+i%4*6}"/>`).join('');
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1790" role="group" aria-labelledby="ep-title ep-desc"><title id="ep-title">Epididymal duct, a section-plane concept and separate epithelial relationships</title><desc id="ep-desc">Original unscaled concepts separate from source anatomy. One coiled epididymal duct and a selected section plane are shown with a separate circular profile; these are not multiple independent ducts or verified source connections. Luminal sperm symbols are illustrative, without a measured count or motility. An enlarged epithelial strip has tall principal cells reaching basal lamina and lumen, short basal cells ending below the lumen, and nuclei at different heights. Long nonmotile actin microvilli, called stereocilia, extend only from principal apical surfaces. Basal lamina is outside epithelial cells; muscle, supporting stroma and vascular symbols are farther outside. No transport or beating arrows, regional uniformity, measured maturation, cell proportions, connected source lumen or fertility assessment.</desc><rect width="900" height="1790" fill="#f6f5eb"/><g fill="#4b5344" font-family="Arial,sans-serif">
 <text x="35" y="35" font-size="14" letter-spacing="2">EPIDIDYMIS · DUCT LINING AND CELL RELATIONSHIPS</text><text x="35" y="61" font-size="12">Original concepts · no source registration, measured dimensions or cell counts</text>
 <text x="35" y="110" font-size="14" letter-spacing="1.2">ONE COILED DUCT · A SELECTED SECTION CONCEPT</text>
 <path d="M105 255Q100 160 168 170Q228 178 198 240Q165 315 233 330Q293 340 280 260Q267 176 330 174Q391 180 364 250Q345 308 405 315" fill="none" stroke="#b99d91" stroke-width="22" stroke-linecap="round"/>
 <path d="M105 255Q100 160 168 170Q228 178 198 240Q165 315 233 330Q293 340 280 260Q267 176 330 174Q391 180 364 250Q345 308 405 315" fill="none" stroke="#f7f0e4" stroke-width="9" stroke-linecap="round"/>
 <path d="M292 140V350" stroke="#8f9d83" stroke-width="2" stroke-dasharray="7 7"/><path d="M417 250H535" stroke="#b8ab94" stroke-width="2" stroke-dasharray="4 7"/>
 <text x="425" y="230" font-size="10">Concept only</text><circle cx="660" cy="250" r="120" fill="#d7c7ac"/><circle cx="660" cy="250" r="108" fill="#d4b8aa" stroke="#968773" stroke-width="2"/><circle cx="660" cy="250" r="75" fill="#faf8ee"/>
 <g stroke="#9b947e" stroke-width="2" fill="none"><path d="M633 231q20 12 13 32t18 24M683 247q-14 19 7 28"/></g><g fill="#a59b83"><ellipse cx="629" cy="228" rx="7" ry="4" transform="rotate(25 629 228)"/><ellipse cx="687" cy="244" rx="7" ry="4" transform="rotate(-30 687 244)"/></g>
 <text x="75" y="382" font-size="12">Selected coils and plane</text><text x="563" y="382" font-size="12">Separate generic profile</text>
 ${card('duct',35,420,395,['Epididymal duct','A highly coiled tubular structure'])}
 ${card('section-plane',470,420,395,['Section-plane concept','Profiles depend on the plane'],'#d6d4b9')}
 ${card('lumen',35,525,395,['Duct lumen','Space bordered by epithelium'],'#e5dfcb')}
 ${card('sperm',470,525,395,['Luminal sperm symbols','No measured count or motility'],'#d8ccb2')}
 <text x="35" y="665" font-size="14" letter-spacing="1.2">ENLARGED EPITHELIAL STRIP · SELECTED GENERIC RELATIONSHIPS</text>
 <text x="35" y="698" font-size="12">Principal cells reach the lumen; basal cells stop below it. Shapes and proportions are illustrative.</text>
 <rect x="220" y="755" width="460" height="445" fill="#f1eadd"/><rect x="220" y="755" width="460" height="130" fill="#faf8ee"/>
 <text x="374" y="789" font-size="14">Luminal space</text>
 <path d="M220 1200V889Q285 876 373 890V1200Z" fill="#c7d1bd" stroke="#96a18b" stroke-width="2"/><path d="M373 1200V890Q440 880 526 888V1200Z" fill="#dbe0ca" stroke="#a7af97" stroke-width="2"/><path d="M526 1200V888Q600 876 680 888V1200Z" fill="#c7d1bd" stroke="#96a18b" stroke-width="2"/>
 <g stroke="#84967a" stroke-width="3" stroke-linecap="round" fill="none">${microvilli}</g>
 <ellipse cx="290" cy="1060" rx="19" ry="30" fill="#a9b59a" stroke="#8d9b7f"/><ellipse cx="455" cy="1095" rx="19" ry="30" fill="#b6c0a3" stroke="#96a184"/><ellipse cx="607" cy="1045" rx="19" ry="30" fill="#a9b59a" stroke="#8d9b7f"/>
 <path d="M335 1200Q332 1141 373 1137Q416 1141 411 1200Z" fill="#d4b7a6" stroke="#af9788" stroke-width="2"/><path d="M488 1200Q485 1141 526 1137Q569 1141 564 1200Z" fill="#d4b7a6" stroke="#af9788" stroke-width="2"/><ellipse cx="373" cy="1175" rx="17" ry="12" fill="#b59886"/><ellipse cx="526" cy="1175" rx="17" ry="12" fill="#b59886"/>
 <path d="M218 1203H682" stroke="#92826b" stroke-width="6"/>
 <g fill="#c8b89c" stroke="#ad9d82"><ellipse cx="277" cy="1240" rx="44" ry="9"/><ellipse cx="403" cy="1240" rx="44" ry="9"/><ellipse cx="542" cy="1240" rx="44" ry="9"/><ellipse cx="641" cy="1240" rx="28" ry="9"/></g>
 <g stroke="#b4aa8e" stroke-width="2"><path d="M244 1293l26 -9M440 1290l24 10M570 1298l25 -8"/></g><path d="M322 1300q21-22 45-5t29-6" stroke="#ae8f84" stroke-width="4" fill="none"/>
 <g stroke="#b3a48e" stroke-width="1.5" fill="none"><path d="M642 836L725 816M680 889L725 922M526 1174L725 1149M218 1203L150 1259M278 1240L150 1293"/></g>
 <text x="725" y="810" font-size="12">Long microvilli</text><text x="725" y="830" font-size="12">No beating action</text><text x="725" y="916" font-size="12">Apical face</text><text x="725" y="1143" font-size="12">Short basal cell</text><text x="35" y="1273" font-size="12">Basal lamina</text><text x="35" y="1308" font-size="12">Muscle / stroma outside</text>
 ${card('epithelium',35,1340,260,['Pseudostratified lining','Nuclei at different heights'])}
 ${card('principal',320,1340,260,['Principal cell','Basal-to-luminal extent'],'#c7d1bd')}
 ${card('basal',605,1340,260,['Basal cell','Does not reach the lumen'])}
 ${card('stereocilia',35,1445,260,['Stereocilia','Long nonmotile microvilli'],'#d3d9bf')}
 ${card('polarity',320,1445,260,['Epithelial polarity','Luminal and basal faces'],'#d9d7bc')}
 ${card('basal-lamina',605,1445,260,['Basal lamina','Outside the epithelial cells'],'#d7c8b0')}
 ${card('muscle',35,1550,395,['Surrounding smooth muscle','Selected wall-support context'],'#d1c3a8')}
 ${card('stroma',470,1550,395,['Supporting stroma','Connective tissue and vessels'],'#dfd7b9')}
 <text x="35" y="1680" font-size="12">Wall and epithelial features vary along the organ. This selected profile is not a universal regional map.</text><text x="35" y="1710" font-size="12">No source-registered cells, fixed ratios, sperm density, measured transport or fertility model.</text><text x="35" y="1740" font-size="12">The section and enlarged strip are teaching views, without verified source lumen connections.</text></g></svg>`;
}
