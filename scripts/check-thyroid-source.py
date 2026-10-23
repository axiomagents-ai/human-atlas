"""Validate retained source-gap evidence and preserve every earlier runtime asset."""
from pathlib import Path
import json,hashlib,subprocess,sys
R=Path(__file__).resolve().parents[1];D=R/'dist';S=D/'sources/thyroid-coverage';H=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_text());e=read(D/'data/thyroid-evidence.json');a=read(S/'availability.json')
subprocess.run([sys.executable,str(S/'audit.py')],check=True,capture_output=True)
assert e['referenceCoverage']==a['referenceCoverage']=={'female':0,'male':0};assert e['assets']==[] and e['sourceMeshesImported']==0;assert read(D/'data/thyroid.json')==[]
assert a['hraTree']['paths']==2292 and a['bodyParts3D']['objHeadersInspected']==2234 and a['bodyParts3D']['thyroidGlandOrSubregionMatches']==0
assert read(S/'rescan-check.json')['archiveRescanned'] is True
b=(D/e['preservation']['baseline']).read_bytes();assert H(b)==e['preservation']['sha256'];assets=read(D/'data/assets.json');prior=json.loads(b)['assets'];assert len(prior)==35 and all(a in assets for a in prior)
for x in prior:assert H((D/x['file']).read_bytes())==x['sha256']
result={'status':'passed','release':'0.25.0','femaleSourceMeshes':0,'maleSourceMeshes':0,'runtimeGeometryImported':0,'hraPathsChecked':2292,'bp3dOBJHeadersAudited':2234,'priorGLBsPreserved':35,'originalArchiveRescanReceipt':True,'medicalApproval':False,'browserTested':False}
(D/'data/thyroid-source-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
