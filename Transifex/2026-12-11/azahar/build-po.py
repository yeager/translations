import json,polib
from pathlib import Path
D=Path(__file__).parent;po=polib.POFile();po.metadata={'Project-Id-Version':'Azahar Emulator','PO-Revision-Date':'2026-12-11 00:00+0100','Last-Translator':'','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'};po.metadata_is_fuzzy=False
for x in json.loads((D/'review-proposal.json').read_text()):
 e=polib.POEntry(msgid=x['source'],msgstr=x['target'],msgctxt=x['translation_id']);e.comment='Resource: '+x['resource']+'; key: '+str(x.get('key') or '');po.append(e)
po.save(str(D/'reviewed-6.sv.po'))
