import json,pathlib,polib
p=pathlib.Path(__file__).parent;rows=json.load(open(p/'passman-android-reviewed-batch-004.json'))['rows'];po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Passman Android','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in rows:
 source=r['source'];target=r['target'];e=polib.POEntry(msgid=source.get('one',source['other']),msgstr=target.get('one',target['other']),comment='Review: '+r['review_decision']+'. '+r['review_rationale']);po.append(e)
po.save(str(p/'passman-android-reviewed-batch-004.sv.po'));(p/'passman-android-reviewed-batch-004.targets.txt').write_text('\n'.join(v for r in rows for v in r['target'].values())+'\n')
