"""Import a bounded right shoulder/arm study, retaining every source triangle.

python scripts/prepare-shoulder.py /absolute/directory-containing-isa-zip
Only new shoulder assets/records are written. Earlier importers are not rerun.
"""
from pathlib import Path
from collections import defaultdict, Counter
import csv, hashlib, json, struct, sys, zipfile
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'dist'
VERSION = '0.10.0'
sha = lambda b: hashlib.sha256(b).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
source = Path(sys.argv[1]) / 'isa_BP3D_4.0_obj_99.zip'
assert sha(source.read_bytes()) == '40665852c49f218326590e204db91064a1ecfc3c6f8cbd7bbbcaac62c7cd409e'
archive = zipfile.ZipFile(source)
assert archive.testzip() is None
paths = {Path(n).stem:n for n in archive.namelist() if n.endswith('.obj')}
metadata = OUT / 'sources/bp3d-detail/isa_element_parts.txt'
assert sha(metadata.read_bytes()) == 'ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761'
isa, names = defaultdict(set), {}
for r in csv.DictReader(metadata.open(), delimiter='\t'):
    isa[r['concept id']].add(r['element file id'])
    names[r['concept id']] = r['name']

# Teaching groups are separate from source ontology classes and fascial anatomy.
# cid, exact name, group, parent muscle, summary, search aliases
definitions = [
 ('FMA34680','clavicular part of right deltoid','deltoid','Right deltoid','The anterior source-defined part of the deltoid. Three selections belong to one muscle.','anterior deltoid shoulder cap'),
 ('FMA34682','acromial part of right deltoid','deltoid','Right deltoid','The middle source-defined part of the deltoid. The deltoid helps lift the arm away from the body.','middle lateral deltoid abduction'),
 ('FMA34684','spinal part of right deltoid','deltoid','Right deltoid','The posterior source-defined part of the deltoid, named for the scapular spine.','posterior rear deltoid'),
 ('FMA32544','right supraspinatus','cuff','Right supraspinatus','A rotator-cuff muscle above the scapular spine. It contributes to arm abduction and shoulder stability.','rotator cuff SITS abduction'),
 ('FMA32547','right infraspinatus muscle','cuff','Right infraspinatus','A rotator-cuff muscle below the scapular spine. It contributes to lateral rotation of the arm.','rotator cuff SITS external rotation'),
 ('FMA13414','right subscapularis','cuff','Right subscapularis','A rotator-cuff muscle on the anterior scapula. It contributes to medial rotation of the arm.','rotator cuff SITS internal rotation'),
 ('FMA32553','right teres minor','cuff','Right teres minor','A rotator-cuff muscle that contributes to lateral rotation of the arm.','rotator cuff SITS external rotation'),
 ('FMA32551','right teres major','other','Right teres major','Helps extend, adduct and medially rotate the arm. Teres major is not one of the four rotator-cuff muscles.','internal rotation adduction extension'),
 ('FMA37684','short head of right biceps brachii','anterior','Right biceps brachii','One of two selected biceps brachii heads. The muscle contributes to elbow flexion and forearm supination.','short biceps head flexion supination'),
 ('FMA37686','long head of right biceps brachii','anterior','Right biceps brachii','The other selected biceps brachii head. Both heads belong to one named muscle, not two muscles.','long biceps head flexion supination'),
 ('FMA37665','right coracobrachialis','anterior','Right coracobrachialis','An anterior-arm muscle that contributes to flexion and adduction at the shoulder.','coracobrachialis flexion adduction'),
 ('FMA37668','right brachialis','anterior','Right brachialis','An elbow flexor lying deep to biceps brachii. Hide the biceps heads to inspect its source geometry.','deep elbow flexor brachialis'),
 ('FMA37695','medial head of right triceps brachii','posterior','Right triceps brachii','A deeper source-defined head of triceps brachii. The muscle contributes to elbow extension.','medial triceps head deep elbow extension'),
 ('FMA37697','lateral head of right triceps brachii','posterior','Right triceps brachii','One of the three selected heads of triceps brachii, on the posterior arm.','lateral triceps head elbow extension'),
 ('FMA37699','long head of right triceps brachii','posterior','Right triceps brachii','The triceps head arising from the scapula; it crosses the shoulder as well as the elbow.','long triceps head elbow extension'),
 ('FMA37705','right anconeus','posterior','Right anconeus','A small posterior elbow muscle that assists extension. Included as elbow context for the arm study.','anconeus elbow extensor'),
]
bones = json.loads((OUT / 'data/male-bones.json').read_text())
for cid in ['FMA13322','FMA13395','FMA23130','FMA23464','FMA23467']:
    r = next(r for r in bones if r['sourceConcept']==cid)
    definitions.append((cid,r['sourceName'],'bone',None,'Skeletal context from the same BodyParts3D reference. The complete supplied bone is retained.',r['overviewId']))

