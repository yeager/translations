import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
rows=json.loads((D/'web-contacts-review-proposal.json').read_text());reads=json.loads((D/'web-contacts-readback.json').read_text())
if len(rows)!=40 or len(reads)!=40:raise SystemExit('Expected 40 records/readbacks')
for x,y in zip(rows,reads):
 if x['translation_id']!=y['id'] or x['target_forms']!=y['readback']:raise SystemExit('API readback mismatch')
XML='{http://www.w3.org/XML/1998/namespace}lang'
def put(tu,n,v):
 p=next((p for p in tu.findall('prop') if p.get('type')==n),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':n})
 p.text=v
def segment(tu,lang,value):
 tuv=next((v for v in tu.findall('tuv') if v.get(XML,'').lower().startswith(lang)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:lang})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=value
def make(x):
 u=ET.Element('tu',{'tuid':x['translation_id']})
 for n,v in [('project','OpenCloud'),('resource','web-contacts'),('key',x.get('key') or ''),('plural-form','other'),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:put(u,n,v)
 segment(u,'en',x['source']);segment(u,'sv',x['target']);return u
p=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(p);body=tree.getroot().find('body');index={x.get('tuid'):x for x in body.findall('tu')};new=update=0
for x in rows:
 u=index.get(x['translation_id'])
 if u is None:u=make(x);body.append(u);index[x['translation_id']]=u;new+=1
 else:segment(u,'en',x['source']);segment(u,'sv',x['target']);put(u,'verification-status','reviewed-and-read-back');put(u,'verified-date','2026-12-11');put(u,'resource','web-contacts');update+=1
tree.write(p,encoding='utf-8',xml_declaration=True)
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:b.append(make(x))
q=TM/'sv-transifex-opencloud-web-contacts-20261211.tmx';ET.ElementTree(root).write(q,encoding='utf-8',xml_declaration=True)
for path in (p,q):
 ix={x.get('tuid'):x for x in ET.parse(path).getroot().findall('./body/tu')}
 for x in rows:
  u=ix[x['translation_id']]
  def get(l):
   v=next(v for v in u.findall('tuv') if v.get(XML,'').lower().startswith(l));return ''.join(v.find('seg').itertext())
  assert (get('en'),get('sv'))==(x['source'],x['target'])
print(json.dumps({'entries':len(rows),'global_added':new,'global_updated':update,'dedicated':q.name,'verified':len(rows)},indent=2))
