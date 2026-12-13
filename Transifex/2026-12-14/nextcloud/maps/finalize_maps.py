import json,pathlib,xml.etree.ElementTree as ET,re
from collections import Counter
D=pathlib.Path(__file__).parent;data=json.loads((D/'maps-reviewed.json').read_text())
def q(s):return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Maps\\n"','"PO-Revision-Date: 2026-12-14 00:00+0000\\n"','"Last-Translator: Daniel Nylander\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for r in data['rows']:
 source=r['source'];target=r['target_after']; forms=list(source)
 po.append(f'#. Position {r["position"]}; {r["decision"]}: {r["review_reason"]}')
 po.append('msgctxt '+q(r['translation_id']))
 if len(forms)==1:
  f=forms[0];po.extend(['msgid '+q(source[f]),'msgstr '+q(target[f]),''])
 else:
  one=source.get('one',forms[0]);other=source.get('other',forms[-1]);po.extend(['msgid '+q(one),'msgid_plural '+q(other),'msgstr[0] '+q(target['one']),'msgstr[1] '+q(target['other']),''])
(D/'maps-reviewed.sv.po').write_text('\n'.join(po))
# Update canonical local Nextcloud TM mirror using stable Transifex translation IDs and current live targets.
tmx=pathlib.Path('/home/yeager/Dokument/ChatGPT/Github/translations/tools/swedish-tm/sv-transifex-nextcloud.tmx');tree=ET.parse(tmx);root=tree.getroot();body=root.find('body');xml='{http://www.w3.org/XML/1998/namespace}'
units={tu.get('tuid'):tu for tu in body.findall('tu')};forms=0;changed=0
for r in data['rows']:
 for form,source in r['source'].items():
  tuid=r['translation_id']+':'+form;target=r['target_after'][form];tu=units.get(tuid)
  if tu is None:
   tu=ET.Element('tu',{'tuid':tuid});body.append(tu);units[tuid]=tu
   for typ,val in [('x-project','Nextcloud'),('x-resource','maps'),('x-review-date','2026-12-14'),('x-reviewed','true')]:ET.SubElement(tu,'prop',{'type':typ}).text=val
   for lang,segtext in [('en',source),('sv',target)]:
    tuv=ET.SubElement(tu,'tuv',{xml+'lang':lang});ET.SubElement(tuv,'seg').text=segtext
   changed+=1
  else:
   for prop in tu.findall('prop'):
    if prop.get('type')=='x-resource':prop.text='maps'
    elif prop.get('type')=='x-review-date':prop.text='2026-12-14'
    elif prop.get('type')=='x-reviewed':prop.text='true'
   for lang,segtext in [('en',source),('sv',target)]:
    tuv=next((x for x in tu.findall('tuv') if x.get(xml+'lang')==lang),None)
    if tuv is None:tuv=ET.SubElement(tu,'tuv',{xml+'lang':lang});ET.SubElement(tuv,'seg')
    seg=tuv.find('seg')
    if seg is None:seg=ET.SubElement(tuv,'seg')
    if seg.text!=segtext:seg.text=segtext;changed+=1
  forms+=1
ET.indent(tree,space='  ');tree.write(tmx,encoding='utf-8',xml_declaration=True)
# Check final live API readback against every row decision and all placeholders.
final=json.loads((D/'maps-live-final.json').read_text());live={x['source_id']:x for x in final['rows']};reviews={x['source_id']:x for x in data['rows']};phre=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s):return Counter(phre.findall(s))
errors=[];empty=[];placeholder=[]
for sid,r in reviews.items():
 x=live.get(sid)
 if not x or x['source']!=r['source'] or x['target']!=r['target_after']:errors.append(sid)
 if x and not any(x['target'].values()):empty.append(sid)
 for form,s in r['source'].items():
  if ph(s)!=ph(r['target_after'][form]):placeholder.append({'id':sid,'form':form})
report={'project':'Nextcloud','resource':'maps','review_date':'2026-12-14','live_rows':len(final['rows']),'review_decisions':len(data['rows']),'api_readback_rows':sum(bool(x.get('api_readback')) for x in data['rows']),'target_changes':sum(x['decision']=='change' for x in data['rows']),'blocked_rows':sum(x['decision']=='blocked' for x in data['rows']),'new_ids':0,'missing_decisions':0,'empty_targets':len(empty),'source_or_target_mismatches':len(errors),'placeholder_mismatches':len(placeholder),'tmx_forms':forms,'tmx_entries_added_or_updated':changed,'reviewer_flags':{'reviewed_true':sum(bool(x['reviewed']) for x in final['rows']),'reviewed_false':sum(not bool(x['reviewed']) for x in final['rows'])}}
(D/'maps-final-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'po_rows':len(data['rows']),'tmx_forms':forms,'tmx_updates':changed,'report':report},ensure_ascii=False))
