"""Import a bounded shoulder-girdle joint study from the pinned Open3DModel upper limb.
Usage: python scripts/prepare-joints.py /directory-containing-upper-limb-glb.zip
Requires numpy and offline DracoPy 2.2.0. Source annotation overlays are withheld.
"""
from pathlib import Path
from collections import Counter
import hashlib,json,struct,sys,zipfile
from importlib.metadata import version
import numpy as np
import DracoPy
assert version('DracoPy')=='2.2.0'
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist';SRC=Path(sys.argv[1]);VERSION='0.12.0'
H=lambda b:hashlib.sha256(b).hexdigest()
W=lambda p,x:p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
archive=(SRC/'upper-limb-glb.zip').read_bytes();assert H(archive)=='6e42dce574f044fc7f2c4a608be213f6349d538d31d190db343f314ec7ca5368'
z=zipfile.ZipFile(SRC/'upper-limb-glb.zip');assert z.testzip()is None
source=z.read('upper-limb.glb');assert H(source)=='9a8b824935a399aef750c7b78bacdccfb54ae7104c3065147de0f37f69d82dfe'
n=struct.unpack_from('<I',source,12)[0];doc=json.loads(source[20:20+n]);start=28+n
assert not any(any(k in node for k in ['matrix','translation','rotation','scale'])for node in doc['nodes'])
source_nodes={node['name']:(i,node)for i,node in enumerate(doc['nodes'])if'mesh'in node};assert len(source_nodes)==532
# Exact node/name checks precede import; joint membership is editorial context.
# key, node, exact name, display name, group, regions, summary
D=[
 ('humerus',13,'Humerus.r','Humerus','bone',['gh'],'Complete supplied humerus; the regional camera does not shorten the bone.'),
 ('clavicle',433,'Clavicle.r','Clavicle','bone',['gh','ac','sc'],'Complete supplied clavicle, linking lateral and medial joint contexts.'),
 ('scapula',434,'Scapula.r','Scapula','bone',['gh','ac'],'Complete supplied scapula with glenoid, acromion and coracoid context.'),
 ('manubrium',504,'Manubrium of sternum','Manubrium','bone',['sc'],'Midline manubrium from the same source; no contralateral joint is added.'),
 ('first-rib',505,'Rib (1st).r','First rib · right','bone',['sc'],'Complete supplied right first rib; sternoclavicular regional context.'),
 ('gh-capsule',15,'Articular capsule of glenohumeral joint.r','Glenohumeral joint capsule','capsule',['gh'],'The continuous source capsule is kept intact; named ligament overlays are withheld.'),
 ('ac-capsule',436,'Acromioclavicular capsule.r','Acromioclavicular joint capsule','capsule',['ac'],'Source capsule around the acromioclavicular articulation.'),
 ('sc-capsule',447,'Sternoclavicular capsule.r','Sternoclavicular joint capsule · right','capsule',['sc'],'Supplied right-sided capsule; anterior and posterior ligament overlays are withheld.'),
 ('humeral-cartilage',27,'Art cart of humerus head\u200b.r','Humeral-head articular cartilage','cartilage',['gh'],'Source articular-cartilage surface covering the humeral head.'),
 ('glenoid-cartilage',453,'Articular cartilage of glenohumeral joint on scapula.r','Glenoid articular cartilage','cartilage',['gh'],'Source articular surface of the glenoid; distinct from its labral rim.'),
 ('ac-clavicular-cartilage',451,'Articular cartilage of acromioclavicular joint on clavicle.r','AC cartilage · clavicle side','cartilage',['ac'],'Clavicular-side source articular cartilage at the acromioclavicular joint.'),
 ('ac-scapular-cartilage',452,'Articular cartilage of acromioclavicular joint on scapula.r','AC cartilage · acromion side','cartilage',['ac'],'Acromial-side source articular cartilage at the acromioclavicular joint.'),
 ('sc-clavicular-cartilage',454,'Articular cartilage of sternoclavicular joint on clavicle.r','SC cartilage · clavicle side','cartilage',['sc'],'Source-labelled articular cartilage on the medial clavicle; tissue histology is not resolved.'),
 ('sc-manubrial-cartilage',540,'art cart of sternoclavicular joint on manubrium.r','SC cartilage · manubrium side','cartilage',['sc'],'Source-labelled right articular surface on the manubrium.'),
 ('first-costal-cartilage',543,'Costal cart of 1st.rib.r','First costal cartilage · right','cartilage',['sc'],'Costal cartilage provides regional context; it is not another articular-cartilage surface.'),
 ('glenoid-labrum',18,'Glenoid labrum.r','Glenoid labrum','labrum',['gh'],'Fibrocartilaginous rim around the glenoid; distinct from the articular surface.'),
 ('ac-disc',437,'Acromioclavicular disc.r','Acromioclavicular articular disc','disc',['ac'],'One source-defined articular-disc object, not a universal adult template.'),
 ('sc-disc',455,'Articular disc of steroclavicular joint.r','Sternoclavicular articular disc · right','disc',['sc'],'Source-defined disc of the right sternoclavicular joint.'),
 ('coracohumeral',17,'Coracohumeral ligament.r','Coracohumeral ligament','ligament',['gh'],'Separate supplied ligament surface in the superior shoulder-capsule region.'),
 ('coracoacromial',441,'Coraco-acromial ligament.r','Coracoacromial ligament','ligament',['gh','ac'],'Coracoid-to-acromion bridge above the humeral head; regional arch context.'),
 ('coracoclavicular',442,'Coracoclavicular ligament.r','Coracoclavicular ligament · continuous source object','ligament',['ac'],'Continuous source ligament; conoid and trapezoid annotations are not split into separate bodies.'),
 ('costoclavicular',443,'Costoclavicular ligament.r','Costoclavicular ligament · right','ligament',['sc'],'Supplied ligament between clavicular and first-rib/costal-cartilage regions.'),
 ('interclavicular',445,'Interclavicular ligament.r','Interclavicular ligament · supplied source portion','ligament',['sc'],'Only the supplied source portion is retained; no mirrored band is added.'),
 ('superior-transverse-scapular',448,'Superior transverse scapular ligament.r','Superior transverse scapular ligament','ligament',['girdle'],'Scapular-notch bridge, included as girdle context rather than another synovial joint.'),
 ('inferior-transverse-scapular',444,'Inferior transverse scapular ligament.r','Inferior transverse scapular ligament','ligament',['girdle'],'Separate source scapular ligament, included only in girdle context.'),
]
assert len(D)==25 and len({d[1]for d in D})==25
withheld_nodes={19:15,22:15,23:15,24:None,438:436,439:447,446:447,440:442,449:442}
retained=OUT/'sources/open3d-joints';retained.mkdir(exist_ok=True)
withheld=[]
for ni,parent in withheld_nodes.items():
 node=doc['nodes'][ni];pr=doc['meshes'][node['mesh']]['primitives'][0];mi=pr['material'];m=doc['materials'][mi]
 assert mi==6 and m['name']=='Overlays.001'and m['alphaMode']=='BLEND'
 withheld.append(dict(sourceNode=ni,sourceMesh=node['mesh'],sourceName=node['name'],sourceMaterial=mi,materialName=m['name'],alphaMode=m['alphaMode'],continuousParentSourceNode=parent,reason='Source-defined transparent annotation overlay; withheld from runtime geometry, counts and editable subset. Not an independent ligament body.'))
