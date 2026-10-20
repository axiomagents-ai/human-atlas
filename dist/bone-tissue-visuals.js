const text=(x,y,s,attrs='')=>`<text x="${x}" y="${y}" ${attrs}>${s}</text>`;
const label=(x,y,s)=>text(x,y,s,'class="bt-map-label"');
const leader=d=>`<path class="bt-leader" d="${d}"/>`;
const target=(id,name,body,selected)=>`<g class="bt-target ${selected===id?'selected':''}" data-part="${id}" role="button" tabindex="0" aria-label="Select ${name}" aria-pressed="${selected===id}">${body}</g>`;
const wrap=(title,content)=>`<svg class="bt-map" viewBox="0 0 900 640" xmlns="http://www.w3.org/2000/svg" role="group" aria-label="${title}. Teaching schematic, not to scale. Parts can also be selected in the structure list."><rect width="900" height="640" fill="#f9faf5"/>${content}${text(48,605,'SCHEMATIC · NOT TO SCALE','class="bt-map-note"')}</svg>`;

export function shaftSVG(selected='bt-cortex') {
  const ring=(r1,r2)=>`M${300-r1} 300a${r1} ${r1} 0 1 0 ${2*r1} 0a${r1} ${r1} 0 1 0 ${-2*r1} 0M${300-r2} 300a${r2} ${r2} 0 1 0 ${2*r2} 0a${r2} ${r2} 0 1 0 ${-2*r2} 0`;
  return wrap('Simplified transverse section of an adult long-bone shaft',`
    ${text(48,50,'A SECTION THROUGH THE SHAFT','class="bt-map-note"')}
    ${target('bt-cortex','Compact cortex',`<path class="bt-shape" d="${ring(185,94)}" fill-rule="evenodd" fill="#d6c5a3" stroke="#ae9671"/>${leader('M438 184H535L560 166')}${label(575,171,'Compact cortex')}`,selected)}
    ${target('bt-marrow','Medullary cavity',`<circle class="bt-shape" cx="300" cy="300" r="91" fill="#eeddd1" stroke="#c8a58d"/>${leader('M305 300H535L560 280')}${label(575,285,'Medullary cavity')}`,selected)}
    ${target('bt-periosteum','Periosteum',`<circle class="bt-shape" cx="300" cy="300" r="191" fill="none" stroke="#789483" stroke-width="8"/>${leader('M464 397H535L560 406')}${label(575,411,'Periosteum')}`,selected)}
    ${target('bt-endosteum','Endosteum',`<circle class="bt-shape" cx="300" cy="300" r="95" fill="none" stroke="#9c82a6" stroke-width="5"/>${leader('M365 369L462 478H560')}${label(575,483,'Endosteum')}`,selected)}
    ${text(190,540,'Outer covering → cortex → marrow space','class="bt-map-caption"')}`);
}

