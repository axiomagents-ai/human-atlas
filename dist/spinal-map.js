import {spinalParts} from './spinal-content.js';
export function spinalMap(){
 const box=(id,x,y,w,lines,fill='#c6d2bd')=>{const r=spinalParts.find(p=>p.id==='sc-s-'+id);return `<g data-part="${r.id}" role="button" tabindex="0" aria-label="${r.name}" aria-pressed="false"><rect class="focus" x="${x}" y="${y}" width="${w}" height="84" rx="12" fill="${fill}" stroke="#a7b7a0"/>${lines.map((s,i)=>`<text x="${x+15}" y="${y+28+i*22}" font-size="14">${s}</text>`).join('')}</g>`;};
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 1380" role="group" aria-labelledby="sc-title sc-desc"><title id="sc-title">Spinal cord tissue and selected neural routes</title><desc id="sc-desc">Original generic transverse cord concept. Gray matter is central and white matter surrounds it. Dorsal is posterior; ventral is anterior. Separate sensory and motor axons travel through their roots and together in a mixed spinal nerve. The sensory soma sits on a side branch in a dorsal root ganglion. Independent long-route arrows indicate ascending and descending directions, without a complete circuit, named tract boundary, calibrated dimensions or registration to source segments.</desc><defs><marker id="sc-blue" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#708e9d"/></marker><marker id="sc-red" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10Z" fill="#b28b7d"/></marker></defs><rect width="900" height="1380" fill="#f6f5eb"/><g fill="#36503f" font-family="Arial,sans-serif"><text x="35" y="35" font-size="14" letter-spacing="2">SPINAL CORD · TISSUE AND NEURAL ROUTES</text><text x="35" y="61" font-size="12">Original concept · no segment-specific registration or measured neural activity</text>
 ${box('gray',35,95,395,['Inner gray matter','Cell bodies, dendrites and glia'])}
 ${box('white',470,95,395,['Surrounding white matter','Many myelinated axons'],'#ded8bd')}
 <text x="35" y="221" font-size="14" letter-spacing="1.5">GENERIC TRANSVERSE CONCEPT · TISSUE SHAPE VARIES</text>
 <text x="120" y="263" font-size="12">DORSAL / POSTERIOR ↑</text><ellipse cx="255" cy="380" rx="161" ry="105" fill="#e1d9bb" stroke="#b7ac8b" stroke-width="2"/>
 <path d="M240 373C225 357 191 297 176 302C161 308 192 351 192 378C186 401 162 432 175 443C193 454 223 420 240 400L270 400C287 420 317 454 335 443C348 432 324 401 318 378C318 351 349 308 334 302C319 297 285 357 270 373Z" fill="#b6c9b0" stroke="#839f82" stroke-width="2"/>
 <circle cx="255" cy="385" r="7" fill="#f6f5eb" stroke="#8c9f8c" stroke-width="2"/>
 <text x="120" y="513" font-size="12">VENTRAL / ANTERIOR ↓</text>
 <path d="M800 341H693Q640 341 585 304Q520 272 375 340" fill="none" stroke="#708e9d" stroke-width="4" marker-end="url(#sc-blue)"/>
 <path d="M332 437Q485 489 580 389Q625 360 693 359H800" fill="none" stroke="#b28b7d" stroke-width="4" marker-end="url(#sc-red)"/>
 <ellipse cx="588" cy="308" rx="44" ry="35" fill="#dbe5e5" stroke="#9bb2b9"/><path d="M585 304L585 292L599 292" fill="none" stroke="#708e9d" stroke-width="3"/><circle cx="608" cy="292" r="8" fill="#708e9d"/>
 <path d="M585 304Q520 272 375 340" fill="none" stroke="#708e9d" stroke-width="4" marker-end="url(#sc-blue)"/>
 <text x="470" y="244" font-size="12">Sensory soma on a side branch</text><text x="495" y="451" font-size="12">Distinct sensory and motor axons</text><text x="688" y="389" font-size="12">MIXED NERVE</text><text x="35" y="548" font-size="12">Qualitative root relationships only · no prescribed central synapse or complete reflex</text>
 ${box('dorsal-horn',35,580,260,['Dorsal horn','Gray matter; sensory input'])}
 ${box('ventral-horn',320,580,260,['Ventral horn','Skeletal-motor example'])}
 ${box('central-canal',605,580,260,['Central canal concept','Ependymal cell lining'],'#ded8bd')}
 ${box('dorsal-root',35,695,260,['Dorsal root','Sensory axons enter'],'#c5d7dc')}
 ${box('ganglion',320,695,260,['Dorsal root ganglion','Sensory neuron cell bodies'],'#c5d7dc')}
 ${box('ventral-root',605,695,260,['Ventral root','Motor axons leave'],'#ddc8bd')}
 ${box('spinal-nerve',35,810,395,['Mixed spinal nerve','Different sensory and motor axons'],'#c6d5ce')}
 ${box('interneuron',470,810,395,['Spinal interneuron','Local circuit relationships'],'#c6d5ce')}
 <text x="35" y="949" font-size="14" letter-spacing="1.5">LONG-ROUTE DIRECTIONS · SEPARATE CONCEPT SYMBOLS</text>
 <path d="M210 1090V990" stroke="#708e9d" stroke-width="5" marker-end="url(#sc-blue)"/><path d="M650 990V1090" stroke="#b28b7d" stroke-width="5" marker-end="url(#sc-red)"/>
 <text x="250" y="1035" font-size="12">Toward higher</text><text x="250" y="1055" font-size="12">CNS levels</text><text x="690" y="1035" font-size="12">From the brain</text><text x="690" y="1055" font-size="12">to spinal circuits</text>
 ${box('ascending',35,1130,395,['Ascending pathways','Information toward higher CNS'],'#c5d7dc')}
 ${box('descending',470,1130,395,['Descending pathways','Influence spinal neurons'],'#ddc8bd')}
 <text x="35" y="1260" font-size="12">No named tract boundaries, crossing points, measured dimensions or complete motor pathway.</text><text x="35" y="1290" font-size="12">A canal marker does not establish an open, continuous lumen in an adult or in the source geometry.</text><text x="35" y="1320" font-size="12">Cord-segment surfaces, vertebral levels and this tissue concept remain separate representations.</text></g></svg>`;
}