# All existing runtime assets remain byte-pinned at this release checkpoint.
baseline=retained/'baseline-0.11-assets.json'
for a in json.loads(baseline.read_text())['assets']:assert H((OUT/a['file']).read_bytes())==a['sha256']
upper=json.loads((OUT/'data/upper.json').read_text())
records=[];geometry=[];packets=[];original=['# Open3DModel selected shoulder-girdle joint geometry. CC BY-SA 4.0. See CREDIT.md.'];offset=0
pairs={'humeral-cartilage':'glenoid-cartilage','glenoid-cartilage':'humeral-cartilage','ac-clavicular-cartilage':'ac-scapular-cartilage','ac-scapular-cartilage':'ac-clavicular-cartilage','sc-clavicular-cartilage':'sc-manubrial-cartilage','sc-manubrial-cartilage':'sc-clavicular-cartilage'}
bones={'humeral-cartilage':'humerus','glenoid-cartilage':'scapula','ac-clavicular-cartilage':'clavicle','ac-scapular-cartilage':'scapula','sc-clavicular-cartilage':'clavicle','sc-manubrial-cartilage':'manubrium','first-costal-cartilage':'first-rib'}
for key,ni,name,label,group,regions,summary in D:
 node=doc['nodes'][ni];assert node['name']==name and source_nodes[name][0]==ni
 prs=doc['meshes'][node['mesh']]['primitives'];assert len(prs)==1;pr=prs[0];assert pr.get('mode',4)==4
 mi=pr['material'];material=doc['materials'][mi];assert mi!=6 and not material.get('name','').startswith('Overlay')and material.get('alphaMode','OPAQUE')=='OPAQUE'
 v=doc['bufferViews'][pr['extensions']['KHR_draco_mesh_compression']['bufferView']];raw=source[start+v.get('byteOffset',0):start+v.get('byteOffset',0)+v['byteLength']]
 mesh=DracoPy.decode(raw);p=np.asarray(mesh.points,dtype='<f4');normal=np.asarray(mesh.normals,dtype='<f4');f=np.asarray(mesh.faces,dtype='<u4')
 assert p.shape==normal.shape and p.shape[1]==3 and f.shape[1]==3 and np.isfinite(p).all()and np.isfinite(normal).all()and f.min()>=0 and f.max()<len(p)
 assert len(p)==doc['accessors'][pr['attributes']['POSITION']]['count']and len(f)*3==doc['accessors'][pr['indices']]['count']
 r=dict(id='joint-'+key,name=label,sourceName=name,sourceNode=ni,sourceMesh=node['mesh'],sourceMaterial=mi,sourceMaterialName=material['name'],sourceRole='source body surface; not a transparent annotation overlay',group=group,kind='costal cartilage'if key=='first-costal-cartilage'else'articular cartilage'if group=='cartilage'else'joint capsule'if group=='capsule'else'articular disc'if group=='disc'else'glenoid labrum'if group=='labrum'else group,regions=regions,side='midline'if key=='manubrium'else'right',reference='open3d-upper-limb',summary=summary,synonyms=[],sources=['open3d-joints-item','open3d-about','open3d-download','uams-upper-joints']+(['openstax-shoulder','gh-ligament-patterns-2026']if'gh'in regions else []),representation='remodelled anatomical teaching reconstruction',license='CC BY-SA 4.0',reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,contentVersion=VERSION,vertices=len(p),triangles=len(f),bounds=[p.min(axis=0).tolist(),p.max(axis=0).tolist()],positionSHA256=H(p.tobytes()),normalSHA256=H(normal.tobytes()),indexSHA256=H(f.tobytes()),extentNote='Complete supplied source geometry stays in place. Camera framing and hiding do not cut or move anatomy. Fit all includes full objects for the current joint; Girdle overview includes the entire selected packet.')
 if key in pairs:r['compareId']='joint-'+pairs[key]
 if key in bones:r['boneId']='joint-'+bones[key]
 if key in ['humerus','clavicle','scapula']:
  old=next(r for r in upper if r['sourceNode']==ni);assert old['sourceName']==name
  for field in ['positionSHA256','normalSHA256','indexSHA256']:assert r[field]==old[field]
  r['upperId']=old['id']
 if key=='sc-disc':r['labelNote']='Display spelling corrects source “steroclavicular”; the exact source name is retained.'
 if key=='coracoclavicular':r['labelNote']='Conoid and trapezoid regions are source annotation overlays on this continuous object. They are listed in the withheld audit, not imported as separate ligament bodies.'
 if key in ['gh-capsule','ac-capsule','sc-capsule']:r['labelNote']='The continuous capsule is retained. Named capsular-ligament annotations are withheld rather than represented as independent tissue bodies.'
 if key=='interclavicular':r['labelNote']='The source labels this object right-sided. Its supplied extent is retained without asserting a complete bilateral ligament.'
 if group in ['cartilage','labrum','disc']:r['representationNote']='Surface geometry does not resolve histologic layers, microscopic fibre organisation, measured cartilage thickness or patient-specific tissue composition. Teaching colours distinguish articular cartilage, costal cartilage, labrum and discs.'
 aliases={'gh-capsule':['glenohumeral','GH','shoulder capsule'],'ac-capsule':['acromioclavicular','AC'],'sc-capsule':['sternoclavicular','SC'],'glenoid-labrum':['labrum','socket rim'],'humeral-cartilage':['humeral head cartilage'],'sc-disc':['sternoclavicular disc','steroclavicular'],'superior-transverse-scapular':['suprascapular notch']};r['synonyms']=aliases.get(key,[])
 records.append(r);geometry.append((r,p,normal,f));(retained/(key+'.drc')).write_bytes(raw);packets.append(dict(id=r['id'],sourceName=name,sourceNode=ni,sourceMesh=node['mesh'],primitive=pr,sourceMaterial=mi,sourceMaterialName=material['name'],compressedFile=key+'.drc',sha256=H(raw)))
 original.append('o '+name);original.extend('v '+' '.join(format(x,'.9g')for x in row)for row in p);original.extend('f '+' '.join(str(int(i)+offset+1)for i in row)for row in f);offset+=len(p)
