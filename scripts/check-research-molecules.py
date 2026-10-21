"""Validate original experimental structures, constructs and explicit chain maps."""
from pathlib import Path
from collections import Counter
import hashlib,json,math,shlex
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'dist'
H=lambda b:hashlib.sha256(b).hexdigest();read=lambda p:json.loads(p.read_text())
catalogue=read(OUT/'data/molecular-catalogue.json');results=[]
pins={'5LE5':('e3f4fbd1ac6d9182a394bf857454d84dccc4cf3ae18852bb9fb3e5c832ca848a',52161,6225,6458,233,28),'3N0I':('7c8298c57b85e993b5d008972f0d7168c07dbd69c5363d218b39050be34105c8',4991,552,582,30,3)}
for entry in catalogue:
 evidence=read(OUT/entry['evidence']);asset=entry['asset'];raw=(OUT/asset['file']).read_bytes();pin,atom_count,modeled,deposited,missing,chain_count=pins[entry['entryId']]
 assert H(raw)==asset['sha256']==evidence['sha256']==pin and len(raw)==asset['bytes']==evidence['bytes']
 lines=raw.decode().splitlines()
 def rows(category):
  prefix=category+'.';start=next(i for i,line in enumerate(lines) if line.startswith(prefix));first=shlex.split(lines[start])
  if len(first)>1:
   result={};i=start
   while i<len(lines) and lines[i].startswith(prefix):
    vals=shlex.split(lines[i]);key=vals[0].removeprefix(prefix);i+=1
    if len(vals)>1:result[key]=' '.join(vals[1:])
    elif lines[i].startswith(';'):
     multi=[lines[i][1:]];i+=1
     while not lines[i].startswith(';'):multi.append(lines[i]);i+=1
     result[key]='\n'.join(multi);i+=1
    else:result[key]=' '.join(shlex.split(lines[i]));i+=1
   return [result]
  i=start;columns=[]
  while i<len(lines) and lines[i].startswith(prefix):columns.append(lines[i].strip().removeprefix(prefix));i+=1
  values=[]
  while i<len(lines) and lines[i].strip()!='#':
   if lines[i].startswith(';'):
    multi=[lines[i][1:]];i+=1
    while not lines[i].startswith(';'):multi.append(lines[i]);i+=1
    values.append('\n'.join(multi))
   else:values.extend(shlex.split(lines[i]))
   i+=1
  assert len(values)%len(columns)==0
  return [dict(zip(columns,values[i:i+len(columns)])) for i in range(0,len(values),len(columns))]
 atoms=rows('_atom_site');polymers=rows('_entity_poly');polyids={p['entity_id'] for p in polymers};sequence=rows('_entity_poly_seq');unobs=rows('_pdbx_unobs_or_zero_occ_residues');entities={e['id']:e for e in rows('_entity')}
 assert len(atoms)==atom_count==entry['coordinateRows']==evidence['coordinateRows']
 assert all(math.isfinite(float(a[k])) for a in atoms for k in ['Cartn_x','Cartn_y','Cartn_z'])
 protein=[a for a in atoms if a['label_entity_id'] in polyids];assert len(protein)==evidence['polymerCoordinateRows']
 chains=sorted({a['label_asym_id'] for a in protein});assert len(chains)==chain_count
 modeled_actual=sum(len({a['label_seq_id'] for a in protein if a['label_asym_id']==chain}) for chain in chains)
 entity_by_chain={a['label_asym_id']:a['label_entity_id'] for a in protein}
 sequence_counts=Counter(s['entity_id'] for s in sequence)
 deposited_actual=sum(sequence_counts[entity_by_chain[chain]] for chain in chains)
 assert modeled_actual==modeled==entry['modeledResidues']==evidence['modeledPolymerResidues']
 assert deposited_actual==deposited==entry['depositedResidues']==evidence['depositedPolymerResidues']
 assert len(unobs)==missing==deposited-modeled==entry['unmodeledResidues']
 for choice in entry['focuses']:
  aa=[a for a in atoms if a['label_asym_id']==choice['labelAsymId']];assert aa and {a['auth_asym_id'] for a in aa}=={choice['authAsymId']}
  assert {a['label_entity_id'] for a in aa}=={choice['entityId']}
  if choice['kind']=='protein chain':
   assert choice['label']==entities[choice['entityId']]['pdbx_description']+' · '+choice['labelAsymId']
   assert len({a['label_seq_id'] for a in aa})==choice['modeledResidues']
   assert sum(s['entity_id']==choice['entityId'] for s in sequence)==choice['depositedResidues']
   assert sum(u['label_asym_id']==choice['labelAsymId'] for u in unobs)==choice['unmodeledResidues']
 operator=rows('_pdbx_struct_oper_list');assert len(operator)==1
 for i in range(1,4):
  for j in range(1,4):assert float(operator[0][f'matrix[{i}][{j}]'])==(1 if i==j else 0)
  assert float(operator[0][f'vector[{i}]'])==0
 if entry['id']=='proteasome':
  source=rows('_entity_src_nat');assert {s['pdbx_cell_line'] for s in source}=={'HELA'}
  assert {s['pdbx_organism_scientific'] for s in source}=={'Homo sapiens'}
  assert len(polyids)==14;assert len(entry['focuses'])==28
  assert {a['label_comp_id'] for a in atoms if a['label_entity_id'] not in polyids}=={'CL','1PE','K','MG','HOH'}
  assert entry['focuses'][-2]['authAsymId']=='a' and entry['focuses'][-1]['authAsymId']=='b'
 else:
  assert len(polyids)==1 and len(entry['focuses'])==4
  branch=rows('_pdbx_entity_branch_list');assert [b['comp_id'] for b in branch]==['BGC','GAL','NGA','GAL','SIA','SIA']
  glycan=[a for a in atoms if a['label_asym_id']=='D'];assert len(glycan)==88 and len({a['auth_seq_id'] for a in glycan})==6
  assert all('polypeptide' in p['type'] for p in polymers),'No DNA polymer is deposited'
  gen=rows('_entity_src_gen');assert gen[0]['pdbx_host_org_scientific_name']=='Escherichia coli' and gen[0]['pdbx_host_org_strain']=='BL21(DE3)pLysS'
  diff=rows('_struct_ref_seq_dif');assert {d['details'] for d in diff}=={'expression tag'} and len(diff)==15
  assert ''.join([d['mon_id'][0] for d in diff[:5]])=='GAMGS'
 assert entry['medicalApproval'] is False and entry['browserTested'] is False
 results.append({'entry':entry['entryId'],'status':'passed','coordinateRows':atom_count,'proteinChains':chain_count,'modeledResidues':modeled,'depositedResidues':deposited,'unmodeledResidues':missing,'focusTargets':len(entry['focuses']),'sha256':pin})
report={'status':'passed','release':'0.13.0','entries':results,'medicalApproval':False,'browserTested':False,'limitations':['Original coordinate/source metadata and identity-assembly checks only. No Mol* rendering, browser/device or structural-biology acceptance.']}
(OUT/'data/molecular-source-check.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
