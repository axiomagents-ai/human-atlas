"""Import a separate Open3DModel right upper-limb nerve study without altering geometry.
Usage: PYTHONPATH=/path/to/DracoPy-2.2.0 python scripts/prepare-upper.py /source-directory
The original publisher ZIP, primitive packets and all decoded payloads are pinned.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,struct,sys,zipfile
from importlib.metadata import version
import numpy as np
import DracoPy
assert version('DracoPy')=='2.2.0'
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1]);VERSION='0.11.0'
H=lambda b:hashlib.sha256(b).hexdigest()
W=lambda p,x:p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
archive=(SRC/'upper-limb-glb.zip').read_bytes()
assert H(archive)=='6e42dce574f044fc7f2c4a608be213f6349d538d31d190db343f314ec7ca5368'
z=zipfile.ZipFile(SRC/'upper-limb-glb.zip');assert z.testzip()is None
source=z.read('upper-limb.glb');assert H(source)=='9a8b824935a399aef750c7b78bacdccfb54ae7104c3065147de0f37f69d82dfe'
n=struct.unpack_from('<I',source,12)[0];doc=json.loads(source[20:20+n]);start=28+n
assert not any(any(k in node for k in ['matrix','translation','rotation','scale'])for node in doc['nodes'])
source_nodes={node['name']:(i,node)for i,node in enumerate(doc['nodes'])if'mesh'in node}
assert len(source_nodes)==532
# Stable IDs and teaching groups are editorial, not inferred ontology mappings.
# key, exact source name, display name, group, anatomical selection kind, short original note
D=[]
for level in ['C5','C6','C7','C8','T1']:
 D.append(('root-'+level.lower(),level+' root.r',level+' plexus root · source segment','plexus','plexus root','Source-labelled '+level+' root segment in the brachial plexus.'))
for name in ['Superior','Middle','Inferior']:
 D.append((name.lower()+'-trunk',name+' trunk of brachial plexus.r',name+' trunk','plexus','plexus trunk','One of the three named brachial-plexus trunks.'))
for name in ['Anterior','Posterior']:
 D.append((name.lower()+'-divisions',name+' divisions of brachial plexus.r',name+' divisions · source group','plexus','division group','One source object groups several '+name.lower()+' divisions; it is not one individual division.'))
for name in ['Lateral','Medial','Posterior']:
 D.append((name.lower()+'-cord',name+' cord of brachial plexus.r',name+' cord','plexus','plexus cord','Named plexus cord; compare its position with the axillary artery.'))
D += [
 ('axillary','Axillary nerve - superior lateral br cutaneous nerve.r','Axillary nerve · combined source object','nerve','nerve and branch','Axillary nerve and its superior lateral cutaneous continuation share one source object.'),
 ('musculocutaneous','Musculocutaneus nerve.r','Musculocutaneous nerve','nerve','nerve','Usually supplies the anterior-arm muscles; its cutaneous continuation is selected separately.'),
 ('median','Median nerve.r','Median nerve','nerve','nerve','Usually formed from contributions associated with the lateral and medial cords.'),
 ('radial','Radial nerve.r','Radial nerve','nerve','nerve','A major posterior-cord branch; its distal branches are outside this selection.'),
 ('ulnar','Ulnar nerve.r','Ulnar nerve','nerve','nerve','A major medial-cord branch continuing toward the forearm and hand.'),
 ('median-lateral-root','Lateral root of median nerve.r','Lateral root of median nerve','nerve','median-nerve root','Source-defined lateral contribution to the median nerve, not a spinal root.'),
 ('median-medial-root','Medial root of median nerve.r','Medial root of median nerve','nerve','median-nerve root','Source-defined medial contribution to the median nerve, not a spinal root.'),
 ('suprascapular','Suprascapular nerve.r','Suprascapular nerve','nerve','nerve','Selected shoulder-region branch associated with the superior trunk.'),
 ('dorsal-scapular','Dorsal scapular nerve.r','Dorsal scapular nerve','nerve','nerve','Selected scapular branch, usually associated with the C5 anterior ramus.'),
 ('long-thoracic','Long thoracic nerve.r','Long thoracic nerve','nerve','nerve','Selected thoracic-wall route; the full supplied source object is retained.'),
 ('upper-subscapular','Upper subscapular nerve.r','Upper subscapular nerve','nerve','nerve','Selected posterior-cord branch in the subscapular region.'),
 ('lower-subscapular','Lower subscapular nerve.r','Lower subscapular nerve','nerve','nerve','A separate named posterior-cord branch in the subscapular region.'),
 ('subclavian','Subclavian nerve.r','Nerve to subclavius','nerve','nerve','The source calls this the subclavian nerve; it is not a blood vessel.'),
 ('lateral-pectoral','Lateral pectoral nerve.r','Lateral pectoral nerve','nerve','nerve','Selected pectoral branch associated with the lateral cord.'),
 ('medial-pectoral','Medial pectoral nerve.r','Medial pectoral nerve','nerve','nerve','Selected pectoral branch associated with the medial cord.'),
 ('medial-brachial-cutaneous','Medial brachial cutaneous nerve.r','Medial brachial cutaneous nerve','nerve','cutaneous nerve','Source-named cutaneous route of the arm; no skin territory is drawn.'),
 ('medial-antebrachial-cutaneous','Medial antebrachial cutaneous nerve.r','Medial antebrachial cutaneous nerve','nerve','cutaneous nerve','Source-named cutaneous route extending into the forearm.'),
 ('lateral-antebrachial-cutaneous','Musculocutaneus nerve  - lateral antebrachial cutaneous nerve.r','Lateral antebrachial cutaneous nerve · source continuation','nerve','nerve continuation','Source-labelled continuation of musculocutaneous nerve; not another whole musculocutaneous nerve.'),
]
for key,name,label in [('clavicle','Clavicle.r','Clavicle'),('scapula','Scapula.r','Scapula'),('humerus','Humerus.r','Humerus'),('radius','Radius.r','Radius'),('ulna','Ulna.r','Ulna')]:
 D.append((key,name,label,'bone','bone','Complete supplied bone from this same separate teaching reference.'))
for key,name,label in [('deltoid','Deltoid muscle.r','Deltoid'),('pectoralis-major','Pectoralis major.r','Pectoralis major'),('pectoralis-minor','Pectoralis minor muscle.r','Pectoralis minor'),('coracobrachialis','Coracobrachialis muscle.r','Coracobrachialis'),('biceps-long','Long head of biceps brachii.r','Biceps brachii · long head'),('biceps-short','Short head of biceps brachii.r','Biceps brachii · short head'),('brachialis','Brachialis muscle.r','Brachialis')]:
 D.append((key,name,label,'muscle','muscle head'if key.startswith('biceps-')else'muscle','Selected source muscle context; no force or contraction is simulated.'))
for key,name,label,group in [('subclavian-artery','Subclavian artery.r','Subclavian artery','artery'),('axillary-artery','Axillary artery.r','Axillary artery','artery'),('brachial-artery','Brachial artery.r','Brachial artery','artery'),('axillary-vein','Axillary vein.r','Axillary vein','vein')]:
 D.append((key,name,label,group,group,'Selected same-reference vessel context; no blood flow is simulated.'))
assert len(D)==47 and len({d[1]for d in D})==47
# These are sourced usual anatomical relationships, not computed mesh junctions.
origins={
 'axillary':['posterior-cord'],'radial':['posterior-cord'],'ulnar':['medial-cord'],'musculocutaneous':['lateral-cord'],
 'median-lateral-root':['lateral-cord'],'median-medial-root':['medial-cord'],
 'suprascapular':['superior-trunk'],'subclavian':['superior-trunk'],'dorsal-scapular':['root-c5'],
 'long-thoracic':['root-c5','root-c6','root-c7'],'upper-subscapular':['posterior-cord'],'lower-subscapular':['posterior-cord'],
 'lateral-pectoral':['lateral-cord'],'medial-pectoral':['medial-cord'],
 'medial-brachial-cutaneous':['medial-cord'],'medial-antebrachial-cutaneous':['medial-cord'],
 'lateral-antebrachial-cutaneous':['musculocutaneous'],
}
contributions={'root-c5':['superior-trunk'],'root-c6':['superior-trunk'],'root-c7':['middle-trunk'],'root-c8':['inferior-trunk'],'root-t1':['inferior-trunk'],'anterior-divisions':['lateral-cord','medial-cord'],'posterior-divisions':['posterior-cord'],'median-lateral-root':['median'],'median-medial-root':['median']}
links={d[0]:[]for d in D}
def link(a,b,label,rel):links[a].append(dict(target='upper-'+b,label=label,relationship=rel,sources=['uams-upper-nerves']))
for child,parents in origins.items():
 for parent in parents:
  continuation=child=='lateral-antebrachial-cutaneous'
  link(child,parent,'Usual continuation of'if continuation else'Usual origin','usual_continuation'if continuation else'usual_origin')
  link(parent,child,'Selected continuation'if continuation else'Selected usual branch','selected_continuation'if continuation else'selected_branch')
for a,targets in contributions.items():
 for target in targets:link(a,target,'Usually contributes to','usual_contribution');link(target,a,'Usual contribution from','usual_contributor')
retained=OUT/'sources/open3d-upper';retained.mkdir(exist_ok=True)
records=[];geometries=[];packets=[];editable=['# Open3DModel upper-limb selected web geometry. CC BY-SA 4.0. See CREDIT.md.'];base=0
for key,name,label,group,kind,summary in D:
 ni,node=source_nodes[name];assert all(k not in node for k in ['matrix','translation','rotation','scale'])
 primitives=doc['meshes'][node['mesh']]['primitives'];assert len(primitives)==1
 primitive=primitives[0];assert primitive.get('mode',4)==4
 v=doc['bufferViews'][primitive['extensions']['KHR_draco_mesh_compression']['bufferView']]
 raw=source[start+v.get('byteOffset',0):start+v.get('byteOffset',0)+v['byteLength']]
 m=DracoPy.decode(raw);p=np.asarray(m.points,dtype='<f4');normal=np.asarray(m.normals,dtype='<f4');f=np.asarray(m.faces,dtype='<u4')
 assert p.shape==normal.shape and p.shape[1]==3 and f.shape[1]==3 and np.isfinite(p).all()and np.isfinite(normal).all()
 assert f.min()>=0 and f.max()<len(p)
 assert len(p)==doc['accessors'][primitive['attributes']['POSITION']]['count']and len(f)*3==doc['accessors'][primitive['indices']]['count']
 r=dict(id='upper-'+key,name=label,sourceName=name,sourceObject=name,sourceNode=ni,sourceMesh=node['mesh'],group=group,kind=kind,side='right',reference='open3d-upper-limb',summary=summary,
  sources=['open3d-upper-item','open3d-about','open3d-download']+(['uams-upper-nerves','brachial-variation-2025']if group in ['plexus','nerve']else []),synonyms=[],representation='remodelled anatomical teaching reconstruction',license='CC BY-SA 4.0',
  reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,contentVersion=VERSION,vertices=len(p),triangles=len(f),bounds=[p.min(axis=0).tolist(),p.max(axis=0).tolist()],positionSHA256=H(p.tobytes()),normalSHA256=H(normal.tobytes()),indexSHA256=H(f.tobytes()),routeLinks=links[key],
  extentNote='Complete supplied source object retained. Focus and Fit all show full extents; camera framing does not clip the mesh. This Open3DModel reference is separate from the BodyParts3D shoulder and whole-body models.')
 if group in ['plexus','nerve']:
  r['routeNote']='Links describe usual named anatomy. Branches can leave at several plexus levels; these links do not track individual axons, prove connected meshes or simulate conduction. Branching and communications vary.'
 if kind=='plexus root':r['labelNote']='A brachial-plexus root conventionally means an anterior ramus. The exact source label is retained; this selection is not an isolated ventral motor root of the spinal cord.'
 if kind=='division group':r['labelNote']='Several divisions are grouped in this one source object. No individual division is segmented or counted from this surface.'
 if key=='axillary':r['labelNote']='The source combines axillary nerve and a superior lateral brachial cutaneous branch in one mesh. They are not split or counted as separate complete nerves.'
 if key in ['musculocutaneous','lateral-antebrachial-cutaneous']:r['labelNote']='Display spelling corrects source “Musculocutaneus”. Exact source names and both separately supplied objects remain available.'
 if key=='subclavian':r['labelNote']='Display name “nerve to subclavius” corresponds to the exact source label “Subclavian nerve.r”.'
 if key.startswith('biceps-'):r['parentMuscle']='Biceps brachii';r['relatedParts']=['upper-biceps-short'if key=='biceps-long'else'upper-biceps-long']
 if key in ['median','radial','ulnar','medial-antebrachial-cutaneous','lateral-antebrachial-cutaneous']:r['extentNote']='This complete source object extends into the forearm or farther distally. Use Focus or Fit all for its full supplied extent. No hand skeleton, skin territory or synthetic distal branch is added.'
 aliases={'musculocutaneous':['musculocutaneus','MCN'],'median':['MN'],'radial':['RN'],'ulnar':['UN'],'axillary':['axillary nerve','AN'],'subclavian':['subclavian nerve','nerve to subclavius'],'lateral-antebrachial-cutaneous':['lateral cutaneous nerve of forearm'],'medial-antebrachial-cutaneous':['medial cutaneous nerve of forearm']}
 r['synonyms']=aliases.get(key,[])
 records.append(r);geometries.append((r,p,normal,f));(retained/(key+'.drc')).write_bytes(raw)
 packets.append(dict(id=r['id'],sourceName=name,sourceNode=ni,sourceMesh=node['mesh'],primitive=primitive,compressedFile=key+'.drc',sha256=H(raw)))
 editable.append('o '+name);editable.extend('v '+' '.join(format(x,'.9g')for x in point)for point in p);editable.extend('f '+' '.join(str(int(i)+base+1)for i in face)for face in f);base+=len(p)
assert len({(r['positionSHA256'],r['indexSHA256'])for r in records})==47
obj=('\n'.join(editable)+'\n').encode();(retained/'selected-source.obj').write_bytes(obj)
binary=bytearray();views=[];accessors=[];nodes=[];meshes=[]
def acc(a,component,kind,target,bounds=False):
 binary.extend(b'\0'*(-len(binary)%4));offset=len(binary);binary.extend(a.tobytes());views.append(dict(buffer=0,byteOffset=offset,byteLength=a.nbytes,target=target))
 x=dict(bufferView=len(views)-1,componentType=component,count=len(a),type=kind)
 if bounds:x.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
 accessors.append(x);return len(accessors)-1
for r,p,n,f in geometries:
 pa=acc(p,5126,'VEC3',34962,True);na=acc(n,5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963)
 meshes.append(dict(name=r['id'],primitives=[dict(attributes=dict(POSITION=pa,NORMAL=na),indices=ia,material=0)]));nodes.append(dict(name=r['id'],mesh=len(meshes)-1,extras=dict(structure_id=r['id'],tissue_group=r['group'],source_object=r['sourceName'],anatomy_kind=r['kind'])))
gltf=dict(asset=dict(version='2.0',generator='Human Atlas source-preserving upper-limb importer '+VERSION),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=[dict(pbrMetallicRoughness=dict(baseColorFactor=[.72,.65,.48,1],metallicFactor=0,roughnessFactor=.72),doubleSided=True)],buffers=[dict(byteLength=len(binary))],bufferViews=views,accessors=accessors)
j=json.dumps(gltf,separators=(',',':')).encode();j+=b' '*(-len(j)%4);payload=struct.pack('<III',0x46546c67,2,28+len(j)+len(binary))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(binary),0x004e4942)+binary
assert len(payload)<25*1024*1024
(OUT/'assets/open3d-upper.glb').write_bytes(payload)
a=dict(file='assets/open3d-upper.glb',sha256=H(payload),bytes=len(payload),objects=len(records),triangles=sum(r['triangles']for r in records),bounds=[np.min([r['bounds'][0]for r in records],axis=0).tolist(),np.max([r['bounds'][1]for r in records],axis=0).tolist()],source='open3d-upper-limb')
W(OUT/'data/upper.json',records);W(retained/'source-primitives.json',packets);W(retained/'source-catalogue.json',dict(archiveSHA256=H(archive),glbSHA256=H(source),sourceObjects=list(source_nodes),selectedSourceObjects=[d[1]for d in D]))
baseline=retained/'baseline-0.10-assets.json'
e=dict(version=VERSION,accessed='2026-10-21',reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,medicalApproval=False,browserTested=False,asset=a,reference='Separate original-right Open3DModel upper-limb teaching reconstruction; no registration or mirroring.',source='Publisher page version July 2025; byte-pinned web export downloaded 21 October 2026',license='CC BY-SA 4.0',licenseURL='https://creativecommons.org/licenses/by-sa/4.0/',credit='Open3D project; Jan Kooloos (RadboudUMC), Eungyeol Lee and Marco C. DeRuiter (LUMC), Denise M.J. Arnold (University of Toronto), and colleagues.',
 inputs=[dict(file='upper-limb-glb.zip',url='https://caskanatomy.info/open3dmodelfiles/upper-limb/upper-limb-glb.zip',bytes=len(archive),sha256=H(archive)),dict(file='upper-limb.glb',bytes=len(source),sha256=H(source))],editableSubset=dict(file='sources/open3d-upper/selected-source.obj',bytes=len(obj),sha256=H(obj),license='CC BY-SA 4.0'),sourceObjectCount=len(source_nodes),decoder='DracoPy 2.2.0 offline only',counts=dict(Counter(r['group']for r in records)),neuralSelections=31,plexusKinds=dict(Counter(r['kind']for r in records if r['group']=='plexus')),preservation=dict(baseline='sources/open3d-upper/baseline-0.10-assets.json',sha256=H(baseline.read_bytes()),scope='Earlier published 3D assets retain their byte hashes; earlier pages/records are preserved except navigation, release and review-status additions.'),
 transformations=['Every decoded source Float32 position, normal and ordered triangle is retained in the original glTF metre units and axes. All source parent and mesh nodes have no transforms.','Offline DracoPy decoding removes runtime compression dependency. The publisher web export inherits Draco quantization; no equivalence to the higher-resolution OBJ is claimed and no further decimation is applied.','Original right-sided objects only. No reflection, scale, per-object movement, registration, welding, new connecting surfaces or invented branches. Whole-scene display recentering retains all relative positions.','Source images, UVs, materials and GPL viewer code are omitted. Plain teaching colours, editorial IDs and corrected display spelling are added. Exact source names and compressed packets are retained.'],
 claimSources=[dict(source='open3d-upper-item',scope='Exact source identity, contributor attribution, July 2025 page version and to-be-reviewed item status.'),dict(source='open3d-download',scope='Public geometry download, CC BY-SA 4.0 and unilateral source/bilateral viewer-mirroring distinction.'),dict(source='uams-upper-nerves',location='Nerves of the Upper Limb: brachial plexus, C5–T1 anterior rami, named trunk/cord and selected branch rows',scope='Short original usual-origin/contribution notes and educational navigation. Axillary and radial nerves are separate posterior-cord branches; median-nerve roots are not spinal roots. No table/art/prose reproduced.'),dict(source='brachial-variation-2025',location='Bozhikova et al., BioMed Research International, 18 January 2025, Introduction/Methods/Results',scope='Primary dissection evidence that terminal branching and communicating branches vary. No population frequency, source registration, clinical instruction or validation of this model inferred.')],
 limitations=['47 source selections include 13 plexus objects and 18 nerve/root/branch/continuation objects, not 31 whole nerves. Two plural division objects are grouped surfaces, not two individual divisions.','Brachial-plexus roots conventionally mean anterior rami, not isolated motor roots. Lateral/medial roots of the median nerve are distal contributions, with separate source identities.','Axillary nerve and superior lateral cutaneous continuation share one source object. Musculocutaneous and its lateral antebrachial cutaneous continuation remain separate source objects, without a synthetic join.','This is partial upper-limb neural coverage. Distal radial branches, hand/digital networks, skin territories, microscopic fascicles/axons and conduction are not included. No separately named thoracodorsal nerve occurs in this pinned source catalogue; it is not fabricated.','Five complete bones, seven muscle/head entries (including two biceps heads) and four selected vessels are context from this same source frame. No hand skeleton or complete muscular, vascular or joint coverage is claimed.','Source paths, branch patterns and communications vary. Relationship buttons describe usual named anatomy and do not measure joins, resolve axons, simulate physiology or establish universal anatomy.','This separate teaching reconstruction is not registered onto BodyParts3D, HRA, BMFToolkit or the other Open3DModel region. No sex correspondence or raw donor segmentation is claimed.','Upstream contributors are source credits, not appointed Human Atlas reviewers. Independent medical/illustration and actual browser/Mac/iPad acceptance remain open.'])
e['views']={'plexus':'Close-up uses plexus bounds and hides the clavicle for visibility; selecting or restoring it reveals its complete source mesh.','branches':'Five major source nerve selections plus median roots and cords; other selected neural objects are hidden.','deep-arm':'Hides deltoid, pectoralis major/minor and both biceps heads; coracobrachialis and brachialis remain in place.','fullExtent':'Focus and Fit all preserve access to complete source geometry, including forearm continuations.'}
W(OUT/'data/upper-evidence.json',e)
print(json.dumps(dict(entries=len(records),counts=e['counts'],vertices=sum(r['vertices']for r in records),triangles=a['triangles'],bytes=len(payload),sha256=a['sha256'])))
