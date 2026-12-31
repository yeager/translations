import collections,json,polib
from pathlib import Path
src={}
for e in polib.pofile(str(Path.home()/'.cache/tuxemon-runtime-sv-20261231/mods/tuxemon/l18n/en_US/LC_MESSAGES/base.po')):
 src.setdefault(e.msgid,e.msgstr)
groups=collections.defaultdict(list)
for e in polib.pofile('catalog.po'):
 groups[src[e.msgid]].append({'id':e.msgid,'sv':e.msgstr})
variants=[{'en':s,'entries':v} for s,v in groups.items() if len(s)>20 and len({e['sv'] for e in v})>1]
Path('duplicate-text-review.json').write_text(json.dumps(variants,ensure_ascii=False,indent=2)+'\n')
print('Identical English texts with differing Swedish renderings:',len(variants))
