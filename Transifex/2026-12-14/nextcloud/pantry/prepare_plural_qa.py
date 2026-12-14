import json,pathlib,polib
p=pathlib.Path(__file__).parent; d=json.load(open(p/'pantry-retroactive-plural-form-fixes.json')); po=polib.POFile(); po.metadata={'Project-Id-Version':'Nextcloud Pantry','Language':'sv','Language-Team':'Swedish','PO-Revision-Date':'2026-12-14 08:00+0100','Last-Translator':'Yeager','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in d['changes']:
 po.append(polib.POEntry(msgid=r['source_forms']['one'],msgid_plural=r['source_forms']['other'],msgctxt=r['source_id'],msgstr_plural={0:r['new']['one'],1:r['new']['other']}))
po.save(str(p/'pantry-retroactive-plural-fixes.sv.po'))
print('saved plural entries',len(po),'forms',sum(len(r['new']) for r in d['changes']))
