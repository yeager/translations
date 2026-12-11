import json,polib
from pathlib import Path
D=Path(__file__).parent
rows=json.loads((D/'tm-exact-proposal.json').read_text());po=polib.POFile();po.metadata={'Project-Id-Version':'MegaGlest','Language':'sv_SE','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish localization review','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:
 e=polib.POEntry(msgid=x['source'],msgstr=x['target_forms']['other'],msgctxt=x.get('key') or x['id'],occurrences=[])
 if x.get('context'):e.comment=x['context']
 if x.get('key'):e.tcomment='Transifex key: '+x['key']
 po.append(e)
po.save(str(D/'tm-exact-reviewed.sv.po'))
read=json.loads((D/'tm-exact-readback.json').read_text())
if len(rows)!=70 or len(read)!=70 or any(x['target_forms']!=y['readback'] for x,y in zip(rows,read)):raise SystemExit('Exact API readback audit failed')
(D/'tm-exact-verification.json').write_text(json.dumps({'project':'o:megaglest:p:megaglest','records_written':70,'exact_readbacks':70,'resources':sorted({x['resource'] for x in rows}),'reviewed_flags_changed':False,'note':'Reviewed and verified by API readback; reviewer permission was not established.'},ensure_ascii=False,indent=2)+'\n')
