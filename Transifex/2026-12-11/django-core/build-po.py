import json
from pathlib import Path
import polib
D=Path(__file__).parent
rows=json.loads((D/'live-rows.json').read_text())
p=polib.POFile();p.metadata={'Project-Id-Version':'Django','PO-Revision-Date':'2026-12-11 00:00+0100','Last-Translator':'Swedish translation review','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 s=r['source_forms'];t=r['target_forms'];e=polib.POEntry(msgctxt=r['translation_id'] or r['source_id'])
 if len(s)>1:
  e.msgid=s['one'];e.msgid_plural=s['other'];e.msgstr_plural={'0':t.get('one',''),'1':t.get('other','')}
 else:e.msgid=s.get('other') or next(iter(s.values()),'');e.msgstr=t.get('other') or next(iter(t.values()),'')
 p.append(e)
p.save(str(D/'django-944.sv.po'))
print('entries',len(p),'plural',sum(bool(e.msgid_plural) for e in p),'empty',sum(not e.msgstr and not any(e.msgstr_plural.values()) for e in p))
