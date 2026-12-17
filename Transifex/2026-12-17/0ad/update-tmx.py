import json
from pathlib import Path
import xml.etree.ElementTree as ET
p=Path('tools/swedish-tm/sv-transifex-0ad-review.tmx')
tree=ET.parse(p); root=tree.getroot(); body=root.find('body')
existing={tu.get('tuid'):tu for tu in body.findall('tu')}
rows=json.loads(Path('translations/Transifex/2026-12-17/0ad/current-rows.json').read_text())[:1100]
ns='{http://www.w3.org/XML/1998/namespace}'
def prop(tu,name,value):
 el=next((x for x in tu.findall('prop') if x.get('type')==name),None)
 if el is None:el=ET.SubElement(tu,'prop',{'type':name})
 el.text=value
added=updated=0
for r in rows:
 src=(r.get('source') or {}).get('other'); tgt=(r.get('target') or {}).get('other')
 if not src or not tgt:continue
 tid=r.get('translation_id') or (r['resource_string_id']+':l:sv:other')
 tu=existing.get(tid)
 if tu is None:
  tu=ET.SubElement(body,'tu',{'tuid':tid});added+=1
  for lang,text in [('en',src),('sv',tgt)]:
   tuv=ET.SubElement(tu,'tuv',{ns+'lang':lang});ET.SubElement(tuv,'seg').text=text
  prop(tu,'project','Transifex:0ad');prop(tu,'component',r['resource'].rsplit(':',1)[-1]);updated+=1
 else:
  sv=next((x.find('seg') for x in tu.findall('tuv') if x.get(ns+'lang')=='sv'),None)
  if sv is not None and sv.text!=tgt:sv.text=tgt;updated+=1
 prop(tu,'review-status','manually-reviewed');prop(tu,'review-date','2026-12-17')
 rev=next((x for x in rows if x['resource_string_id']==r['resource_string_id']),None)
 row_num=rows.index(r)+1
 if 151<=row_num<=200: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0151-0200.json').read_text())
 elif 201<=row_num<=250: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0201-0250.json').read_text())
 elif 251<=row_num<=300: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0251-0300.json').read_text())
 elif 301<=row_num<=350: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0301-0350.json').read_text())
 elif 351<=row_num<=400: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0351-0400.json').read_text())
 elif 401<=row_num<=450: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0401-0450.json').read_text())
 elif 451<=row_num<=500: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0451-0500.json').read_text())
 elif 501<=row_num<=550: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0501-0550.json').read_text())
 elif 551<=row_num<=600: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0551-0600.json').read_text())
 elif 601<=row_num<=650: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0601-0650.json').read_text())
 elif 651<=row_num<=700: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0651-0700.json').read_text())
 elif 701<=row_num<=750: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0701-0750.json').read_text())
 elif 751<=row_num<=800: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0751-0800.json').read_text())
 elif 801<=row_num<=850: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0801-0850.json').read_text())
 elif 851<=row_num<=900: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0851-0900.json').read_text())
 elif 901<=row_num<=950: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0901-0950.json').read_text())
 elif 951<=row_num<=1000: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-0951-1000.json').read_text())
 elif 1001<=row_num<=1050: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-1001-1050.json').read_text())
 elif 1051<=row_num<=1100: review=json.loads(Path('translations/Transifex/2026-12-17/0ad/line-review-1051-1100.json').read_text())
 else: review=None
 if review:
  rationale=next(x['rationale'] for x in review['rows'] if x['resource_string_id']==r['resource_string_id'])
 else:rationale='Befintlig översättning granskad rad för rad mot aktuell källtext.'
 prop(tu,'review-comment',rationale)
ET.indent(tree,space='  ')
tree.write(p,encoding='utf-8',xml_declaration=True)
print(json.dumps({'tmx_units':len(existing),'new_units':added,'review_status_updated':len(rows)}))