const polar=(cx,cy,r,a)=>[cx+r*Math.cos(a),cy+r*Math.sin(a)];
export function osteonSVG(selected='bt-lamellae') {
  let rings='',lacunae='',channels='';
  for(let i=0;i<7;i++)rings+=`<circle cx="300" cy="310" r="${172-i*19}" fill="${i%2?'#ddcdae':'#ccb88f'}" stroke="#b49b71" stroke-width="1.3"/>`;
  for(const [r,n,phase]of [[75,6,.3],[112,8,.2],[150,10,.05]])for(let i=0;i<n;i++){
    const a=phase+i*Math.PI*2/n,[x,y]=polar(300,310,r,a);
    lacunae+=`<ellipse cx="${x.toFixed(2)}" cy="${y.toFixed(2)}" rx="11" ry="4.2" transform="rotate(${(a*180/Math.PI+90).toFixed(2)} ${x} ${y})" fill="#786c5a"/>`;
    for(const d of [-.065,.065]){const p=polar(300,310,r-16,a+d),q=polar(300,310,r+16,a+d);channels+=`<path d="M${p}Q${x} ${y} ${q}" stroke="#8d816a" fill="none" stroke-width="1.1"/>`;}
  }
  return wrap('Transverse teaching map of a secondary osteon',`
    ${text(48,50,'ONE SECONDARY OSTEON · TRANSVERSE VIEW','class="bt-map-note"')}
    ${target('bt-interstitial','Interstitial lamellae',`<path class="bt-shape" d="M78 90H504V533H78Z" fill="#e9dfc6" stroke="#cabe9d"/><path d="M90 102q70 40 44 124M97 95q76 43 46 132M102 522q30-57 122-18m-111 22q40-45 113-12M474 468q-21-68 22-118m-13 125q-23-68 17-115" fill="none" stroke="#bdaa85" stroke-width="3"/>${leader('M504 106H560')}${label(575,111,'Interstitial lamellae')}`,selected)}
    ${target('bt-lamellae','Concentric lamellae',`<g class="bt-shape">${rings}</g>${leader('M416 203L510 184H560')}${label(575,189,'Concentric lamellae')}`,selected)}
    ${target('bt-canaliculi','Canaliculi',`<g class="bt-shape">${channels}</g><path class="bt-hit" d="M360 310h55"/>${leader('M397 294H560')}${label(575,299,'Canaliculi')}`,selected)}
    ${target('bt-lacunae','Osteocyte lacunae',`<g class="bt-shape">${lacunae}</g>${leader('M416 386L525 389H560')}${label(575,394,'Osteocyte lacunae')}`,selected)}
    ${target('bt-central-canal','Central canal',`<circle class="bt-shape" cx="300" cy="310" r="39" fill="#f4ede2" stroke="#b29a71"/><ellipse cx="288" cy="310" rx="9" ry="14" fill="#bc7870"/><ellipse cx="312" cy="307" rx="9" ry="12" fill="#7f9dad"/>${leader('M302 343L533 453H560')}${label(575,458,'Central canal')}`,selected)}
    ${target('bt-cement-line','Cement line',`<circle class="bt-shape" cx="300" cy="310" r="180" fill="none" stroke="#83715c" stroke-width="4"/>${leader('M415 449L524 520H560')}${label(575,525,'Cement line')}`,selected)}
    ${text(155,568,'Counts and arrangement are illustrative.','class="bt-map-caption"')}`);
}

export function osteocyteSVG(selected='bt-cell-body') {
  const paths=['M284 287Q212 222 144 163','M271 298Q189 294 100 286','M279 319Q205 366 132 431','M314 281Q336 193 371 125','M337 289Q404 223 463 207','M343 306Q422 316 488 356','M326 325Q356 407 388 487','M297 329Q282 414 249 483'];
  const channelPaths=paths.map(d=>`<path d="${d}"/>`).join('');
  return wrap('An osteocyte and its surrounding lacuno-canalicular spaces',`
    ${text(48,50,'CELLULAR CONTENTS AND MATRIX SPACES','class="bt-map-note"')}
    ${target('bt-matrix','Mineralised matrix',`<rect class="bt-shape" x="70" y="88" width="451" height="456" rx="28" fill="#ded0b3" stroke="#bca982"/>${leader('M515 115H560')}${label(575,120,'Mineralised matrix')}`,selected)}
    ${target('bt-canaliculus','Canaliculus channel',`<g class="bt-shape" fill="none" stroke="#f9f7ea" stroke-width="17" stroke-linecap="round">${channelPaths}</g>${leader('M414 222L530 209H560')}${label(575,214,'Canaliculus · channel')}`,selected)}
    ${target('bt-lacuna','Lacuna space',`<ellipse class="bt-shape" cx="307" cy="304" rx="73" ry="53" fill="#faf8ed" stroke="#b4a47e" stroke-width="1.5"/>${leader('M374 281L530 277H560')}${label(575,282,'Lacuna · space')}`,selected)}
    ${target('bt-process','Cell process',`<g class="bt-shape" fill="none" stroke="#548372" stroke-width="5.5" stroke-linecap="round">${channelPaths}</g>${leader('M424 326L530 359H560')}${label(575,364,'Cell process')}`,selected)}
    ${target('bt-cell-body','Osteocyte cell body',`<ellipse class="bt-shape" cx="307" cy="304" rx="47" ry="31" fill="#8eaf99" stroke="#4a7762" stroke-width="2"/><ellipse cx="303" cy="303" rx="16" ry="12" fill="#677f86" stroke="none"/>${leader('M345 318L530 440H560')}${label(575,445,'Osteocyte cell body')}`,selected)}
    ${text(109,575,'Gaps and channel widths are enlarged for clarity.','class="bt-map-caption"')}`);
}
export const boneDrawing=(stage,part)=>stage==='shaft'?shaftSVG(part):stage==='osteon'?osteonSVG(part):osteocyteSVG(part);
