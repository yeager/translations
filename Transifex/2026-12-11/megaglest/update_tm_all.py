import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
files=['tm-exact','main-first-160','main-next-160','main-third-160','megapack-first-160','megapack-second-160','last-64','existing-review'];rows=[]
for base in files:
 p=json.loads((D/(base+'-proposal.json')).read_text());q=json.loads((D/(base+'-readback.json')).read_text())
 if len(p)!=len(q):raise SystemExit('Count mismatch: '+base)
 for x,y in zip(p,q):
  if x['id']!=y['id'] or x['target_forms']!=y['readback']:raise SystemExit('API readback mismatch '+x['id'])
 rows.extend(p)
if len(rows)!=1128:raise SystemExit(f'Expected 1128 unique rows, got {len(rows)}')
if len({x['id'] for x in rows})!=len(rows):raise SystemExit('Duplicate translation ids')
XML='{http://www.w3.org/XML/1998/namespace}lang'
def setseg(tu,l,v):
 tuv=next((v0 for v0 in tu.findall('tuv') if v0.get(XML,'').lower().startswith(l)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:l})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=v
def prop(tu,n,v):
 p=next((p for p in tu.findall('prop') if p.get('type')==n),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':n})
 p.text=v
def make(x):
 tu=ET.Element('tu',{'tuid':x['id']})
 for n,v in [('project','MegaGlest'),('resource',x['resource']),('key',x.get('key') or ''),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:prop(tu,n,v)
 setseg(tu,'en',x['source']);setseg(tu,'sv',x['target_forms']['other']);return tu
def verify(path):
 tree=ET.parse(path);b=tree.getroot().find('body');idx={u.get('tuid'):u for u in b.findall('tu')}
 for x in rows:
  tu=idx.get(x['id']);assert tu is not None
  def seg(l):
   t=next(t for t in tu.findall('tuv') if t.get(XML,'').lower().startswith(l));return ''.join(t.find('seg').itertext())
  assert (seg('en'),seg('sv'))==(x['source'],x['target_forms']['other'])
 return len(b.findall('tu'))
main=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(main);body=tree.getroot().find('body');idx={u.get('tuid'):u for u in body.findall('tu')};added=updated=0
for x in rows:
 tu=idx.get(x['id'])
 if tu is None:tu=make(x);body.append(tu);idx[x['id']]=tu;added+=1
 else:
  setseg(tu,'en',x['source']);setseg(tu,'sv',x['target_forms']['other']);prop(tu,'verification-status','reviewed-and-read-back');prop(tu,'verified-date','2026-12-11');prop(tu,'resource',x['resource']);updated+=1
tree.write(main,encoding='utf-8',xml_declaration=True)
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:b.append(make(x))
ded=TM/'sv-transifex-meglest-20261211.tmx';ET.ElementTree(root).write(ded,encoding='utf-8',xml_declaration=True)
print(json.dumps({'entries':len(rows),'global_added':added,'global_updated':updated,'dedicated':ded.name,'global_entries':verify(main),'dedicated_entries':verify(ded)},ensure_ascii=False))