vessel_definitions = [
 ('FMA3953','right subclavian artery','artery',None,'Proximal arterial route into the axilla; continues as the axillary artery.','subclavian artery'),
 ('FMA22655','right axillary artery','artery',None,'Axillary arterial route, continuing distally as the brachial artery.','axillary artery'),
 ('FMA22691','right brachial artery','artery',None,'Main source-defined arterial route through the arm.','brachial artery'),
 ('FMA22696','right deep brachial artery','artery',None,'A brachial branch supplying posterior arm tissues.','deep brachial profunda brachii artery'),
 ('FMA22682','right anterior circumflex humeral artery','artery',None,'Arterial route around the anterior proximal humerus.','anterior circumflex humeral artery'),
 ('FMA22685','right posterior circumflex humeral artery','artery',None,'Posterior proximal-humeral route. Two source surface packets represent this single named artery.','posterior circumflex humeral artery PCHA'),
 ('FMA22678','right subscapular artery','artery',None,'A selected axillary branch with circumflex scapular and thoracodorsal routes.','subscapular artery'),
 ('FMA23180','right circumflex scapular artery','artery',None,'A subscapular branch around the scapular region.','circumflex scapular artery'),
 ('FMA66321','right thoracodorsal artery','artery',None,'Selected subscapular-system artery to the latissimus dorsi region.','thoracodorsal artery'),
 ('FMA10698','right suprascapular artery','artery',None,'Selected artery supplying the supraspinous and infraspinous region.','suprascapular artery'),
 ('FMA66563','trunk of right thoraco-acromial artery','artery',None,'Source-defined thoraco-acromial trunk. Its separately named branches are outside this selection.','thoracoacromial trunk thoraco-acromial artery'),
 ('FMA4755','right subclavian vein','vein',None,'Proximal continuation of axillary venous return.','subclavian vein'),
 ('FMA13330','right axillary vein','vein',None,'Major venous route through the axilla, continuing as the subclavian vein.','axillary vein'),
 ('FMA22935','right medial brachial vein','vein',None,'One source-named brachial vein; not a complete paired-brachial-vein representation.','medial brachial vein deep vein'),
 ('FMA13325','right cephalic vein','vein',None,'Superficial lateral upper-limb route, commonly draining to the axillary vein.','cephalic vein superficial lateral'),
 ('FMA22909','right basilic vein','vein',None,'Superficial medial route joining the deep venous system proximally.','basilic vein superficial medial'),
 ('FMA22964','right median cubital vein','vein',None,'Superficial connection between cephalic and basilic routes near the elbow.','median cubital antecubital vein superficial'),
 ('FMA23114','right subscapular vein','vein',None,'Source-named venous route in the subscapular region.','subscapular vein'),
 ('FMA71214','right thoracodorsal vein','vein',None,'Source-named venous route in the thoracodorsal region.','thoracodorsal vein'),
]
definitions.extend(vessel_definitions)
route_links = {
 'FMA3953':[('FMA22655','Continues as','continues_as')],
 'FMA22655':[('FMA22691','Continues as','continues_as')],
 'FMA22696':[('FMA22691','Usual branch of','usual_branch_of')],
 'FMA22682':[('FMA22655','Usual branch of','usual_branch_of')],
 'FMA22685':[('FMA22655','Usual branch of','usual_branch_of')],
 'FMA22678':[('FMA22655','Usual branch of','usual_branch_of'),('FMA23180','Selected branch','has_selected_branch'),('FMA66321','Selected branch','has_selected_branch')],
 'FMA23180':[('FMA22678','Usual branch of','usual_branch_of')],
 'FMA66321':[('FMA22678','Usual branch of','usual_branch_of')],
 'FMA66563':[('FMA22655','Usual branch of','usual_branch_of')],
 'FMA13330':[('FMA4755','Continues as','continues_as')],
 'FMA13325':[('FMA13330','Usual proximal drainage','usual_drains_to')],
 'FMA22964':[('FMA13325','Communicates with','communicates_with'),('FMA22909','Communicates with','communicates_with')],
}

