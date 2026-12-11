import json, pathlib, subprocess, xml.etree.ElementTree as ET
TM=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-swedish-tm-main-20261208')
TP=pathlib.Path('/home/yeager/Dokument/ChatGPT/l10n/.work-translations-main-20261208/Transifex/2026-12-11/openxcom-mods/xcf')
rows=[]
for i in range(1,9):
 raw=subprocess.check_output(['git','-C','/home/yeager/Dokument/ChatGPT/l10n/.work-translations-main-20261208','show',f'HEAD:Transifex/2026-12-11/openxcom-mods/xcf/batch-{i:04d}-review.json'],text=True)
 rows.extend(json.loads(raw))
rows.extend(json.loads((TP/'batch-0009-review.json').read_text()))
rows.extend(json.loads((TP/'batch-0010-review.json').read_text()))
rows.extend(json.loads((TP/'batch-0011-review.json').read_text()))
rows.extend(json.loads((TP/'batch-0012-review.json').read_text()))
rows.extend(json.loads((TP/'batch-0013-review.json').read_text()))
for r in rows:
 if 'reviewed_target' not in r and 'target' in r:r['reviewed_target']=r['target']
assert len(rows)==len({r['translation_id'] for r in rows})==520

def prop(tu,key):return [e for e in tu.findall('prop') if e.get('type')==key]
def segs(tu):
 out={}
 for tuv in tu.findall('tuv'):
  lang=tuv.get('{http://www.w3.org/XML/1998/namespace}lang')
  seg=tuv.find('seg')
  if seg is not None:out[lang]=seg
 return out
# Rebuild the resource TMX with every reviewed ID, consolidating exact source/target duplicates.
res=ET.Element('tmx',version='1.4');ET.SubElement(res,'header',{'creationtool':'Codex','creationtoolversion':'2026-12-11','segtype':'sentence','o-tmf':'none','adminlang':'en','srclang':'en','datatype':'PlainText'});body=ET.SubElement(res,'body')
by_pair={}
for r in rows:by_pair.setdefault((r['source'],r['reviewed_target']),[]).append(r)
for (src,dst),items in by_pair.items():
 tu=ET.SubElement(body,'tu',tuid=items[0]['translation_id'].rsplit(':l:',1)[0])
 ET.SubElement(tu,'prop',{'type':'project'}).text='OpenXcom Mods';ET.SubElement(tu,'prop',{'type':'resource'}).text='XCF'
 for x in items:ET.SubElement(tu,'prop',{'type':'translation-id'}).text=x['translation_id']
 ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back';ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
 for lang,val in [('en',src),('sv',dst)]:
  tuv=ET.SubElement(tu,'tuv');tuv.set('{http://www.w3.org/XML/1998/namespace}lang',lang);ET.SubElement(tuv,'seg').text=val
ET.indent(res,space='  ');rp=TM/'sv-transifex-openxcom-mods-xcf.tmx';ET.ElementTree(res).write(rp,encoding='utf-8',xml_declaration=True);ET.parse(rp)
# Repair the unique-pair master: remove XCF-only TUs, then merge exact pairs or append.
mp=TM/'sv-transifex-reviewed.tmx';root=ET.parse(mp).getroot();b=root.find('body')
ids={r['translation_id'] for r in rows}
for tu in list(b):
 xids=[e for e in prop(tu,'translation-id') if e.text in ids]
 if not xids: continue
 ps=prop(tu,'project')
 # Existing matching project entries are exclusively this XCF series. Remove these stale rows;
 # recreate from the verified batch data below. Any mixed-provenance TU retains its other data.
 projects=[e.text for e in ps]
 if projects and all((v or '').startswith('OpenXcom Mods / XCF') for v in projects):b.remove(tu)
 else:
  for e in xids:tu.remove(e)
  for e in list(tu.findall('prop')):
   if e.get('type') in ('resource','verification-status','verified-date') and any((v or '').startswith('OpenXcom Mods / XCF') for v in projects):tu.remove(e)
# Index remaining master pairs.
pairmap={}
for tu in b:
 ss=segs(tu)
 if 'en' in ss and 'sv' in ss:pairmap.setdefault((ss['en'].text or '',ss['sv'].text or ''),tu)
added=0;merged=0
for r in rows:
 pair=(r['source'],r['reviewed_target']);tu=pairmap.get(pair)
 if tu is None:
  tu=ET.SubElement(b,'tu',tuid=r['translation_id'].rsplit(':l:',1)[0]);ET.SubElement(tu,'prop',{'type':'project'}).text='OpenXcom Mods / XCF';ET.SubElement(tu,'prop',{'type':'resource'}).text='XCF'
  for lang,val in [('en',pair[0]),('sv',pair[1])]:
   tuv=ET.SubElement(tu,'tuv');tuv.set('{http://www.w3.org/XML/1998/namespace}lang',lang);ET.SubElement(tuv,'seg').text=val
  pairmap[pair]=tu;added+=1
 else:merged+=1
 if not any(x.text==r['translation_id'] for x in prop(tu,'translation-id')):ET.SubElement(tu,'prop',{'type':'translation-id'}).text=r['translation_id']
 if not prop(tu,'project'):ET.SubElement(tu,'prop',{'type':'project'}).text='OpenXcom Mods / XCF'
 if not prop(tu,'resource'):ET.SubElement(tu,'prop',{'type':'resource'}).text='XCF'
 if not prop(tu,'verification-status'):ET.SubElement(tu,'prop',{'type':'verification-status'}).text='reviewed-and-read-back'
 if not prop(tu,'verified-date'):ET.SubElement(tu,'prop',{'type':'verified-date'}).text='2026-12-11'
ET.indent(root,space='  ');ET.ElementTree(root).write(mp,encoding='utf-8',xml_declaration=True);ET.parse(mp)
print(json.dumps({'reviewed_rows':len(rows),'unique_resource_pairs':len(by_pair),'master_new_tus':added,'master_pairs_merged':merged},indent=2))
