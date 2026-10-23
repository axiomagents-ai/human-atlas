import {adrenalParts} from './adrenal-content.js';
export function adrenalMap(){
 const box=(id,x,y,w,lines,fill='#c6d2bd')=>{const r=adrenalParts.find(p=>p.id==='ad-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="90" rx="12" fill="${fill}" stroke="#a7b7a0"/>${lines.map((s,i)=>`<text x="${x+16}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1050" role="group" aria-labelledby="ad-title ad-desc"><title id="ad-title">Adrenal tissues and distinct endocrine signals</title><desc id="ad-desc">Original qualitative concept. Cortex and its three zones differ from medulla and chromaffin cells. ACTH, angiotensin II and potassium, and sympathetic input are distinct control contexts. Hormones enter blood. Card dimensions do not measure anatomy.</desc><defs><marker id="ad-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#708b77"/></marker></defs><rect width="900" height="1050" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">ADRENAL · TISSUES, OUTPUTS AND STIMULI</text><text x="35" y="61" font-size="12">Original concept · separate from source surfaces · no measured layers or hormone rates</text>
 ${box('capsule',35,90,830,['Connective-tissue capsule','Supporting boundary around the gland'],'#d7ceb6')}
 ${box('cortex',35,215,395,['Cortex','Steroid-producing endocrine tissue'])}
 ${box('medulla',470,215,395,['Medulla','A different endocrine tissue'],'#d7c3b0')}
 ${box('glomerulosa',35,340,395,['Zona glomerulosa','Mineralocorticoids · e.g. aldosterone'])}
 ${box('chromaffin',470,340,395,['Chromaffin cell','Medullary endocrine cell'],'#d7c3b0')}
 ${box('fasciculata',35,455,395,['Zona fasciculata','Glucocorticoids · e.g. cortisol'])}
 ${box('catecholamines',470,455,395,['Catecholamines','Epinephrine and norepinephrine'],'#d7c3b0')}
 <path d="M665 435V448" stroke="#708b77" stroke-width="3" marker-end="url(#ad-arrow)"/>
 ${box('reticularis',35,570,395,['Zona reticularis','Adrenal androgens'])}
 ${box('sympathetic',470,570,395,['Preganglionic sympathetic input','Acetylcholine stimulates chromaffin cells'],'#d7c3b0')}
 <text x="35" y="695" font-size="12">Zone cards identify principal output classes; they are not exclusive chemical inventories.</text>
 ${box('acth',35,725,395,['ACTH → glucocorticoids','Anterior-pituitary stimulation'],'#d3ccb7')}
 ${box('raas',470,725,395,['Angiotensin II + increased potassium','Stimuli for aldosterone secretion'],'#d3ccb7')}
 ${box('blood',35,865,830,['Endocrine blood destination','Adrenal hormones enter circulation · no excretory duct'],'#bed1c9')}
 <text x="35" y="991" font-size="12">Distinct signals, not a universal ACTH pathway. No source registration or clinical function assessment.</text></g></svg>`;
}
