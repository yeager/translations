import json,xml.etree.ElementTree as ET
from pathlib import Path
D=Path(__file__).parent;TM=Path('/home/yeager/.codex/worktrees/swedish-tm-publish-20261210')
rows=json.loads((D/'existing-corrections-proposal.json').read_text());reads=json.loads((D/'existing-corrections-readback.json').read_text())
if len(rows)!=41 or len(reads)!=41:raise SystemExit('Expected 16 rows/readbacks')
for x,y in zip(rows,reads):
 if x['translation_id']!=y['id'] or x['target_forms']!=y['readback']:raise SystemExit('API readback mismatch')
XML='{http://www.w3.org/XML/1998/namespace}lang'
def forms(x):
 if x.get('pluralized'):
  return [('one',x['source_forms']['one'],x['target_forms']['one']),('other',x['source_forms']['other'],x['target_forms']['other'])]
 return [('other',x['source'],x['target_forms']['other'])]
def setseg(tu,l,v):
 tuv=next((v0 for v0 in tu.findall('tuv') if v0.get(XML,'').lower().startswith(l)),None)
 if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML:l})
 seg=tuv.find('seg')
 if seg is None:seg=ET.SubElement(tuv,'seg')
 seg.text=v
def put(tu,n,v):
 p=next((p for p in tu.findall('prop') if p.get('type')==n),None)
 if p is None:p=ET.SubElement(tu,'prop',{'type':n})
 p.text=v
def tu_for(x,form,source,target):
 suffix='' if not x.get('pluralized') else '#'+form
 tu=ET.Element('tu',{'tuid':x['translation_id']+suffix})
 for n,v in [('project','OpenCloud'),('resource',x['resource']),('key',x.get('key') or ''),('plural-form',form),('verification-status','reviewed-and-read-back'),('verified-date','2026-12-11')]:put(tu,n,v)
 setseg(tu,'en',source);setseg(tu,'sv',target);return tu
p=TM/'sv-transifex-reviewed.tmx';tree=ET.parse(p);body=tree.getroot().find('body');index={u.get('tuid'):u for u in body.findall('tu')};new=update=0
for x in rows:
 for form,source,target in forms(x):
  uid=x['translation_id']+('#'+form if x.get('pluralized') else '')
  u=index.get(uid)
  if u is None:u=tu_for(x,form,source,target);body.append(u);index[uid]=u;new+=1
  else:setseg(u,'en',source);setseg(u,'sv',target);put(u,'verification-status','reviewed-and-read-back');put(u,'verified-date','2026-12-11');put(u,'resource',x['resource']);update+=1
tree.write(p,encoding='utf-8',xml_declaration=True)
root=ET.Element('tmx',{'version':'1.4'});ET.SubElement(root,'header',{'creationtool':'yeager Transifex Review','creationtoolversion':'1.0','datatype':'PlainText','segtype':'sentence','adminlang':'sv','srclang':'en','o-tmf':'TMX'});b=ET.SubElement(root,'body')
for x in rows:
 for form,source,target in forms(x):b.append(tu_for(x,form,source,target))
q=TM/'sv-transifex-opencloud-existing-corrections-20261211.tmx';ET.ElementTree(root).write(q,encoding='utf-8',xml_declaration=True)
for path in (p,q):
 body=ET.parse(path).getroot().find('body');ix={u.get('tuid'):u for u in body.findall('tu')}
 for x in rows:
  for form,source,target in forms(x):
   uid=x['translation_id']+('#'+form if x.get('pluralized') else '');u=ix.get(uid);assert u is not None
   def seg(l):
    v=next(v for v in u.findall('tuv') if v.get(XML,'').lower().startswith(l));return ''.join(v.find('seg').itertext())
   assert (seg('en'),seg('sv'))==(source,target)
print(json.dumps({'source_rows':len(rows),'tm_entries':sum(len(forms(x)) for x in rows),'global_added':new,'global_updated':update,'dedicated':q.name},indent=2))
