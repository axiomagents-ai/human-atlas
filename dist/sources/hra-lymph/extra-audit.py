from pathlib import Path
import json,struct,numpy as np,hashlib,urllib.request,urllib.parse,concurrent.futures
P=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();packets={}
for sex,c in [('female','F'),('male','M')]:
 raw=(P/f'NIH_{c}_Lymph_Node.glb').read_bytes();size=struct.unpack_from('<I',raw,12)[0];doc=json.loads(raw[20:20+size]);binary=raw[28+size:]
 def rd(i):
  a=doc['accessors'][i];v=doc['bufferViews'][a['bufferView']];dt=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4'}[a['componentType']]);w={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']];return np.ndarray((a['count'],w),dtype=dt,buffer=binary,offset=v.get('byteOffset',0)+a.get('byteOffset',0),strides=(v.get('byteStride',w*dt.itemsize),dt.itemsize)).copy()
 packets[sex]=[]
 for node in doc['nodes'][1:]:
  pr=doc['meshes'][node['mesh']]['primitives'][0];packets[sex].append((rd(pr['attributes']['POSITION']),rd(pr['attributes']['NORMAL']),rd(pr['indices']).astype('<u4').reshape(-1,3),node['extras']))
comparisons=[]
for i,(fp,fn,fi,ex) in enumerate(packets['female']):
 mp,mn,mi,_=packets['male'][i];rec={'node':i+1,'concept':ex['ontologyid'],'positionsEqual':bool(fp.shape==mp.shape and np.array_equal(fp,mp)),'normalsEqual':bool(fn.shape==mn.shape and np.array_equal(fn,mn)),'indicesEqual':bool(fi.shape==mi.shape and np.array_equal(fi,mi)),'femaleBounds':[fp.min(0).tolist(),fp.max(0).tolist()],'maleBounds':[mp.min(0).tolist(),mp.max(0).tolist()]}
 if fp.shape==mp.shape:
  rec['maxPositionDifference']=float(np.max(np.abs(fp-mp)));rec['positionDifferenceRange']=[(mp-fp).min(0).tolist(),(mp-fp).max(0).tolist()]
 # Exact oriented PN triangles in original coordinates, despite different vertex indexing.
 def tri_set(p,n,idx):
  return {min(b''.join((p[j].tobytes()+n[j].tobytes()) for j in np.roll(tri,k)) for k in range(3)) for tri in idx}
 rec['exactOrientedPNOverlapTrianglesOriginalCoordinates']=len(tri_set(fp,fn,fi)&tri_set(mp,mn,mi));comparisons.append(rec)
(P/'cross-reference-check.json').write_text(json.dumps(comparisons,indent=2))
(P/'ontology').mkdir(exist_ok=True)
def get(ex):
 curie=ex['ontologyid'];iri=ex['representation_of'];url='https://www.ebi.ac.uk/ols4/api/ontologies/uberon/terms?iri='+urllib.parse.quote(iri,safe='');raw=urllib.request.urlopen(url).read();(P/'ontology'/(curie.replace(':','_')+'.json')).write_bytes(raw);d=json.loads(raw);return {'curie':curie,'canonicalLookupIRI':iri,'url':url,'sha256':H(raw),'terms':[{'label':t['label'],'iri':t['iri'],'isObsolete':t['is_obsolete']} for t in d.get('_embedded',{}).get('terms',[])]}
terms=list(concurrent.futures.ThreadPoolExecutor().map(get,[x[3] for x in packets['female']]));(P/'ontology-check.json').write_text(json.dumps(terms,indent=2));print(json.dumps(terms,indent=2));print(json.dumps(comparisons,indent=2))
