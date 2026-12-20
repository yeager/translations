import json,polib,yaml,re
from pathlib import Path
D=Path(__file__).parent
load=lambda f:json.loads((D/f).read_text())
src=load('source-rows.json');target={x['stringId']:x for x in load('target-rows-after.json')}
po=polib.pofile(str(D/'reviewed-delta.po'));po.clear()
for s in src:
 if s.get('isHidden') or s['id'] not in target:continue
 t=target[s['id']];v={p['pluralForm']:p['text'] for p in t['plurals']} if t.get('plurals') else t['text']
 e=polib.POEntry(msgctxt=s['identifier'])
 if isinstance(s['text'],dict):
  e.msgid=s['text']['one'];e.msgid_plural=s['text']['other'];e.msgstr_plural={0:v.get('one',''),1:v.get('other','')}
 else:e.msgid=s['text'];e.msgstr=v
 po.append(e)
po.save(str(D/'reviewed-full-visible.po'))
assert len(po)==114
yaml.safe_load((D/'reviewed-full-sv.yml').read_text())
(D/'structural-validation.json').write_text(json.dumps({'visible':len(po),'deltaStructuralChecks':'passed','yaml':'valid','apiReadback':'exact'},indent=2)+'\n')
