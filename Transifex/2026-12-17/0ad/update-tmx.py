"""Sync reviewed 0 A.D. strings and plural forms to swedish-tm's root TMX."""
import argparse
import json
import xml.etree.ElementTree as ET
from pathlib import Path

parser=argparse.ArgumentParser()
parser.add_argument('--tmx',type=Path,default=Path('tools/swedish-tm/sv-transifex-0ad-review.tmx'))
parser.add_argument('--through',type=int,required=True,help='Highest reviewed 1-based row')
args=parser.parse_args()
base=Path(__file__).parent
rows=json.loads((base/'current-rows.json').read_text())[:args.through]
review_by_row={}
for start in range(1,args.through+1,50):
 end=min(start+49,args.through)
 p=base/f'line-review-{start:04d}-{end:04d}.json'
 if p.exists():
  for x in json.loads(p.read_text()).get('rows',[]): review_by_row[x['row']]=x
plural_path=base/f'plural-review-0001-{args.through}.json'
if plural_path.exists():
 for x in json.loads(plural_path.read_text()).get('rows',[]): review_by_row.setdefault(x['row'],{}).update(x)
tree=ET.parse(args.tmx);root=tree.getroot();body=root.find('body')
existing={tu.get('tuid'):tu for tu in body.findall('tu')}
xml_ns='{http://www.w3.org/XML/1998/namespace}'
def prop(tu,name,value):
 el=next((x for x in tu.findall('prop') if x.get('type')==name),None)
 if el is None:el=ET.SubElement(tu,'prop',{'type':name})
 el.text=value
def upsert(tuid,source,target,resource,form=None,reason=''):
 global added,updated
 tu=existing.get(tuid)
 if tu is None:
  tu=ET.SubElement(body,'tu',{'tuid':tuid});existing[tuid]=tu;added+=1
  for lang,text in [('en',source),('sv',target)]:
   tuv=ET.SubElement(tu,'tuv',{xml_ns+'lang':lang});ET.SubElement(tuv,'seg').text=text
  prop(tu,'project','Transifex:0ad');prop(tu,'component',resource.rsplit(':',1)[-1])
 else:
  for lang,text in [('en',source),('sv',target)]:
   tuv=next((e for e in tu.findall('tuv') if e.get(xml_ns+'lang')==lang),None)
   if tuv is None:tuv=ET.SubElement(tu,'tuv',{xml_ns+'lang':lang});ET.SubElement(tuv,'seg').text=text;updated+=1
   else:
    seg=tuv.find('seg')
    if seg is None:seg=ET.SubElement(tuv,'seg')
    if seg.text!=text:seg.text=text;updated+=1
 prop(tu,'review-status','manually-reviewed');prop(tu,'review-date','2026-12-17')
 if form:prop(tu,'plural-form',form)
 if reason:prop(tu,'review-comment',reason)
added=updated=0
for rownum,r in enumerate(rows,1):
 src=r.get('source') or {};tgt=r.get('target') or {};tid=r.get('translation_id')
 if not tid:continue
 info=review_by_row.get(rownum,{})
 source_forms=info.get('source_forms') or src
 after_forms=info.get('after_forms') or tgt
 if len(source_forms)>1:
  for form in ('other','one'):
   if form not in source_forms or form not in after_forms:continue
   tuid=tid if form=='other' else tid+':plural:'+form
   reason=info.get('plural_review_rationale') or info.get('rationale') or 'Pluralformen granskade separat mot källtext.'
   upsert(tuid,source_forms[form],after_forms[form],r['resource'],form,reason+' Pluralform: '+form+'.')
 else:
  source=src.get('other','');target=tgt.get('other','')
  if source and target:upsert(tid,source,target,r['resource'],None,info.get('rationale','Befintlig översättning granskad rad för rad mot källtext.'))
ET.indent(tree,space='  ');tree.write(args.tmx,encoding='utf-8',xml_declaration=True);ET.parse(args.tmx)
print(json.dumps({'tmx_file':str(args.tmx),'rows_synced':len(rows),'new_units':added,'translation_pairs_updated':updated,'total_units':len(existing)}))
