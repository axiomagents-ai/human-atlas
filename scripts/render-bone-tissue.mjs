// Offline SVG raster QA, not browser layout or medical acceptance.
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';
import {boneDrawing} from '../dist/bone-tissue-visuals.js';
const require=createRequire(import.meta.url);
const sharp=require(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'sharp'));
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const out=path.join(root,'tmp/bone-tissue');fs.mkdirSync(out,{recursive:true});
const css=fs.readFileSync(path.join(root,'dist/bone-tissue.css'),'utf8');
const styles=css.split('}').filter(s=>/\.bt-map|\.bt-leader|\.bt-target|\.bt-hit/.test(s)&&!s.includes('@media')).map(s=>s+'}').join('');
for(const [stage,part]of [['shaft','bt-cortex'],['osteon','bt-lacunae'],['cell','bt-process']]){
  const svg=boneDrawing(stage,part).replace('><rect',`><style>${styles}</style><rect`);
  fs.writeFileSync(path.join(out,stage+'.svg'),svg);
  await sharp(Buffer.from(svg)).png().toFile(path.join(out,stage+'.png'));
}
console.log(JSON.stringify({status:'rendered',directory:out,scope:'Three original SVG maps. Not browser/device or medical approval.'}));