retained = OUT / 'sources/bp3d-shoulder'
retained.mkdir(exist_ok=True)
records, geometry, used = [], [], set()
for cid, name, group, parent, summary, aliases in definitions:
    assert names[cid] == name, (cid,names.get(cid),name)
    fids = isa[cid]
    assert fids and fids<=paths.keys()
    assert len(fids)==(2 if cid=='FMA22685' else 1)
    kind = group if group in ['artery','vein','bone'] else 'muscle part' if group=='deltoid' else 'muscle head' if cid in ['FMA37684','FMA37686','FMA37695','FMA37697','FMA37699'] else 'muscle'
    cls = {'artery':'FMA50720','vein':'FMA50723','bone':'FMA5018','muscle part':'FMA10474','muscle head':'FMA85453','muscle':'FMA5022'}[kind]
    # Preserve catalogue segment/trunk classes rather than flattening them to artery.
    if cid in ['FMA22655','FMA22691']:cls='FMA3711'
    if cid=='FMA66563':cls='FMA30313'
    vertices,faces,source_files=[],[],[]
    for fid in sorted(fids):
        assert fid not in used;used.add(fid)
        assert fid in isa[cls], ('Source class mismatch',cid,cls)
        raw=archive.read(paths[fid]);assert '# File ID : '+fid in raw.decode()
        (retained/(fid+'.obj')).write_bytes(raw)
        vertex_start,triangle_start=len(vertices),len(faces)
        for line in raw.decode().splitlines():
            if line.startswith('v '):vertices.append([float(v) for v in line.split()[1:]])
            elif line.startswith('f '):
                values=line.split()[1:];assert len(values)==3
                faces.append([int(v.split('/')[0])-1+vertex_start for v in values])
        source_files.append(dict(fileId=fid,sha256=sha(raw),vertexStart=vertex_start,vertices=len(vertices)-vertex_start,triangleStart=triangle_start,triangles=len(faces)-triangle_start))
    v=np.asarray(vertices,dtype=np.float64);f=np.asarray(faces,dtype='<u4')
    assert v.shape[1]==3 and np.isfinite(v).all() and f.min()>=0 and f.max()<len(v)
    p=(v[:,[0,2,1]]*[.001,.001,-.001]).astype('<f4')
    refs=['bodyparts3d','bp3d-construction']+(['uams-upper-arteries','axillary-variation-2025'] if group=='artery' else ['uams-upper-veins','upper-vein-study'] if group=='vein' else [] if group=='bone' else ['uams-upper-limb','openstax-upper-limb'])+(['aaos-rotator-cuff'] if group in ['cuff','other'] else [])+(['triceps-anatomy'] if parent=='Right triceps brachii' else [])
    r=dict(id='shoulder-'+cid.lower(),name=name[0].upper()+name[1:],sourceName=name,sourceConcept=cid,sourceMeshes=sorted(fids),sourceFiles=source_files,sourceSHA256=source_files[0]['sha256'] if len(source_files)==1 else None,sourceClass=cls,sourceClassName=names[cls],group=group,kind=kind,parentMuscle=parent,side='right',reference='BodyParts3D male 4.0',summary=summary,synonyms=aliases.split(),sources=refs,representation='source-derived anatomical reconstruction',reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,contentVersion=VERSION,vertices=len(p),triangles=len(f),bounds=[p.min(axis=0).tolist(),p.max(axis=0).tolist()],positionSHA256=sha(p.tobytes()),indexSHA256=sha(f.tobytes()))
    if group=='bone':
        old=next(b for b in bones if b['sourceConcept']==cid)
        assert r['positionSHA256']==old['positionSHA256'] and r['indexSHA256']==old['indexSHA256']
        r.update(boneId=old['id'],overviewId=old['overviewId'])
    r['relatedParts']=['shoulder-'+c.lower() for c,_,g,par,_,_ in definitions if parent and par==parent and c!=cid]
    if group in ['artery','vein']:
        r['routeLinks']=[dict(target='shoulder-'+target.lower(),label=label,relationship=rel,sources=['uams-upper-arteries'] if group=='artery' else ['uams-upper-veins']) for target,label,rel in route_links.get(cid,[])]
        r['extentNote']='Complete supplied source geometry is retained. The regional camera framing does not cut vessels; use Fit all to inspect their entire extent.'
        if cid in ['FMA13325','FMA22909']:r['extentNote']='This complete superficial-vein source object extends beyond the upper arm. Use Fit all to inspect the supplied extent; no clipping or synthetic join is applied.'
        r['representationNote']='Surface reconstruction with teaching colours; no resolved lumen, valves, vessel-wall layers or blood-flow simulation.'
        r['routeNote']='Links describe usual named anatomical routes, not verified mesh joins or simulated flow. Branching and venous drainage vary between people.'
    records.append(r);geometry.append((r,p,f))
