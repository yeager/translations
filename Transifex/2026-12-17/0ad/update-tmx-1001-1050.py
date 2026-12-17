import json, xml.etree.ElementTree as ET
from pathlib import Path
repo=Path('/home/yeager/.codex/worktrees/0ad-review/swedish-tm')
tmx=repo/'sv-transifex-0ad-review.tmx'
base=Path(__file__).parent
rows=json.loads((base/'current-rows.json').read_text())[1000:1050]
review=json.loads((base/'line-review-1001-1050.json').read_text())['rows']
by_id={x['translation_id']:x for x in review}
tree=ET.parse(tmx); root=tree.getroot(); body=root.find('body')
existing={tu.get('tuid'):tu for tu in body.findall('tu')}
ns='{http://www.w3.org/XML/1998/namespace}'
def prop(tu,name,value):
 el=next((x for x in tu.findall('prop') if x.get('type')==name),None)
 if el is None: el=ET.SubElement(tu,'prop',{'type':name})
 el.text=value
added=updated=0
for r in rows:
 src=(r.get('source') or {}).get('other'); tgt=(r.get('target') or {}).get('other')
 if not src or not tgt: continue
 tid=r['translation_id']; tu=existing.get(tid)
 if tu is None:
  tu=ET.SubElement(body,'tu',{'tuid':tid}); existing[tid]=tu; added+=1
  for lang,text in [('en',src),('sv',tgt)]:
   tuv=ET.SubElement(tu,'tuv',{ns+'lang':lang}); ET.SubElement(tuv,'seg').text=text
  prop(tu,'project','Transifex:0ad'); prop(tu,'component',r['resource'].rsplit(':',1)[-1])
 else:
  for lang,text in [('en',src),('sv',tgt)]:
   tuv=next((x for x in tu.findall('tuv') if x.get(ns+'lang')==lang),None)
   if tuv is None:
    tuv=ET.SubElement(tu,'tuv',{ns+'lang':lang}); ET.SubElement(tuv,'seg').text=text; updated+=1
   else:
    seg=tuv.find('seg')
    if seg is None: seg=ET.SubElement(tuv,'seg')
    if seg.text!=text: seg.text=text; updated+=1
 x=by_id[tid]
 prop(tu,'review-status','manually-reviewed'); prop(tu,'review-date','2026-12-17'); prop(tu,'review-comment',x['rationale'])
ET.indent(tree,space='  ')
tree.write(tmx,encoding='utf-8',xml_declaration=True)
ET.parse(tmx)
print(json.dumps({'tmx_file':str(tmx),'rows_synced':len(rows),'new_units':added,'translation_pairs_updated':updated,'total_units':len(existing)}))