assert len({(r['positionSHA256'],r['indexSHA256'])for r in records})==25
obj=('\n'.join(original)+'\n').encode();(retained/'selected-source.obj').write_bytes(obj)
binary=bytearray();views=[];accessors=[];nodes=[];meshes=[]
def acc(a,component,kind,target,bounds=False):
 binary.extend(b'\0'*(-len(binary)%4));offset=len(binary);binary.extend(a.tobytes());views.append(dict(buffer=0,byteOffset=offset,byteLength=a.nbytes,target=target));x=dict(bufferView=len(views)-1,componentType=component,count=len(a),type=kind)
 if bounds:x.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
 accessors.append(x);return len(accessors)-1
for r,p,n,f in geometry:
 pa=acc(p,5126,'VEC3',34962,True);na=acc(n,5126,'VEC3',34962);ia=acc(f.reshape(-1),5125,'SCALAR',34963)
 meshes.append(dict(name=r['id'],primitives=[dict(attributes=dict(POSITION=pa,NORMAL=na),indices=ia,material=0)]));nodes.append(dict(name=r['id'],mesh=len(meshes)-1,extras=dict(structure_id=r['id'],tissue_group=r['group'],source_object=r['sourceName'],source_node=r['sourceNode'],joint_regions=r['regions'],anatomy_kind=r['kind'])))
