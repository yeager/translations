import json,polib
from pathlib import Path
p=Path(__file__).parent
src={str(x['id']):x for x in json.loads((p/'source-rows.json').read_text())};tr=json.loads((p/'translations.json').read_text())
po=polib.POFile();po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for k,v in tr.items():po.append(polib.POEntry(msgctxt=src[k]['identifier'],msgid=src[k]['text'],msgstr=v))
po.save(str(p/'reviewed-delta.po'))
