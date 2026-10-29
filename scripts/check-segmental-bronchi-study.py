"""Local supplement XML, navigation and retained-catalogue checks; not browser QA."""
from pathlib import Path
from html.parser import HTMLParser
import xml.etree.ElementTree as ET,json,subprocess
R=Path(__file__).resolve().parents[1];A=R/'offline/app';D=R/'dist'
class Page(HTMLParser):
 def __init__(self):super().__init__();self.ids=[];self.links=[];self.imgs=[];self.details=0
 def handle_starttag(self,tag,attrs):
  a=dict(attrs)
  if 'id' in a:self.ids.append(a['id'])
  if tag=='a' and 'href' in a:self.links.append(a['href'])
  if tag=='img':self.imgs.append(a)
  if tag=='details':self.details+=1
p=Page();p.feed((A/'segmental-bronchi-study.html').read_text());assert len(set(p.ids))==len(p.ids);assert p.details==4
for link in p.links:
 if link.startswith('https://'):continue
 file,_,frag=link.partition('#')
 if not file:assert frag in p.ids;continue
 f=A/file
 if not f.exists():f=D/file
 assert f.is_file(),link
 if frag and file not in ['learn.html','review.html']:
  q=Page();q.feed(f.read_text());assert frag in q.ids,link
assert len(p.imgs)==3
for name in ['inventory','names','scales']:
 f=A/('segmental-bronchi-study-'+name+'.svg');root=ET.parse(f).getroot();assert root.attrib['viewBox']=='0 0 900 600';assert root.find('{http://www.w3.org/2000/svg}title') is not None;assert root.find('{http://www.w3.org/2000/svg}desc') is not None
 assert not any(k.endswith('href') for el in root.iter() for k in el.attrib)
assert 'segmental-bronchi-study.html' in (A/'offline-home.html').read_text();assert 'segmental-bronchi-study.html' in (A/'offline-segmental-bronchi.html').read_text()
print(json.dumps({'status':'passed','steps':6,'disclosures':4,'originalSVGs':3,'localLinks':sum(not x.startswith('https://') for x in p.links),'catalogueIntegrationCheckedSeparately':True,'browserTested':False,'medicalApproval':False}))
