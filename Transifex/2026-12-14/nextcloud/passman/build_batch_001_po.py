import json,pathlib,polib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'passman-reviewed-batch-001.json'))['rows']
po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Passman','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 source=r['source'];target=r['target']; comments=[c.strip() for c in r.get('comment','').splitlines() if c.strip()]
 comments.append('Review: '+r['review_decision']+'. '+r['review_rationale'])
 e=polib.POEntry(msgid=source.get('one',source['other']),msgstr=target.get('one',target['other']),comment='\n'.join(comments))
 if 'one' in source and 'other' in source:e.msgid_plural=source['other'];e.msgstr_plural={0:target['one'],1:target['other']}
 po.append(e)
po.save(str(p/'passman-reviewed-batch-001.sv.po'))
(p/'passman-reviewed-batch-001.targets.txt').write_text('\n'.join(v for r in rows for v in r['target'].values())+'\n')
