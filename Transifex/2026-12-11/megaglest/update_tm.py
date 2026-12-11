import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
rows=json.loads((D/'tm-exact-proposal.json').read_text());reads=json.loads((D/'tm-exact-readback.json').read_text())
if len(rows)!=70 or len(reads)!=70:raise SystemExit('Expected 70 rows and readbacks')
for x,y in zip(rows,reads):
 if x['id']!=y['id'] or x['target_forms']!=y['readback']:raise SystemExit('Readback mismatch')
XML='{http://www.w3.org/XML/1998/namespace}lang'
def setseg(tu,lang,value):
 tuv=next((v for v in tu.findall('tuv') if v.get(XML,'').lower().startswith(lang)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:lang})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=value
def prop(tu,name,value):
 p=next((p for p in tu.findall('prop') if p.get('type')==name),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':name})
 p.text=value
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
