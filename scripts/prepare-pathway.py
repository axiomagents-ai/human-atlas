"""Package unchanged research figures and coordinates from the audited scratch sources.

Usage: python scripts/prepare-pathway.py /absolute/retina-research
No image enhancement, interpolation of missing coordinates, or generated microscopy.
"""
import hashlib
import json
import pathlib
import shutil
import sys

root = pathlib.Path(__file__).resolve().parents[1]
src = pathlib.Path(sys.argv[1])
dist = root / 'dist'
(dist / 'assets/pathway').mkdir(parents=True, exist_ok=True)
records = [
    ('gr1.jpg', 'cowan-2020-figure1.jpg', 'cowan2020', 'https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7505495/supplementaryFiles', 'CC BY 4.0', 'Cowan et al. (2020), Cell 182, 1623–1640.e34, Figure 1. © The Authors.', 'Original JPEG from the Europe PMC supplementaryFiles archive. The app can frame panel H, adult retina only; the entire unmodified figure is also accessible. Labels and the 25 µm scale bar are retained. Other panels primarily describe organoids.'),
    ('rod-figure1.png', 'lewis-2025-figure1.png', 'lewis2025', 'https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs42003-025-07473-6/MediaObjects/42003_2025_7473_Fig1_HTML.png', 'CC BY 4.0', 'Lewis et al. (2025), Communications Biology 8, 63, Figure 1. © The Authors.', 'Original PNG. Viewport framing can show human panels b or c; complete figure also accessible. Panel a is mouse and must not be described as human. Original pseudocolour, arrows and scale bars are retained.'),
    ('rod-figure2.png', 'lewis-2025-figure2.png', 'lewis2025', 'https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs42003-025-07473-6/MediaObjects/42003_2025_7473_Fig2_HTML.png', 'CC BY 4.0', 'Lewis et al. (2025), Communications Biology 8, 63, Figure 2. © The Authors.', 'Complete, unchanged figure. Panel a is TEM; b is immunofluorescence; c is an author schematic, comparing mouse and human.'),
    ('6cmo.cif', '6cmo.cif', 'pdb6cmo', 'https://files.rcsb.org/download/6CMO.cif', 'CC0 1.0', 'Kang et al. (2018). PDB 6CMO; DOI 10.2210/pdb6CMO/pdb. Primary paper DOI 10.1038/s41586-018-0215-y.', 'Original mmCIF, entry revision 2.2, 2025-05-28. Full deposited model loaded. Six protein chains and a glycan; engineered mixed-species research complex. No retinal ligand is modelled. No missing atoms or residues are filled in.'),
]
assets=[]
for source, target, reference, url, licence, credit, use in records:
    file='assets/pathway/'+target
    shutil.copyfile(src/source,dist/file)
    b=(dist/file).read_bytes()
    assets.append(dict(file=file,source=reference,url=url,license=licence,credit=credit,use=use,bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),originalUnchanged=True,accessed='2026-10-20'))
for name in ['molstar.js','molstar.css','LICENSE']:
    file='vendor/molstar/'+name
    b=(dist/file).read_bytes()
    assets.append(dict(file=file,source='molstar',url='https://cdn.jsdelivr.net/npm/molstar@5.7.0/'+('build/viewer/'+name if name!='LICENSE' else name),license='MIT',credit='Mol* contributors',use='Vendored Mol* Viewer 5.7.0. Loaded only in the molecular stage.',bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),originalUnchanged=True,accessed='2026-10-20'))
