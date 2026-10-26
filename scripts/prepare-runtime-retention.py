"""Retain exact unused deployment duplicates and point to byte-identical shared files."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[1];D=R/'dist';A=R/'docs/source-archive/runtime-retention-v0.40';A.mkdir(parents=True,exist_ok=True)
H=lambda b:hashlib.sha256(b).hexdigest();J=lambda p:json.loads(p.read_text());W=lambda p,d:p.write_text(json.dumps(d,indent=2)+'\n')
base=A/'baseline-runtime.json'
if not base.exists():
 files=[p for p in D.rglob('*') if p.is_file()];W(base,{'release':'0.39.0','bytes':sum(p.stat().st_size for p in files),'files':[{'file':str(p.relative_to(D)),'bytes':p.stat().st_size,'sha256':H(p.read_bytes())} for p in sorted(files)]})
items=[('sources/bp3d-stomach/isa_element_parts.txt','sources/bp3d-detail/isa_element_parts.txt',1081344,'ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761'),('sources/bp3d-biliary/isa_element_parts.txt','sources/bp3d-detail/isa_element_parts.txt',1081344,'ff0df5b446ab3cf5e6f7edeff2ee6ec181bee18ec6e71c0e964c7d72681e8761'),('sources/hra-thymus/hra-tree.json','sources/thyroid-coverage/hra-tree.json',594715,'01365974785c6705e9d4681beb905f72572ab48abac33f7a0656bf22afa90fc2')]
entries=[]
for old,shared,size,sha in items:
 archive=A/'dist'/old;canonical=(D/shared).read_bytes();assert len(canonical)==size and H(canonical)==sha
 if (D/old).exists():
  raw=(D/old).read_bytes();assert raw==canonical;archive.parent.mkdir(parents=True,exist_ok=True)
  if archive.exists():assert archive.read_bytes()==raw
  else:archive.write_bytes(raw)
 else:assert archive.read_bytes()==canonical
 assert archive.read_bytes()==canonical;(D/old).unlink(missing_ok=True)
 entries.append({'originalRuntimeFile':old,'canonicalRuntimeFile':shared,'archiveFile':str(archive.relative_to(R)),'bytes':size,'sha256':sha,'byteIdentityVerified':True,'reason':'Unused deployment duplicate; exact source bytes remain in the repository and shared runtime collection.'})
report={'version':'0.40.0','date':'2026-10-26','scope':'Three unused metadata duplicates; no geometry, study media, attribution or editable downloads changed.','baselineRuntimeBytes':J(base)['bytes'],'grossDuplicateBytesRemoved':sum(x['bytes'] for x in entries),'entries':entries,'archiveManifest':'docs/source-archive/runtime-retention-v0.40/baseline-runtime.json','medicalApproval':False,'browserTested':False,'limitations':['The broader duplicate pool includes portable-audit dependencies and is outside this tranche.','This is a source retention and engineering change, not scientific/device/accessibility acceptance.']};W(D/'data/runtime-retention.json',report)
for module in ['stomach','biliary']:
 p=D/'data'/(module+'-evidence.json');e=J(p);x=next(x for x in entries if '/bp3d-'+module+'/' in x['originalRuntimeFile']);e['metadata'].update(runtimeFile=x['canonicalRuntimeFile'],archiveFile=x['archiveFile'],retentionRecord='data/runtime-retention.json',fileMeaning='Original source filename; runtimeFile gives its shared deployed location.');W(p,e)
print(json.dumps({'grossDuplicateBytesRemoved':report['grossDuplicateBytesRemoved'],'filesArchived':3}))
