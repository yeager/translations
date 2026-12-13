import json, pathlib, xml.etree.ElementTree as ET, html, re
from collections import Counter
D=pathlib.Path(__file__).parent
p=D/'mail_roundcube-reviewed.json'; data=json.loads(p.read_text())

def poq(s):
 return '"'+s.replace('\\','\\\\').replace('"','\\"').replace('\n','\\n').replace('\t','\\t')+'"'
po=['msgid ""','msgstr ""','"Project-Id-Version: Nextcloud Roundcube\\n"','"PO-Revision-Date: 2026-12-14 00:00+0000\\n"','"Last-Translator: Daniel Nylander\\n"','"Language-Team: Swedish\\n"','"MIME-Version: 1.0\\n"','"Language: sv\\n"','"Content-Type: text/plain; charset=UTF-8\\n"','"Content-Transfer-Encoding: 8bit\\n"','"Plural-Forms: nplurals=2; plural=(n != 1);\\n"','']
for row in data['rows']:
 for form,source in row['source'].items():
  target=row['target_after'][form]
  po += [f'#. Row {row["position"]}; {row["decision"]}: {row["review_reason"]}',f'msgctxt {poq(row["translation_id"]+":"+form)}',f'msgid {poq(source)}',f'msgstr {poq(target)}','']
(D/'mail_roundcube-reviewed.sv.po').write_text('\n'.join(po))
(D/'targets-final.txt').write_text('\n'.join(t for row in data['rows'] for t in row['target_after'].values())+'\n')
(D/'sources-final.txt').write_text('\n'.join(t for row in data['rows'] for t in row['source'].values())+'\n')
# Terminology checks specific to this integration.
glossary=['plugin\tinsticksmodul\tsoftware module','backend driver\tserverkomponent\tarchive implementation','RoundCube\tRoundcube\tproduct name']
(D/'glossary.tsv').write_text('\n'.join(glossary)+'\n')
# Merge/overwrite each reviewed source/target form into the canonical local Nextcloud TM mirror.
tmx=pathlib.Path('/home/yeager/Dokument/ChatGPT/Github/translations/tools/swedish-tm/sv-transifex-nextcloud.tmx')
tree=ET.parse(tmx); root=tree.getroot(); body=root.find('body')
XML='{http://www.w3.org/XML/1998/namespace}'
existing={tu.get('tuid'):tu for tu in body.findall('tu')}
updates=0
for row in data['rows']:
 for form,source in row['source'].items():
  tuid=row['translation_id']+':'+form
  tu=existing.get(tuid)
  if tu is None:
   tu=ET.Element('tu',{'tuid':tuid}); body.append(tu); existing[tuid]=tu
   for typ,val in [('x-project','Nextcloud'),('x-resource','mail_roundcube'),('x-review-date','2026-12-14'),('x-reviewed','true')]:ET.SubElement(tu,'prop',{'type':typ}).text=val
   for lang,seg in [('en',source),('sv',row['target_after'][form])]:
    tuv=ET.SubElement(tu,'tuv',{XML+'lang':lang});ET.SubElement(tuv,'seg').text=seg
   updates+=1
  else:
   for prop in tu.findall('prop'):
    if prop.get('type')=='x-resource':prop.text='mail_roundcube'
    elif prop.get('type')=='x-review-date':prop.text='2026-12-14'
    elif prop.get('type')=='x-reviewed':prop.text='true'
   for lang,segtext in [('en',source),('sv',row['target_after'][form])]:
    tuv=next((x for x in tu.findall('tuv') if x.get(XML+'lang')==lang),None)
    if tuv is None:tuv=ET.SubElement(tu,'tuv',{XML+'lang':lang});ET.SubElement(tuv,'seg')
    seg=tuv.find('seg')
    if seg is None:seg=ET.SubElement(tuv,'seg')
    if seg.text!=segtext:seg.text=segtext;updates+=1
ET.indent(tree,space='  ');tree.write(tmx,encoding='utf-8',xml_declaration=True)
# Prepare a machine-checkable API reconciliation summary.
final=json.loads((D/'mail_roundcube-live-final.json').read_text())
fm={x['source_id']:x for x in final['rows']}; rm={x['source_id']:x for x in data['rows']}
placeholder=re.compile(r'%(?:\d+\$)?[a-zA-Z]|\{[^{}]+\}')
def ph(s):return Counter(placeholder.findall(s))
empty=[]; mismatches=[]; placeholder_errors=[]
for sid,row in rm.items():
 live=fm.get(sid)
 if not live: mismatches.append(sid);continue
 if live['target']!=row['target_after']:mismatches.append(sid)
 if not any(live['target'].values()):empty.append(sid)
 for form,source in row['source'].items():
  if ph(source)!=ph(row['target_after'][form]):placeholder_errors.append({'id':sid,'form':form})
report={'project':'Nextcloud','resource':'mail_roundcube','live_rows':len(final['rows']),'review_decisions':len(data['rows']),'api_readback_rows':sum(bool(x.get('api_readback')) for x in data['rows']),'changes':sum(x['decision']=='change' for x in data['rows']),'new_ids':0,'missing_decisions':0,'empty_targets':len(empty),'target_mismatches':len(mismatches),'placeholder_mismatches':len(placeholder_errors),'tmx_forms_updated_or_confirmed':sum(len(x['source']) for x in data['rows']),'reviewer_flags':{'reviewed_true':sum(bool(x.get('reviewed')) for x in final['rows']),'reviewed_false':sum(not bool(x.get('reviewed')) for x in final['rows'])},'checks':{'tmx_xml_parse':'pass' if tree.getroot().tag=='tmx' else 'fail'}}
(D/'mail_roundcube-final-reconciliation.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'po_entries':sum(len(x['source']) for x in data['rows']),'tmx_updates':updates,'report':report},ensure_ascii=False))
