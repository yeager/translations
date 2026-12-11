import json,polib
from pathlib import Path
D=Path(__file__).parent;rows=json.load(open(D/'megapack-second-160-proposal.json'));reads=json.load(open(D/'megapack-second-160-readback.json'))
if len(rows)!=160 or len(reads)!=160 or any(a['id']!=b['id'] or a['target_forms']!=b['readback'] for a,b in zip(rows,reads)):raise SystemExit('Exact API readback audit failed')
po=polib.POFile();po.metadata={'Project-Id-Version':'MegaGlest Megapack','Language':'sv_SE','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','MIME-Version':'1.0','PO-Revision-Date':'2026-12-11 00:00+0000','Last-Translator':'Swedish localization review','Language-Team':'Swedish','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in rows:po.append(polib.POEntry(msgid=x['source'],msgstr=x['target_forms']['other'],msgctxt=x.get('key') or x['id']))
po.save(str(D/'megapack-second-160.sv.po'))
(D/'megapack-second-160-verification.json').write_text(json.dumps({'project':'o:megaglest:p:megaglest','records_written':160,'exact_readbacks':160,'reviewed_flags_changed':False,'resources':sorted({x['resource'] for x in rows})},ensure_ascii=False,indent=2)+'\n')
(D/'megapack-second-160-targets.txt').write_text('\n'.join(x['target_forms']['other'] for x in rows)+'\n')
(D/'megapack-second-160-linguistic-targets.txt').write_text('\n'.join(x['target_forms']['other'] for x in rows if x['source']!=x['target_forms']['other'])+'\n')
