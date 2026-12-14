import json,pathlib,polib
p=pathlib.Path(__file__).parent; d=json.loads((p/'pantry-reviewed-batch-009.json').read_text()); po=polib.POFile(); po.metadata={'Project-Id-Version':'Nextcloud Pantry','Language':'sv','Language-Team':'Swedish','PO-Revision-Date':'2026-12-14 08:00+0100','Last-Translator':'Yeager','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in d['rows']:
 if len(r['source'])>1:
  po.append(polib.POEntry(msgid=r['source']['one'],msgid_plural=r['source']['other'],msgstr_plural={0:r['target']['one'],1:r['target']['other']},msgctxt=r['source_id'],comment=r.get('comment','')))
 else: po.append(polib.POEntry(msgid=r['source'].get('other',''),msgstr=r['target'].get('other',''),msgctxt=r['source_id'],comment=r.get('comment','')))
po.save(str(p/'pantry-reviewed-batch-009.sv.po')); (p/'pantry-reviewed-batch-009.targets.txt').write_text('\n'.join(r['target'].get('other','') for r in d['rows'])+'\n')
print('saved',len(d['rows']),'rows')