assert len(records)==40 and len({(r['positionSHA256'],r['indexSHA256']) for r in records})==40
baseline=json.loads((retained/'base-0.9-payloads.json').read_text())
for old in baseline['entries']:
    new=next(r for r in records if r['id']==old['id'])
    assert all(new[k]==value for k,value in old.items()), ('Prior payload changed',old['id'])

binary,views,accessors,nodes,meshes=bytearray(),[],[],[],[]
def accessor(a,component,kind,target,bounds=False):
    binary.extend(b'\0'*(-len(binary)%4)); offset=len(binary);binary.extend(a.tobytes())
    views.append(dict(buffer=0,byteOffset=offset,byteLength=a.nbytes,target=target))
    item=dict(bufferView=len(views)-1,componentType=component,count=len(a),type=kind)
    if bounds:item.update(min=a.min(axis=0).tolist(),max=a.max(axis=0).tolist())
    accessors.append(item);return len(accessors)-1
for r,p,f in geometry:
    normal=np.zeros(p.shape,dtype=np.float64);tri=p[f];face=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
    for k in range(3):np.add.at(normal,f[:,k],face)
    normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),1e-30)
    pos=accessor(p,5126,'VEC3',34962,True);nor=accessor(normal.astype('<f4'),5126,'VEC3',34962);idx=accessor(f.reshape(-1),5125,'SCALAR',34963)
    meshes.append(dict(name=r['id'],primitives=[dict(attributes=dict(POSITION=pos,NORMAL=nor),indices=idx,material=0)]))
    nodes.append(dict(name=r['id'],mesh=len(meshes)-1,extras=dict(structure_id=r['id'],tissue_group=r['group'],source_concept=r['sourceConcept'])))
