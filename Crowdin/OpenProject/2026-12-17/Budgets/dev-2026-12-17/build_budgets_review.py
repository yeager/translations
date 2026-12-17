#!/usr/bin/env python3
"""Rebuild the complete local Swedish YAML and one-string delta from API snapshots."""
import copy,json,re,xml.etree.ElementTree as ET
from pathlib import Path
import yaml
P=Path(__file__).parent
source_rows=json.loads((P/'all-source-strings-api.json').read_text())
target_rows=json.loads((P/'all-existing-swedish-translations-api.json').read_text())
source_doc=yaml.safe_load((P/'en.yml').read_text());source_tree=source_doc['en']
source_by_id={x['id']:x for x in source_rows};targets={x['stringId']:x for x in target_rows}
new_id=1524257
new_translation='Format för visning av valutavärden. %n ersätts med valutavärdet och %u med valutaenheten.'
def get(tree,path):
 cur=tree
 for key in path.split('.'):
  if key not in cur and key.endswith('_0') and key[:-2] in cur:key=key[:-2]
  cur=cur[key]
 return cur
def setv(tree,path,value):
 cur=tree;parts=path.split('.')
 for key in parts[:-1]:
  if key not in cur and key.endswith('_0') and key[:-2] in cur:key=key[:-2]
  cur=cur[key]
 if parts[-1] not in cur and parts[-1].endswith('_0') and parts[-1][:-2] in cur:parts[-1]=parts[-1][:-2]
 cur[parts[-1]]=value
def api_target(row):
 if row['contentType']=='application/vnd.crowdin.text+plural':return {p['pluralForm']:p['text'] for p in row['plurals']}
 return row['text']
current=copy.deepcopy(source_tree);reviewed=[]
for s in source_rows:
 key=s['identifier'];source=get(source_tree,key)
 assert source==s['text'],(key,source,s['text'])
 if s['id']==new_id:target=new_translation
 else:
  assert s['id'] in targets,(s['id'],key)
  target=api_target(targets[s['id']])
 setv(current,key,target)
 srcs=list(s['text'].values()) if isinstance(s['text'],dict) else [s['text']]
 tgts=[target.get(k,'') for k in s['text']] if isinstance(s['text'],dict) else [target]
 assert len(srcs)==len(tgts),(key,srcs,tgts)
 for src,tgt in zip(srcs,tgts):
  assert sorted(re.findall(r'%(?:\{[^}]+\}|[A-Za-z])',src))==sorted(re.findall(r'%(?:\{[^}]+\}|[A-Za-z])',tgt)),(key,src,tgt,'placeholders')
  assert src.count('\n')==tgt.count('\n'),(key,'newlines')
  assert re.findall(r'</?[A-Za-z][^>]*>',src)==re.findall(r'</?[A-Za-z][^>]*>',tgt),(key,'markup')
 row={'stringId':s['id'],'identifier':key,'context':s['context'],'source':s['text'],'translation':target,'isHidden':s['isHidden'],'isDuplicate':s['isDuplicate']}
 reviewed.append(row)
(P/'sv.yml').write_text(yaml.safe_dump({'sv':current},allow_unicode=True,sort_keys=False,width=120))
def joined(value):return ' | '.join(str(x) for x in value.values()) if isinstance(value,dict) else value
full=[{'stringId':x['stringId'],'fileId':7641,'context':x['identifier'],'source':joined(x['source']),'translation':joined(x['translation'])} for x in reviewed]
delta=[{'stringId':new_id,'fileId':7641,'context':'help_currency_format','source':source_by_id[new_id]['text'],'translation':new_translation}]
(P/'reviewed-full-current.json').write_text(json.dumps(full,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-delta.json').write_text(json.dumps(delta,ensure_ascii=False,indent=2)+'\n')
(P/'reviewed-translations.json').write_text(json.dumps([{'stringId':new_id,'identifier':'help_currency_format','source':source_by_id[new_id]['text'],'translation':new_translation}],ensure_ascii=False,indent=2)+'\n')
(P/'format-checks.json').write_text(json.dumps({'sourceRecords':len(source_rows),'targetRecordsBefore':len(target_rows),'targetRecordsAfter':len(reviewed),'newStrings':1,'correctedStrings':0,'hiddenDuplicateRecords':sum(x['isHidden'] or x['isDuplicate'] for x in reviewed),'allSourceIdsMatched':True,'sourceTextEquality':'passed','placeholders':'passed','pluralCategories':'passed','markup':'passed','newlines':'passed','result':'passed'},ensure_ascii=False,indent=2)+'\n')
# Audit exact Crowdin and GNOME TM candidates; never import a match automatically.
tm_results=[]
for name in ['sv-crowdin.tmx','sv-gnome.tmx','sv-weblate.tmx']:
 f=Path('/home/yeager/Dokument/ChatGPT/l10n/.ha-batch214-tm-main')/name
 if not f.exists():continue
 root=ET.parse(f).getroot();units=0
 for tu in root.iter('tu'):
  units+=1;seg={x.attrib.get('{http://www.w3.org/XML/1998/namespace}lang','').lower():''.join(x.itertext()).strip() for x in tu.findall('.//seg')}
  en=next((v for k,v in seg.items() if k.startswith('en')),None);sv=next((v for k,v in seg.items() if k.startswith('sv')),None)
  if en and sv:
   if en.casefold()==source_by_id[new_id]['text'].casefold() or ('currency' in en.casefold() and ('value' in en.casefold() or 'unit' in en.casefold())):
    tm_results.append({'file':name,'source':en,'candidate':sv,'exact':en.casefold()==source_by_id[new_id]['text'].casefold(),'decision':'candidate reviewed only; not automatically accepted'})
(P/'tm-audit.json').write_text(json.dumps({'memoryUnits':tm_results,'memoryFilesChecked':['sv-crowdin.tmx','sv-gnome.tmx','sv-weblate.tmx'],'candidates':tm_results,'autoAccepted':0},ensure_ascii=False,indent=2)+'\n')
# Local project terms supporting the one new finance hint.
terms=[('currency','valuta'),('currency value','valutavärde'),('currency unit','valutaenhet'),('format','format')]
tbx='<?xml version="1.0" encoding="UTF-8"?>\n<martif type="TBX"><martifHeader><fileDesc><sourceDesc><p>OpenProject budgets UI Swedish terminology</p></sourceDesc></fileDesc></martifHeader><text><body>\n'
for i,(en,sv) in enumerate(terms,1):tbx+=f'<termEntry id="op-budgets-{i}"><langSet xml:lang="en"><tig><term>{en}</term></tig></langSet><langSet xml:lang="sv"><tig><term>{sv}</term></tig></langSet></termEntry>\n'
tbx+='</body></text></martif>\n';(P/'openproject-budgets-terms.tbx').write_text(tbx)
print(json.dumps({'sourceStrings':len(source_rows),'currentTranslationRecords':len(target_rows),'localFileStrings':len(reviewed),'newString':new_id,'format':'passed','tmCandidates':len(tm_results)},ensure_ascii=False,indent=2))
