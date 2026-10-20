// Independent comparison of final GLB against retained, byte-pinned upstream GLB.
// This does not call the importer or infer medical/browser acceptance.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import assert from 'node:assert/strict';
import { fileURLToPath } from 'node:url';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
const dist=path.join(root,'dist');
const read=p=>fs.readFileSync(path.join(dist,p));
const json=p=>JSON.parse(read(p));
const sha=b=>crypto.createHash('sha256').update(b).digest('hex');
function glb(file){
  const bytes=read(file),length=bytes.readUInt32LE(12);
  assert.equal(bytes.toString('utf8',0,4),'glTF');
  assert.equal(bytes.readUInt32LE(8),bytes.length);
  return {bytes,doc:JSON.parse(bytes.toString('utf8',20,20+length)),start:28+length};
}
function values(g,index){
  const a=g.doc.accessors[index],v=g.doc.bufferViews[a.bufferView];
  const width={SCALAR:1,VEC3:3}[a.type];
  const size={5123:2,5125:4,5126:4}[a.componentType];
  assert(width&&size&&!a.sparse&&!a.normalized);
  const start=g.start+(v.byteOffset||0)+(a.byteOffset||0),stride=v.byteStride||size*width;
  const output=[];
  for(let i=0;i<a.count;i++)for(let j=0;j<width;j++){
    const offset=start+i*stride+j*size;
    output.push(a.componentType===5126?g.bytes.readFloatLE(offset):size===2?g.bytes.readUInt16LE(offset):g.bytes.readUInt32LE(offset));
  }
  return output;
}
const source=glb('sources/hra-knee/VH_F_Knee_L.glb'),target=glb('assets/female-knee.glb');
const records=json('data/knee.json'),evidence=json('data/knee-evidence.json');
assert.equal(sha(source.bytes),'7cf9a73e1332ba674d92577b50ace274a774c3044d990463dc37338bc119125f');
assert.equal(sha(target.bytes),evidence.asset.sha256);
assert(source.doc.nodes.every(n=>!['matrix','translation','rotation','scale'].some(k=>k in n)));
assert(target.doc.nodes.every(n=>!['matrix','translation','rotation','scale'].some(k=>k in n)));
assert.equal(source.doc.nodes.filter(n=>n.mesh!==undefined).length,20);
assert.equal(target.doc.nodes.length,8);
let vertices=0,triangles=0,normals=0;
for(const r of records){
  const original=source.doc.nodes[r.sourceNodeIndex];
  assert.equal(original.name,r.sourceName);
  assert.deepEqual(original.extras,r.sourceMetadata);
  const derived=target.doc.nodes.find(n=>n.name===r.id);
  assert(derived);assert.equal(derived.extras.source_node,r.sourceName);assert.equal(derived.extras.tissue,r.tissue);
  const a=source.doc.meshes[original.mesh].primitives[0],b=target.doc.meshes[derived.mesh].primitives[0];
  for(const attribute of ['POSITION','NORMAL']){
    assert.deepEqual(values(target,b.attributes[attribute]),values(source,a.attributes[attribute]),`${r.id}: every ${attribute} component retained`);
  }
  assert.deepEqual(values(target,b.indices),values(source,a.indices),`${r.id}: every ordered source triangle retained`);
  vertices+=r.vertices;normals+=r.vertices;triangles+=r.triangles;
}
assert.equal(vertices,8662);assert.equal(triangles,16900);
const result={status:'passed',checked:'2026-10-20',assetSHA256:sha(target.bytes),sourceSHA256:sha(source.bytes),
  entries:records.length,verticesCompared:vertices,normalsCompared:normals,trianglesCompared:triangles,
  checks:['Exact upstream source hash','No source or derived node transforms','Every selected position and normal equals the source float value','Every ordered triangle index equals the source','Exact source node identities and original metadata','20 source mesh objects, 8 retained objects, 12 withheld annotations'],
  medicalApproval:false,browserTested:false};
fs.writeFileSync(path.join(dist,'data/knee-source-check.json'),JSON.stringify(result,null,2)+'\n');
console.log(JSON.stringify(result,null,2));
