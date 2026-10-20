import { layers } from './pathway-data.js';

const text=(x,y,s,extra='')=>`<text x="${x}" y="${y}" ${extra}>${String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;')}</text>`;
const circle=(x,y,rx,ry,fill)=>`<ellipse cx="${x}" cy="${y}" rx="${rx}" ry="${ry}" fill="${fill}" stroke="none"/>`;

export function retinaSVG(selected='segments') {
  let details='';
  // Stylised texture: cell counts and thickness are deliberately not quantitative.
  for(let n=0;n<13;n++){
    const x=130+n*29;
    details+=`<path d="M${x} 70v26m6-25v26" stroke="#71533f" stroke-width="2" opacity=".5"/>`;
    details+=`<path d="M${x+3} 110v72" stroke="#72947a" stroke-width="8"/><path d="M${x+3} 187v36" stroke="#9aaa88" stroke-width="12"/>`;
    for(let k=0;k<8;k++)details+=`<path d="M${x-2} ${115+k*8}h10" stroke="#395f4f" stroke-width="1"/>`;
    for(let k=0;k<3;k++)details+=circle(x+(k%2)*8,256+k*23,7,9,'#9b89a9');
    for(let k=0;k<3;k++)details+=circle(x+(k%2)*9,380+k*24,7,8,'#899eb5');
    if(n%2===0)details+=circle(x,540,11,12,'#a78091');
    details+=`<path d="M${x} 329v29m-9-21 18 12m-18 0 18-12" stroke="#b09a78" stroke-width="1.5"/>`;
    details+=`<path d="M${x} 447v66m-12-47 24 13m-24 12 24-14" stroke="#91ae9f" stroke-width="1.2"/>`;
  }
  for(let i=0;i<5;i++)details+=`<path d="M118 ${568+i*5} Q320 ${562+i*5} 498 ${571+i*5}" stroke="#a9b58e" fill="none"/>`;
  return `<svg class="anatomy-map retina-map" viewBox="0 0 850 670" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Schematic retinal layer map. Pigment epithelium above; vitreous below. Light travels upward. Select a layer with the adjacent buttons."><defs><marker id="light-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0 10 5 0 10Z" fill="#ac8545" stroke="none"/></marker></defs><rect width="850" height="670" fill="#f9faf4"/>${text(120,30,'OUTER SIDE · TOWARD PIGMENT EPITHELIUM','class="map-small"')}${layers.map(l=>`<rect x="115" y="${l.y}" width="395" height="${l.h}" fill="${l.color}" stroke="none"/>`).join('')}<g aria-hidden="true">${details}</g>${layers.map(l=>`<g class="map-target ${selected===l.id?'selected':''}" data-part="${l.id}" tabindex="0" role="button" aria-label="Select ${l.name}" aria-pressed="${selected===l.id}"><rect class="hit-band" x="110" y="${l.y-1}" width="405" height="${l.h+2}"/><path class="label-leader" d="M515 ${l.y+l.h/2}H546"/>${text(557,l.y+l.h/2+5,l.name,'class="map-label"')}</g>`).join('')}<path d="M66 580V120" fill="none" stroke="#ac8545" stroke-width="2" marker-end="url(#light-arrow)"/>${text(48,375,'LIGHT','transform="rotate(-90 48 375)" class="map-small" fill="#8f6e36"')}${text(120,643,'INNER SIDE · TOWARD VITREOUS','class="map-small"')}</svg>`;
}