doc=dict(asset=dict(version='2.0',generator='Human Atlas source-preserving shoulder importer '+VERSION),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=nodes,meshes=meshes,materials=[dict(pbrMetallicRoughness=dict(baseColorFactor=[.64,.30,.24,1],metallicFactor=0,roughnessFactor=.72),doubleSided=True)],buffers=[dict(byteLength=len(binary))],bufferViews=views,accessors=accessors)
header=json.dumps(doc,separators=(',',':')).encode();header+=b' '*(-len(header)%4)
payload=struct.pack('<III',0x46546c67,2,28+len(header)+len(binary))+struct.pack('<II',len(header),0x4e4f534a)+header+struct.pack('<II',len(binary),0x004e4942)+binary
assert len(payload)<25*1024*1024
(OUT/'assets/male-shoulder.glb').write_bytes(payload)
asset=dict(file='assets/male-shoulder.glb',sha256=sha(payload),bytes=len(payload),triangles=sum(r['triangles'] for r in records),objects=len(records),bounds=[np.min([r['bounds'][0] for r in records],axis=0).tolist(),np.max([r['bounds'][1] for r in records],axis=0).tolist()],source='bodyparts3d-4.0-isa')
write(OUT/'data/shoulder.json',records)
evidence=dict(version=VERSION,accessed='2026-10-20',reviewStatus='draft',expertReviewer=None,expertReviewedAt=None,medicalApproval=False,browserTested=False,asset=asset,reference='BodyParts3D 4.0 adult male; upstream 99% polygon-reduction IS-A release',license='CC BY 4.0',licenseURL='https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html',credit='BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International',legacyNotice='Original OBJ headers retain the older CC BY-SA 2.1 Japan notice. The current official licence, updated 27 February 2025, states CC BY 4.0.',inputs=[dict(file=source.name,url='https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/'+source.name,sha256=sha(source.read_bytes()),bytes=source.stat().st_size),dict(file='sources/bp3d-detail/isa_element_parts.txt',sha256=sha(metadata.read_bytes()))],counts=dict(Counter(r['group'] for r in records)),namedMuscles=len({r['parentMuscle'] for r in records if r['parentMuscle']}),identity='Exact singleton IS-A concept/name/file identities, with source classes checked independently: muscle organ FMA5022, muscle-organ zone FMA10474, muscle head FMA85453, bone organ FMA5018. Teaching groups do not change these identities.',transformations=['(x,y,z) millimetres becomes (x,z,-y)/1000 metres, matching the existing male skeleton.','Every original vertex and ordered triangle retained, with Float32 coordinates and recalculated shading normals.','New IDs, GLB packaging and teaching colours only. Whole-scene display recentering preserves relative positions.','No per-object displacement, mirroring, artificial attachment patches, new tendon segmentation, additional decimation, mechanics or motion.'],crossReference='All five context bones have byte-identical position/index payloads to the existing detailed male skeleton after the same conversion.',sourceContext='The construction paper describes an MRI foundation supplemented and edited with anatomical references. The model is a reconstruction, not a raw scan or universal normal anatomy.',claimSources=[dict(source='uams-upper-limb',location='Muscles of the Upper Limb table: deltoid, cuff muscles, teres major, biceps, brachialis, coracobrachialis, triceps and anconeus rows',scope='Short original action and group notes; no table, illustration or passage reproduced.'),dict(source='openstax-upper-limb',location='Anatomy and Physiology 2e §11.5: Muscles That Move the Humerus / Forearm; Figures 11.23–11.26',scope='Independent factual cross-check for muscle actions, biceps heads, brachialis depth and rotator-cuff membership; no art or prose reproduced.'),dict(source='aaos-rotator-cuff',location='Rotator Cuff Tears: Anatomy',scope='Four-muscle cuff and tendon context; no tears, treatment or diagnostic representation.'),dict(source='triceps-anatomy',location='Introduction; Structure and Function',scope='Three triceps heads, medial depth and the long-head shoulder crossing.'),dict(source='bp3d-construction',location='Construction process of BodyParts3D',scope='MRI foundation, reference-driven modelling and source interpretation.')],coverage=['16 muscle/part/head entries correspond to 11 named muscles; they are not 16 separate muscles or complete regional coverage.','Four cuff muscle objects are present. Tendon insertion footprints, entheses, capsule, labrum, bursae, cartilage and ligament geometry are not separately resolved.','Anconeus and complete radius/ulna objects provide elbow/forearm context. Fit all frames full supplied geometry. Study framing changes only the camera.','Deltoid parts and biceps/triceps heads remain separate selectable source objects with links to their sibling parts.','Pectoral-girdle stabilisers, pectoralis major, latissimus dorsi, forearm muscles, nerves, vessels, fascia and skin are outside this bounded packet.','One male source reference; no claim of female correspondence, anatomical universality, motion, contraction, force or muscle-specific functional isolation.','Independent anatomy/illustration and actual browser/Mac/iPad acceptance remain open.'])
evidence['identity']='Exact IS-A concept/name/file identities. Source classes are checked independently: muscle organ FMA5022, muscle-organ zone FMA10474, muscle head FMA85453, bone organ FMA5018, artery FMA50720, arterial segment FMA3711, arterial trunk FMA30313 and vein FMA50723. Axillary/brachial segments and the thoraco-acromial trunk retain their source classes. Teaching groups do not change source identities.'
evidence['vesselSelections']=dict(arteries=11,veins=8,sourceFiles=20,completeTree=False)
evidence['multiPacket']=dict(concept='FMA22685',name='right posterior circumflex humeral artery',files=['FJ2291','FJ2292'],selections=1,method='Both original surface packets retained under one source concept. Only index offsets are added for concatenation; no weld, bridge or synthetic join.',ranges='Each record sourceFiles entry records original checksum, vertex/triangle start and count.')
evidence['preservation']=dict(baseline='sources/bp3d-shoulder/base-0.9-payloads.json',sha256=sha((retained/'base-0.9-payloads.json').read_bytes()),priorEntries=21,priorVertices=36809,priorTriangles=55174,comparison='All prior position/index payloads, identities, classes, groups and muscle-family labels are unchanged.')
evidence['transformations'].append('Posterior circumflex humeral artery contains two separately retained source packets in one selection. Vertex/triangle order within each packet is unchanged; index offsets only.')
evidence['claimSources'].extend([
 dict(source='uams-upper-arteries',location='Arteries of the Upper Limb: subclavian, axillary, brachial, profunda brachii, circumflex humeral, subscapular, circumflex scapular, thoracodorsal, suprascapular and thoracoacromial rows',scope='Original short route/territory notes and usual branch/continuation links; no table or prose reproduced. Suprascapular artery has no direct subclavian link because the intermediate thyrocervical trunk is not selected.'),
 dict(source='uams-upper-veins',location='Selected Veins of the Upper Limb: axillary, subclavian, brachial, basilic, cephalic and median cubital rows',scope='Original short venous notes and selected continuation, drainage and communication links; no table or prose reproduced.'),
 dict(source='upper-vein-study',location='2019 PLoS ONE original cadaveric study: Results and Discussion',scope='Venous variability and the distinction from arterial branching. No donor-specific frequency, junction or source registration inferred.'),
 dict(source='axillary-variation-2025',location='2025 cadaveric case report: Abstract, case description and discussion',scope='Recent primary evidence for axillary branching variation; one case does not establish population frequency or validate this separate source reconstruction.')])
