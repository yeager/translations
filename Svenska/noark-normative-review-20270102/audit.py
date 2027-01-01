import polib,re,json
from pathlib import Path
p=Path(__file__).parent
po=polib.pofile(str(p/'live.po'))
items=[]
for e in po:
 if not e.msgstr: continue
 a=bool(re.search(r'\b(?:must not|shall not|may not|cannot|must never|shall never|not permitted|prohibited)\b',e.msgid,re.I))
 b=bool(re.search(r'\b(?:inte|ej|icke|aldrig|förbjud\w*|otillå\w*|varken|saknas|omöjlig\w*|kan inte|får inte)\b',e.msgstr,re.I))
 if a and not b: items.append({'source':e.msgid,'target':e.msgstr,'context':e.msgctxt})
(p/'candidates.json').write_text(json.dumps(items,ensure_ascii=False,indent=2))
print('Entries',len(po),'potential missing negation',len(items))
for x in items[:20]:print(repr(x['source'][:200]),repr(x['target'][:200]))
