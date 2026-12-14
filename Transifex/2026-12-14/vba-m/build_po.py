import json, polib
from pathlib import Path
D=Path(__file__).parent
p=polib.POFile();p.metadata={'Project-Id-Version':'VisualBoyAdvance-M 2.2.3','Report-Msgid-Bugs-To':'https://github.com/visualboyadvance-m/visualboyadvance-m/issues','POT-Creation-Date':'','PO-Revision-Date':'2026-12-14 00:00+0100','Last-Translator':'Yeager','Language-Team':'Swedish','Language':'sv_SE','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for x in json.loads((D/'rows.json').read_text()):
 e=polib.POEntry(msgid=x['key'] or '',msgstr=x['target'] or '',occurrences=[])
 if x.get('occurrences'):
  e.occurrences=[(z.rsplit(':',1)[0],z.rsplit(':',1)[1]) for z in x['occurrences'].splitlines() if ':' in z]
 if x.get('context'):e.msgctxt=x['context']
 if x.get('developer_comment'):e.tcomment=x['developer_comment']
 p.append(e)
p.save(str(D/'vba-m-sv-review.po'))
