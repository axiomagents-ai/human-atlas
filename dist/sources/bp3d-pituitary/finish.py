from pathlib import Path
import json,csv,hashlib,urllib.request
S=Path(__file__).parent;H=lambda b:hashlib.sha256(b).hexdigest();W=lambda n,d:(S/n).write_text(json.dumps(d,indent=2)+'\n')
queries=['pituitary','hypophys','adenohyp','neurohyp','pars distalis','pars nervosa','pars tuberalis','pars intermedia','infundibul']
tables={}
for n in ['isa_parts_list_e.txt','partof_parts_list_e.txt','isa_element_parts.txt','partof_element_parts.txt']:
 rows=list(csv.DictReader((S/n).open(),delimiter='\t'));tables[n]={q:[r for r in rows if q in str(r).lower()] for q in queries}
W('expanded-query.json',{'queries':queries,'tables':tables,'hypothalamusContext':'Separate hypothalamus and related arterial entries exist in BP3D metadata; they are outside this bounded gross pituitary import and do not establish supplied hypothalamic nuclei, axonal or portal connections.'})
for n,u in [('publisher-license.html','https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html'),('publisher-description.html','https://dbarchive.biosciencedbc.jp/en/bodyparts3d/desc.html')]:
 try:(S/n).write_bytes(urllib.request.urlopen(u,timeout=30).read())
 except Exception as e:print(n, str(e))
a=json.loads((S/'audit.json').read_text());e=a['entries'][0]
(S/'summary.md').write_text('''# Pituitary source audit · 23 October 2026

Use one gross male BodyParts3D4.0 gland surface: **FJ1796 / FMA13889 / BP4630**. Female source unavailable in this bounded packet. Both IS-A and PART-OF mappings name the same single element; do not duplicate it. The PART-OF representation ID BP6711 is a concept representation record, not a second mesh.

Pinned/current HRA ccf-releases b036a91aaf7234f462b1249d4a5f4fb0e982f412 has 2292 paths and no pituitary/hypophysis path. Four BP3D metadata tables each identify the same one gland. Full original IS-A99 scan inspected 2234 OBJ headers and matched only FJ1796. Expanded tissue/stalk naming search retained in expanded-query.json; no source-resolved anterior/posterior or pars-region object is supplied. This is a bounded coverage statement, not universal model absence. Separate hypothalamus metadata exists but is outside the proposed gland import.

609 source positions, 609 normals and 1164 ordered triangles. **46 source-index boundary edges**, zero nonmanifold edges, zero repeated-index/zero-area/duplicate-oriented-PN triangles. One object means no pairwise overlap comparison. Open boundaries require review; do not describe this source as a closed gland or functional volume. No repair, welding, decimation or smoothing recommended.

Keep all source vertices/normals and ordered triangles. Positions: (x,z,-y)/1000 via multiplication [0.001,0.001,-0.001], then Float32. Normals: (nx,nz,-ny), then Float32, no recomputation. Header volume and bounds are raw source metadata, not app measurements. Male constructed reference is not population norms, clinical anatomy or evidence of sex differences.

Current publisher licence is CC BY4.0; original OBJ header retains historic CC BY-SA2.1Japan unchanged. Retain both notices and explicit format/axis/material changes. FMA:13889 OLS reply matches Pituitary gland and is nonobsolete.

Teaching concepts should remain a separate original diagram: no segmented anterior/posterior tissue, stalk, hypothalamic nuclei, axons, portal vessels, cells or microscopic registration imported. No measured hormone dynamics. Scientific, histology/illustration and actual browser/device acceptance remain open.
''')
W('source-pins.json',{'date':'2026-10-23','files':[{'file':p.name,'sha256':H(p.read_bytes()),'bytes':p.stat().st_size} for p in S.iterdir() if p.is_file() and p.name not in ['source-pins.json','finish.py']]})
print({'source':{k:e[k] for k in ['file','sha256','bytes','positions','normals','triangles','sourceIndexBoundaryEdges','sourceIndexNonManifoldEdges']},'expandedCounts':{n:{q:len(v) for q,v in x.items() if v} for n,x in tables.items()}})