(dist/'data/pathway-assets.json').write_text(json.dumps(assets,indent=2,ensure_ascii=False)+'\n')
shutil.copyfile(src/'6cmo-entry.json',dist/'sources/6cmo-entry.json')
evidence={
    'version':'0.2.0', 'accessed':'2026-10-20', 'reviewStatus':'draft', 'expertReviewer':None, 'expertReviewedAt':None,
    'microscopy':[
      {'source':'cowan2020','panel':'Figure 1H, adult retina (left)','modality':'Confocal fluorescence microscopy','markers':{'green':'Bassoon antibody, synaptic marker','white':'Hoechst, nuclear label'},'scaleBar':'25 µm, preserved in image','specimen':'Adult human donor retina. Exact donor and retinal location of this displayed panel are not identified in its caption. Do not infer donor identity or align it to the HRA eye.','limitation':'Web figure resolution, not a whole-slide dataset. Digital magnification does not reveal new biological detail.'},
      {'source':'lewis2025','panel':'Figure 1b (longitudinal), 1c (tangential)','modality':'Transmission electron microscopy','scaleBars':{'b':'1 µm','c':'5 µm'},'specimen':'Human mid-peripheral retina. Study TEM material came from two donors, aged 61 (male) and 73 (female), without recorded ocular pathology; panel-to-donor identity is not specified.','preparation':'Chemically fixed post-mortem tissue, resin embedding and heavy-metal contrast; 70 nm TEM sections. See original Methods for the complete protocol.','interpretation':'Yellow arrows and pseudocolours were added by the original authors. A proposed mechanical-support role for the accessory inner segment is a hypothesis, not a demonstrated function.'}
    ],
    'molecule':{'accession':'6CMO','method':'Single-particle cryo-EM','resolutionAngstrom':4.5,'revision':'2.2','revisionDate':'2025-05-28','modelledAtoms':11834,'modelledPolymerResidues':1516,'depositedPolymerResidues':1684,'missingPolymerResidues':168,'chainNaming':'UI names use author chain IDs. mmCIF label chain IDs are recorded separately.','chains':[
      {'label':'A','author':'R','name':'Rhodopsin–cytochrome b562 chimera','organisms':['Homo sapiens','Escherichia coli']},
      {'label':'B','author':'A','name':'Gi alpha-1','organisms':['Homo sapiens']},
      {'label':'C','author':'B','name':'G protein beta-1','organisms':['Rattus norvegicus']},
      {'label':'D','author':'G','name':'G protein gamma-2','organisms':['Bos taurus']},
      {'label':'E','author':'L','name':'Fab light chain','organisms':['synthetic construct']},
      {'label':'F','author':'H','name':'Fab heavy chain','organisms':['synthetic construct']}
    ],'limits':['The complex uses Gi, not a native rod rhodopsin–transducin assembly.','The deposited coordinates do not model retinal; the app must not display an invented retinal ligand.','Cartoon colours are a viewing convention. Coordinates are an experimental model, not a photograph or an animation of activation.','Overall resolution is not a claim of uniform accuracy at every atom. Missing residues remain missing.']},
    'sourceEvidence':[{'file':n,'sha256':hashlib.sha256((src/n).read_bytes()).hexdigest(),'url':u} for n,u in [
      ('cowan2020.xml','https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7505495/fullTextXML'),
      ('rod2025.xml','https://www.ebi.ac.uk/europepmc/webservices/rest/PMC11739419/fullTextXML'),
      ('uniprot-P08100.json','https://rest.uniprot.org/uniprotkb/P08100.json')
    ]],
    'transitionRule':'These are separate source views at related scales. They are not co-registered observations from one person, one specimen or one continuous scan.',
    'schematics':'Original editable SVG teaching maps in pathway-visuals.js. Shapes, colours, cell numbers and layer thicknesses are illustrative, not measured. The rod diagram includes an accessory inner segment informed by Lewis et al. (2025). All derived labels and diagrams await independent review.'
}
(dist/'data/pathway-evidence.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n')
sources=json.loads((dist/'data/sources.json').read_text())
new=[
 ('nhgri-mito','NHGRI · Mitochondria','https://www.genome.gov/genetics-glossary/Mitochondria','Genetics glossary · definition','Cross-checks the organelle explanation; no artwork reproduced.',None),
 ('nhgri-nucleus','NHGRI · Nucleus','https://www.genome.gov/genetics-glossary/Nucleus','Genetics glossary · definition','Cross-checks the organelle explanation; no artwork reproduced.',None),
 ('webvision','Webvision · University of Utah','https://webvision.med.utah.edu/book/part-i-foundations/simple-anatomy-of-the-retina/85/','Helga Kolb · Simple anatomy of the retina','Layer order and cell relationships; factual reference only. No Webvision artwork reproduced.',None),
 ('cowan2020','Cowan et al. · Human retina and organoids','https://doi.org/10.1016/j.cell.2020.08.013','Cell (2020) · Figure 1H and Figure 6','Adult donor retina is distinguished from organoid material. Original Figure 1 reproduced with attribution.','CC BY 4.0'),
 ('lewis2025','Lewis et al. · Human rod ultrastructure','https://doi.org/10.1038/s42003-025-07473-6','Communications Biology (2025) · Figures 1–2; Methods','Human accessory inner segment, mitochondria and microtubules; original figures reproduced with attribution.','CC BY 4.0'),
 ('uniprot-rho','UniProtKB · Human rhodopsin P08100','https://www.uniprot.org/uniprotkb/P08100/entry','Reviewed entry · Function and subcellular location','Cross-checks rhodopsin in rod outer-segment disc membranes and native transducin signalling.',None),
 ('pdb6cmo','RCSB PDB · 6CMO','https://www.rcsb.org/structure/6CMO','Entry revision 2.2 · 28 May 2025','Experimental coordinates, chain identities, species, resolution and missing residues.','Coordinates: CC0 1.0'),
 ('kang2018','Kang et al. · Rhodopsin–Gi structure','https://doi.org/10.1038/s41586-018-0215-y','Nature (2018) · Cryo-EM study','Primary study for the engineered rhodopsin–Gi research complex.',None),
 ('wwpdb-license','wwPDB · Data usage policy','https://www.wwpdb.org/about/usage-policies','PDB archive data','Confirms CC0 dedication for coordinate data; original authors credited.','CC0 1.0'),
 ('molstar','Mol* Viewer','https://molstar.org/docs/v5/plugin/instance/','Viewer integration · vendored version 5.7.0','Molecular visualisation of locally packaged mmCIF coordinates.','MIT')
]
for ident,title,url,section,use,license in new:
    sources=[s for s in sources if s['id']!=ident]
    sources.append(dict(id=ident,title=title,url=url,section=section,use=use,license=license,accessed='2026-10-20'))
(dist/'data/sources.json').write_text(json.dumps(sources,indent=2,ensure_ascii=False)+'\n')
print('Packaged',len(assets),'pathway assets with checksums and source evidence.')
