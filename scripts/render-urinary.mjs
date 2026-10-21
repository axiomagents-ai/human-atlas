// Offline vector/image inspection; does not execute a browser or WebGL.
import fs from 'node:fs';import path from 'node:path';import {createRequire} from 'node:module';
const require=createRequire(import.meta.url),sharp=require(path.join(process.env.CODEX_PRIMARY_RUNTIME_NODE_MODULES,'sharp'));
const out='tmp/urinary-audit';fs.mkdirSync(out,{recursive:true});
for(const name of ['nephron','filtration'])await sharp(fs.readFileSync('dist/assets/urinary/'+name+'.svg')).resize({width:1000}).png().toFile(out+'/'+name+'.png');
await sharp({create:{width:2000,height:825,channels:3,background:'#ffffff'}}).composite([{input:out+'/nephron.png',left:0,top:0},{input:out+'/filtration.png',left:1000,top:0}]).png().toFile(out+'/schematics.png');
for(const n of [1,2])await sharp('dist/assets/urinary/siegerist-2017-figure'+n+'.jpg').resize({height:1000}).png().toFile(out+'/figure'+n+'.png');
console.log('Rendered two original diagrams and thumbnails of both unchanged research figures.');
