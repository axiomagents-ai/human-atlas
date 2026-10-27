import {esophagusParts} from './esophagus-content.js';
const xml=s=>s.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('\"','&quot;');
const target=(id,body)=>{const p=esophagusParts.find(p=>p.id==='es-s-'+id);return `<g data-part="${p.id}" role="button" tabindex="0" aria-label="${xml(p.name)}" aria-pressed="false">${body}</g>`;};
const label=(x,y,a,b)=>`<text x="${x}" y="${y}" font-size="18" font-weight="600">${xml(a)}</text><text x="${x}" y="${y+23}" font-size="14">${xml(b)}</text>`;
const band=(id,y,h,fill,a,b)=>target(id,`<rect class="focus" x="38" y="${y}" width="824" height="${h}" rx="9" fill="${fill}" stroke="#b2baa5"/>${label(58,y+29,a,b)}`);
function shell(title,desc,body){return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 930" role="group" aria-labelledby="es-title es-desc"><title id="es-title">${title}</title><desc id="es-desc">${desc}</desc><rect width="900" height="930" rx="12" fill="#f7f5ed"/><g fill="#36513f" font-family="Arial,sans-serif"><text x="38" y="36" font-size="14" letter-spacing="1.5">${title.toUpperCase()}</text><text x="38" y="62" font-size="13" fill="#73806e">Original human teaching concept · unscaled · separate from source geometry</text>${body}</g></svg>`;}
export function esophagusMap(stage='wall'){
 if(stage==='epithelium')return epithelium();
 return shell('Esophagus · selected wall relationships','Unscaled wall plan from luminal space outward. Epithelium, lamina propria and muscularis mucosae form mucosa. A submucosal gland has a schematic duct to the lumen. Muscularis externa and outer covering vary by region.',`
 ${band('lumen',90,68,'#e9e2c9','Luminal space','Passage space · no reconstructed source lumen')}
 ${band('lining',166,70,'#d7b8a7','Stratified squamous lining','Nonkeratinized epithelium · separate enlargement in step 03')}
 ${band('lamina',244,68,'#dce1cd','Lamina propria','Connective tissue beneath the lining')}
 ${band('mucosa-muscle',320,68,'#c6c9ad','Muscularis mucosae','Thin smooth-muscle component of the mucosa')}
 <text x="58" y="411" font-size="13">MUCOSA = epithelium + lamina propria + muscularis mucosae</text>
 ${band('submucosa',429,80,'#e5d4b9','Submucosa','Supporting tissue · glands, vessels and nerves')}
 ${target('glands',`<rect class="focus" x="38" y="519" width="824" height="92" rx="9" fill="#dfcbb6" stroke="#b2baa5"/>${label(58,550,'Submucosal gland & duct','Mucus toward lumen · qualitative route')}<g fill="#b9907c" stroke="#97705f" stroke-width="2"><ellipse cx="683" cy="567" rx="20" ry="15"/><ellipse cx="716" cy="579" rx="20" ry="15"/><ellipse cx="746" cy="562" rx="20" ry="15"/><path d="M700 554L712 540L727 552" fill="none"/></g><path d="M719 540H802V126H777" fill="none" stroke="#7b9173" stroke-width="4"/><path d="M782 120L772 126L782 132" fill="none" stroke="#7b9173" stroke-width="3"/><text x="590" y="600" font-size="12">Symbolic duct crosses mucosa</text>`)}
 ${target('externa',`<rect class="focus" x="38" y="623" width="824" height="175" rx="9" fill="#cdb7ab" stroke="#b2baa5"/>${label(58,652,'Muscularis externa','Inner circular + outer longitudinal muscle layers')}<line x1="58" x2="842" y1="690" y2="690" stroke="#a38c7e"/><text x="58" y="719" font-size="14">UPPER REGION</text><text x="329" y="719" font-size="14">MIDDLE REGION</text><text x="613" y="719" font-size="14">LOWER REGION</text><text x="58" y="744" font-size="15">Mainly skeletal</text><text x="329" y="744" font-size="15">Skeletal + smooth</text><text x="613" y="744" font-size="15">Mainly smooth</text><text x="58" y="777" font-size="12">Qualitative regional summary · no exact thirds, source boundaries or contraction model</text>`)}
 ${band('outer',810,68,'#d4ddcc','Adventitial covering','Predominant outer covering · short abdominal portion has serosa')}
 <text x="38" y="908" font-size="12" fill="#73806e">Selected wall plan. No measured thickness, gland density, motility or clinical interpretation.</text>`);
}
function epithelium(){
 const nuclei=(count,y,spacing=78,start=74)=>Array.from({length:count},(_,i)=>`<ellipse cx="${start+i*spacing}" cy="${y}" rx="9" ry="5" fill="#716e66"/>`).join('');
 const basal=Array.from({length:10},(_,i)=>`<rect x="${48+i*80}" y="440" width="75" height="86" rx="23" fill="${i%2?'#c5b9a8':'#d5c6b0'}" stroke="#a69987"/><ellipse cx="${85+i*80}" cy="484" rx="10" ry="15" fill="#78756d"/>`).join('');
 const intermediate=Array.from({length:8},(_,i)=>`<path d="M${48+i*100} 343l25 -38h50l24 38l-20 57h-57Z" fill="${i%2?'#dfcbbb':'#d5bbac'}" stroke="#b29a89"/><ellipse cx="${97+i*100}" cy="350" rx="11" ry="10" fill="#8a7b70"/>`).join('');
 const flat=Array.from({length:9},(_,i)=>`<rect x="${48+i*89}" y="206" width="86" height="43" rx="19" fill="#dfc4b4" stroke="#b69d8c"/>`).join('');
 return shell('Esophagus · stratified epithelial lining','Separate unscaled epithelial enlargement. Flattened nucleated superficial cells lie above suprabasal and basal examples. Basement membrane is extracellular support between epithelium and lamina propria; no fixed layer count or turnover model.',`
 <text x="38" y="105" font-size="16">LUMINAL SIDE</text><text x="38" y="130" font-size="13">Free surface · no keratin sheet in this human normal-lining concept</text>
 ${target('surface',`<rect class="focus" x="38" y="154" width="824" height="108" rx="9" fill="#f0dfd1" stroke="#b2baa5"/><text x="58" y="181" font-size="17" font-weight="600">Flattened superficial cells · nuclei retained</text>${flat}${nuclei(9,227,89,91)}`)}
 ${target('suprabasal',`<rect class="focus" x="38" y="274" width="824" height="141" rx="9" fill="#ecd8c9" stroke="#b2baa5"/>${intermediate}<text x="58" y="299" font-size="17" font-weight="600">Suprabasal cell examples</text>`)}
 ${target('basal',`<rect class="focus" x="38" y="427" width="824" height="137" rx="9" fill="#e5dbca" stroke="#b2baa5"/>${basal}<text x="58" y="550" font-size="17" font-weight="600">Basal cells · deeper renewal context, without a turnover clock</text>`)}
 ${target('basement',`<rect class="focus" x="38" y="577" width="824" height="80" rx="9" fill="#d0dcca" stroke="#a3b49b"/><path d="M58 595H842" stroke="#79936f" stroke-width="5"/><text x="58" y="627" font-size="17" font-weight="600">Basement membrane · extracellular supporting boundary</text><text x="58" y="648" font-size="13">Distinct from the basal epithelial cells above</text>`)}
 <rect x="38" y="668" width="824" height="67" rx="9" fill="#e4e8d6"/><text x="58" y="697" font-size="17">Lamina propria beneath the epithelial sheet</text><text x="58" y="721" font-size="13">Supporting connective tissue · fine vessels and papillae omitted</text>
 ${target('sheet',`<rect class="focus" x="38" y="754" width="824" height="91" rx="9" fill="#eee7d4" stroke="#b2baa5"/>${label(58,785,'Many layers together form one epithelial sheet','Stratified = layered · drawing gives no measured cell count or thickness')}`)}
 <text x="38" y="878" font-size="13">The esophagogastric transition leads to simple columnar gastric lining.</text>
 <text x="38" y="900" font-size="12" fill="#73806e">Separate teaching comparison only · no transition line mapped onto the source organs</text>`);
}