evidence['coverage']=[
 '40 selections: 16 muscle/part/head entries correspond to 11 named muscles, five bones, 11 selected arteries and eight selected veins. This is partial regional coverage, not 40 complete organs or a complete vessel tree.',
 'The posterior circumflex humeral artery has two source surface packets under one anatomical name. Both are retained without welding or a synthetic connecting surface.',
 'Right medial brachial vein is one source-named selection, not a complete paired-brachial-vein representation. Venous drainage and arterial branching vary; veins are not treated as a mirror of arteries.',
 'Vessel links describe usual named routes from references. They do not verify connected lumens, measured joins or blood-flow direction; median-cubital links describe communication only.',
 'Subclavian and superficial-vein objects retain their complete source extents. Cephalic and basilic objects extend beyond the upper arm. Regional framing changes only the camera; Focus and Fit all expose full supplied geometry.',
 'The selected packet omits other separately named arterial/venous branches, the thyrocervical trunk, collateral and forearm/hand networks. Omission from this module does not mean absence from the source catalogue.',
 'Four cuff muscle objects are present. Tendon insertion footprints, entheses, capsule, labrum, bursae, cartilage and ligament geometry are not separately resolved.',
 'Deltoid parts and biceps/triceps heads remain separate selections with sibling links. Wider pectoral/forearm muscles, nerves, fascia and skin remain outside this packet.',
 'Surface reconstructions and teaching colours do not resolve vessel lumen, valves, wall layers, blood flow, motion, contraction or muscle force.',
 'One male reconstructed reference. No female correspondence, anatomical universality, independent expert approval or browser/Mac/iPad acceptance is claimed.'
]
write(OUT/'data/shoulder-evidence.json',evidence)
print(json.dumps(dict(entries=len(records),muscleEntries=16,namedMuscles=evidence['namedMuscles'],bones=5,vertices=sum(r['vertices'] for r in records),triangles=asset['triangles'],bytes=len(payload))))
