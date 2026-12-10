import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent; TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
rows=json.loads((D/'small-resources-review-proposal.json').read_text()); reads=json.loads((D/'small-resources-readback.json').read_text())
if len(rows)!=11 or len(reads)!=11:raise SystemExit('Expected 11 rows and readbacks')
for x,y in zip(rows,reads):
 if x['translation_id']!=y['id'] or x['target_forms']!=y['readback']:raise SystemExit('Readback mismatch')
XML='{http://www.w3.org/XML/1998/namespace}lang'
def setseg(tu,lang,value):
 tuv=next((v for v in tu.findall('tuv') if v.get(XML,'').lower().startswith(lang)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:lang})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=value
def put(tu,name,value):
 p=next((p for p in tu.findall('prop') if p.get('type')==name),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':name})
 p.text=value
def make(x):
 tu=ET.Element('tu',{'tuid':x['translation_id']})
 for n,v in [('project','OpenCloud'),('resource',x['resource']),('key',x.get('key') or ''),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:put(tu,n,v)
 setseg(tu,'en',x['source']);setseg(tu,'sv',x['target']);return tu
p=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(p);body=tree.getroot().find('body');index={x.get('tuid'):x for x in body.findall('tu')};new=update=0
for x in rows:
 tu=index.get(x['translation_id'])
 if tu is None:tu=make(x);body.append(tu);new+=1
 else:
  setseg(tu,'en',x['source']);setseg(tu,'sv',x['target']);put(tu,'verification-status','reviewed-and-read-back');put(tu,'verified-date','2026-12-11');put(tu,'resource',x['resource']);update+=1
tree.write(p,encoding='utf-8',xml_declaration=True)
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:b.append(make(x))
q=TM/'sv-transifex-opencloud-small-resources-20261211.tmx';ET.ElementTree(root).write(q,encoding='utf-8',xml_declaration=True)
for path in (p,q):
 t=ET.parse(path).getroot().find('body');ix={x.get('tuid'):x for x in t.findall('tu')}
 for x in rows:
  u=ix.get(x['translation_id']);assert u is not None
  def seg(l):
   v=next(v for v in u.findall('tuv') if v.get(XML,'').lower().startswith(l));return ''.join(v.find('seg').itertext())
  assert (seg('en'),seg('sv'))==(x['source'],x['target'])
print(json.dumps({'entries':len(rows),'global_added':new,'global_updated':update,'dedicated':q.name,'verified':11},indent=2))