gltf=dict(asset=dict(version='2.0',generator='Human Atlas source-preserving joint importer '+VERSION),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=[dict(pbrMetallicRoughness=dict(baseColorFactor=[.72,.65,.48,1],metallicFactor=0,roughnessFactor=.72),doubleSided=True)],buffers=[dict(byteLength=len(binary))],bufferViews=views,accessors=accessors)
j=json.dumps(gltf,separators=(',',':')).encode();j+=b' '*(-len(j)%4);payload=struct.pack('<III',0x46546c67,2,28+len(j)+len(binary))+struct.pack('<II',len(j),0x4e4f534a)+j+struct.pack('<II',len(binary),0x004e4942)+binary
assert len(payload)<25*1024*1024
(OUT/'assets/open3d-joints.glb').write_bytes(payload)
a=dict(file='assets/open3d-joints.glb',sha256=H(payload),bytes=len(payload),objects=len(records),triangles=sum(r['triangles']for r in records),bounds=[np.min([r['bounds'][0]for r in records],axis=0).tolist(),np.max([r['bounds'][1]for r in records],axis=0).tolist()],source='open3d-upper-limb')
W(OUT/'data/joints.json',records);W(retained/'source-primitives.json',packets);W(retained/'withheld-overlays.json',withheld);W(retained/'source-catalogue.json',dict(archiveSHA256=H(archive),glbSHA256=H(source),sourceObjects=list(source_nodes),selectedSourceObjects=[d[2]for d in D]))
e=dict(version=VERSION,accessed='2026-10-21',reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,medicalApproval=False,browserTested=False,asset=a,reference='Original-right Open3DModel upper-limb reference, with a midline manubrium. Same pinned source as upper.html; separate from BodyParts3D and other datasets.',source='Publisher joint page version July 2025; byte-pinned upper-limb web export retrieved 21 October 2026',license='CC BY-SA 4.0',licenseURL='https://creativecommons.org/licenses/by-sa/4.0/',credit='Open3D project; George J.R. Maat, Eungyeol Lee and Daniël Jansma (LUMC), with the wider Open3D upper-limb contributors.',inputs=[dict(file='upper-limb-glb.zip',url='https://caskanatomy.info/open3dmodelfiles/upper-limb/upper-limb-glb.zip',bytes=len(archive),sha256=H(archive)),dict(file='upper-limb.glb',bytes=len(source),sha256=H(source))],editableSubset=dict(file='sources/open3d-joints/selected-source.obj',bytes=len(obj),sha256=H(obj),license='CC BY-SA 4.0'),decoder='DracoPy 2.2.0 offline only',counts=dict(Counter(r['group']for r in records)),articularCartilageSurfaces=6,costalCartilageContext=1,sourceObjectCount=532,preservation=dict(baseline='sources/open3d-joints/baseline-0.11-assets.json',sha256=H(baseline.read_bytes()),priorAssets=12,sameSourceBonePayloads=3),withheld=dict(file='sources/open3d-joints/withheld-overlays.json',count=len(withheld),method='Exact original source material index 6, named Overlays.001 with alphaMode BLEND, plus provider construction explanation of named-region annotations. No mesh-proximity criterion is used to infer tissue identity.'),
 transformations=['Every decoded source Float32 position, normal and ordered triangle is retained in original glTF metre units and axes. Source parent and mesh nodes have no transforms.','Offline DracoPy decoding removes browser compression dependency. The web export inherits publisher quantization; it is not asserted equivalent to the higher-resolution OBJ. No further decimation.','Original source extents only: no reflection, rescaling, per-object movement, welding, simulated motion, cartilage-thickness reconstruction or invented attachment/ligament surface.','Source images, UVs, materials and GPL viewer code omitted. Plain teaching colours, editorial IDs, regional controls and corrected display spelling are added. Exact source names/material identities and compressed packets remain available.'],
 claimSources=[dict(source='open3d-joints-item',scope='Exact joint source, July 2025 page version and source-specific contributors; ligament parts initially hidden in provider view.'),dict(source='open3d-about',location='Joints; Ligaments; Parts of structures with separate names',scope='Continuous capsules/ligaments and transparent named-part overlays. Source-specific selection role audit, not self-issued medical acceptance.'),dict(source='uams-upper-joints',location='Shoulder, sternoclavicular, coracoacromial, coracoclavicular and transverse-scapular rows',scope='Short original joint/support context; capsular ligament and continuous-part distinctions. No table/art/prose reproduced.'),dict(source='openstax-shoulder',location='A&P 2e §9.6, Shoulder Joint / Figure 9.17',scope='Articular surface versus fibrocartilaginous labrum, capsule and regional relationships. No textbook art or prose reproduced.'),dict(source='gh-ligament-patterns-2026',location='González-Arnay et al., 26 May 2026, Abstract/Methods/Results',scope='Primary dissection evidence of varying glenohumeral ligament patterns and insertion relationships. No population frequency, source registration, clinical instruction or validation of this model inferred.')],
 limitations=['25 source selections: five bones, three capsules, six articular-cartilage surfaces, one costal-cartilage context object, one glenoid labrum, two discs and seven ligament objects. This is partial shoulder-girdle coverage, not a complete accepted joint.','Nine transparent named-part overlays are withheld: superior/middle/inferior glenohumeral, transverse humeral, acromioclavicular, anterior/posterior sternoclavicular, conoid and trapezoid annotations. Continuous source capsules/coracoclavicular ligament remain intact; withheld names are not counted as independent bodies.','Source material names classify editorial source roles, not histological tissue type. In particular, articular cartilage, costal cartilage, labrum and discs are not treated as identical tissue. Microscopic layers, fibre organisation, measured thickness and fluid space are not resolved.','Anatomy and ligament patterns vary. This reconstruction is not a universal adult template, raw donor segmentation, calibrated cartilage measurement or mechanical model.','Complete source bone/first-rib extents remain available through Fit all. The midline manubrium is retained; source right-labelled interclavicular geometry is not mirrored into a complete bilateral band.','Original-source surfaces can have seams and sparse web-export detail. No source gaps are patched, no solid capsule cavity or watertightness is inferred from display meshes, and no cut/exploded pose is invented.','No cuff muscle/tendon/bursa geometry or dynamic joint motion is supplied by this bounded packet. Earlier source-specific muscle and nerve studies remain separately navigable.','Source contributors have not approved Human Atlas. Independent anatomy/illustration and actual browser/Mac/iPad acceptance remain open.'])
W(OUT/'data/joints-evidence.json',e)
print(json.dumps(dict(entries=len(records),counts=e['counts'],withheld=len(withheld),vertices=sum(r['vertices']for r in records),triangles=a['triangles'],bytes=len(payload),sha256=a['sha256'])))
