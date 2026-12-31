import csv,json,collections,polib
from pathlib import Path
p=Path(__file__).resolve().parent
base=p.parent
files={x.parent.name:x for x in (base/'peach-remaining-full-qa-20261231').glob('*/catalog.po')}
files.update(catalog=base/'peach-catalog-full-qa-20261231/catalog.po',settings=base/'peach-settings-full-qa-20261231/settings.po',server=base/'peach-server-full-qa-20261231/server.po')
terms=list(csv.DictReader((base/'peach-glossary-reconciliation-20261231/reconciled.csv').open()))
wanted={r['source_zh'] for r in terms}; hits=collections.defaultdict(list)
for c,f in files.items():
 for e in polib.pofile(str(f)):
  if e.msgid in wanted and e.msgstr:
   hits[e.msgid].append({'component':c,'key':e.msgctxt,'sv':e.msgstr})
decisions={'标签':'Taggar','艺人':'Medverkande','首页':'Hem','浏览记录':'Webbläsarhistorik','资源搜索':'Torrentsökning'}
for r in terms:
 if r['source_zh'] in decisions:r['proposed_sv']=decisions[r['source_zh']]
 r['ui_contexts']=json.dumps(hits[r['source_zh']],ensure_ascii=False)
with (p/'contextual-terms.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=terms[0].keys());w.writeheader();w.writerows(terms)
print('Terms with exact UI contexts',sum(bool(hits[r['source_zh']]) for r in terms),'of',len(terms))
