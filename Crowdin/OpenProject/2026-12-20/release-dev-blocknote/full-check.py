import json,polib
from pathlib import Path
p=Path(__file__).parent
src=json.loads((p/'source-rows.json').read_text());tar={x['stringId']:x for x in json.loads((p/'target-rows-after.json').read_text())}
po=polib.pofile(str(p/'reviewed-delta.po'));po.clear()
for s in src:
 if s.get('isHidden') or s['id'] not in tar:continue
 po.append(polib.POEntry(msgctxt=s['identifier'],msgid=s['text'],msgstr=tar[s['id']]['text']))
assert len(po)==99
po.save(str(p/'reviewed-full-visible.po'))