export function rodSVG(selected='outer-segment') {
  const group=(id,label,body)=>`<g class="rod-target ${selected===id?'selected':''}" data-part="${id}" tabindex="0" role="button" aria-label="Select ${label}" aria-pressed="${selected===id}">${body}</g>`;
  const label=(x,y,txt,anchor='start')=>text(x,y,txt,`class="map-label" text-anchor="${anchor}"`);
  let discs='';for(let i=0;i<27;i++)discs+=`<path d="M323 ${90+i*5.3}q22 5 44 0" fill="none" stroke="#688c6d" stroke-width="2"/>`;
  const mito=(x,y,rotation=0)=>`<g transform="translate(${x} ${y}) rotate(${rotation})"><ellipse rx="9" ry="23" fill="#d6b579" stroke="#a57e40" stroke-width="1.3"/><path d="m-3-15 7 5-8 5 8 5-8 5 6 6" fill="none" stroke="#98723a" stroke-width="1.2"/></g>`;
  return `<svg class="anatomy-map rod-map" viewBox="0 0 850 670" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Illustrative rod photoreceptor. Outer segment at top, inner segment below, nucleus and synaptic terminal lower down. Accessory inner segment beside the outer segment. Compartments are not to scale."><defs><linearGradient id="rod-membrane"><stop stop-color="#e5eddb"/><stop offset="1" stop-color="#bacdb4"/></linearGradient></defs><rect width="850" height="670" fill="#f9faf4"/>${text(330,29,'TOWARD RPE','class="map-small"')}<path d="M307 285Q288 320 302 380Q306 402 322 417V443Q290 460 308 491Q319 506 332 506V565Q304 570 306 593Q337 616 381 594Q382 573 352 565V505Q387 494 380 465Q378 448 363 442V416Q383 402 392 382L404 302Q410 276 404 251L393 145Q389 126 386 145L381 246Q378 276 367 290Z" fill="url(#rod-membrane)" stroke="#6f896b" stroke-width="2"/>
  ${group('accessory','Accessory inner segment',`<path class="part-shape" d="M370 298Q384 277 382 247L386 145Q389 126 393 145L404 251Q410 279 401 305Z" fill="#d4c8e0" stroke="#9b85b3"/><path d="M387 161 388 282m3-124 4 128m-4-114 9 98" stroke="#8b71a4" fill="none" stroke-width="1.5"/><path class="label-leader" d="M399 197H510"/>${label(522,194,'Accessory inner segment')}${text(522,213,'REPORTED IN HUMAN RODS · 2025','class="map-small"')}`)}
  ${group('outer-segment','Outer segment and discs',`<rect class="part-shape" x="319" y="76" width="52" height="166" rx="21" fill="#d1dfc6" stroke="#709168" stroke-width="2"/>${discs}<path class="label-leader" d="M318 143H275"/>${label(260,148,'Outer segment & discs','end')}`)}
  ${group('connecting-cilium','Connecting cilium',`<path class="part-shape" d="M323 239V299H333V242" fill="#d1bb8b" stroke="#a88d58" stroke-width="2"/><path class="label-leader" d="M323 262H275"/>${label(260,267,'Connecting cilium','end')}`)}
  ${group('inner-segment','Inner segment',`<path class="part-shape" d="M307 289Q295 321 303 380Q307 398 322 412H363Q381 397 391 379L401 307" fill="none" stroke="#7d9b73" stroke-width="2"/><path class="label-leader" d="M304 382H275"/>${label(260,387,'Inner segment','end')}`)}
  ${group('mitochondria','Mitochondria',`<rect class="part-shape invisible-hit" x="307" y="253" width="98" height="117" rx="9"/>${mito(321,323,-7)}${mito(347,326,5)}${mito(376,325,10)}${mito(391,272,-6)}<path class="label-leader" d="M386 326H510"/>${label(522,331,'Mitochondria')}`)}
  ${group('nucleus','Nucleus',`<ellipse class="part-shape" cx="343" cy="475" rx="26" ry="28" fill="#c9bbdb" stroke="#937ead" stroke-width="2"/><path d="m331 459 20 10-17 9 14 12m-8-36 10 12-18 19" fill="none" stroke="#b0a0c4" stroke-width="2"/><path class="label-leader" d="M371 475H510"/>${label(522,480,'Nucleus')}${text(522,499,'OUTER NUCLEAR LAYER','class="map-small"')}`)}
  ${group('terminal','Synaptic terminal',`<path class="part-shape" d="M332 565Q306 570 306 593Q337 616 381 594Q382 573 352 565" fill="#c1d4cc" stroke="#6b9686" stroke-width="2"/>${circle(326,585,3,3,'#829f93')}${circle(337,580,3,3,'#829f93')}${circle(351,585,3,3,'#829f93')}${circle(362,581,3,3,'#829f93')}<path class="label-leader" d="M306 589H275"/>${label(260,586,'Synaptic terminal','end')}${text(260,605,'OUTER PLEXIFORM LAYER','class="map-small" text-anchor="end"')}`)}
  ${text(330,648,'TOWARD INNER RETINA','class="map-small"')}</svg>`;
}
