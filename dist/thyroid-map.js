import {thyroidParts} from './thyroid-content.js';
export function thyroidMap(){
 const p=(id,body)=>{const r=thyroidParts.find(p=>p.id==='ty-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false">${body}</g>`;};
 const box=(x,y,w,h,fill,lines)=>`<rect class="focus" x="${x}" y="${y}" width="${w}" height="${h}" rx="12" fill="${fill}" stroke="#b1b9a3"/>${lines.map((s,i)=>`<text x="${x+12}" y="${y+26+i*21}" font-size="14">${s}</text>`).join('')}`;
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1000" role="group" aria-labelledby="ty-title ty-desc"><title id="ty-title">Thyroid follicles and endocrine destinations</title><desc id="ty-desc">Original follicle concept, without gland geometry or tissue registration. A lining surrounds a colloid-containing lumen; apical faces lumen, basal faces surrounding tissue. Thyroglobulin storage differs from T3/T4 release to blood. C-cell calcitonin is distinct from parathyroid PTH. No fixed cell arrangement or measured endocrine simulation.</desc><defs><marker id="ty-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#6b8a79"/></marker></defs><rect width="900" height="1000" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif">
 <text x="35" y="34" font-size="14" letter-spacing="2">THYROID · FOLLICLE, CELL POLARITY AND BLOOD</text><text x="35" y="59" font-size="11" fill="#72816e">Original concept · no supplied gland mesh, calibrated section or fixed cell count</text>
 ${p('follicle',box(35,105,250,65,'#d4cfb6',['Thyroid follicle','Lining plus enclosed space']))}
 ${p('lumen',box(35,195,250,65,'#e1d6af',['Follicular lumen','The enclosed cavity']))}
 ${p('colloid',box(35,285,250,65,'#ddbc99',['Colloid','Material within the lumen']))}
 <circle cx="430" cy="230" r="105" fill="#bccbb4" stroke="#8fa58c" stroke-width="2"/><circle cx="430" cy="230" r="74" fill="#ddbc99" stroke="#b99d7e"/>
 ${Array.from({length:8},(_,i)=>{const a=i*Math.PI/4;return `<circle cx="${430+89*Math.cos(a)}" cy="${230+89*Math.sin(a)}" r="7" fill="#78947f"/>`;}).join('')}
 <text x="395" y="225" font-size="13">LUMEN</text><text x="392" y="246" font-size="12">+ colloid</text>
 ${p('follicular',box(575,105,290,65,'#bfd0bc',['Follicular cell','Epithelial lining cell']))}
 ${p('apical',box(575,195,290,65,'#c9d9c5',['Apical surface','Colloid-facing side']))}
 ${p('basal',box(575,285,290,65,'#bdcfca',['Basal surface','Toward tissue and capillaries']))}
 <text x="35" y="392" font-size="12">The circle is illustrative: cell shapes, number and section size are not calibrated.</text>
 <text x="35" y="435" font-size="14" letter-spacing="1.5">01 STORAGE, RELEASE AND STIMULUS · DISTINCT CONCEPTS</text>
 ${p('thyroglobulin',box(35,465,250,95,'#ddc2a0',['Thyroglobulin','Colloid storage context','Different from free T3/T4']))}
 ${p('release',box(335,465,260,95,'#c0d1c5',['T3 / T4 release','Toward surrounding blood','No measured concentration']))}
 ${p('tsh',box(635,465,230,95,'#d2c7b2',['TSH context','Pituitary stimulus','Qualitative relationship']))}
 <text x="35" y="602" font-size="12">Storage protein and circulating hormones remain distinct; no transport or response rate is simulated.</text>
 <text x="35" y="650" font-size="14" letter-spacing="1.5">02 C-CELL AND PARATHYROID IDENTITIES</text>
 ${p('c-cell',box(35,680,250,90,'#c9d3b7',['Thyroid C cell','A different cell population','No fixed peripheral ring']))}
 ${p('calcitonin',box(335,680,260,90,'#c0d0c6',['Calcitonin','C-cell hormone to blood','Distinct from PTH']))}
 <path d="M291 723H325" fill="none" stroke="#91a58b" stroke-width="3" marker-end="url(#ty-arrow)"/>
 ${p('parathyroid',box(635,680,230,90,'#d7c1b0',['Parathyroid context','Chief-cell PTH','A separate gland']))}
 <text x="35" y="816" font-size="12">C-cell symbols do not form a fixed ring; parathyroid tissue is not included in a thyroid gland mesh.</text>
 <text x="35" y="847" font-size="12">No donor registration, measured hormone levels, clinical function assessment or endocrine simulation.</text>
 <text x="35" y="878" font-size="12">Both male and female source gland models remain unavailable in this bounded study.</text>
 </g></svg>`;
}
