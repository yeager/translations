import json,pathlib,polib
p=pathlib.Path(__file__).parent;x=json.load(open(p/'password_policy-reviewed.json'));po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud Password Policy','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in x['rows']:
 src=r['source'];tgt=r['target'];entry=polib.POEntry(msgctxt=r['source_id'],msgid=src.get('one',src['other']),msgstr=tgt.get('one',tgt['other']),comment='Review: '+r['review_decision']+'. '+r['review_rationale'])
 if 'one' in src and 'other' in src:entry.msgid_plural=src['other'];entry.msgstr_plural={0:tgt['one'],1:tgt['other']}
 po.append(entry)
po.save(str(p/'password_policy-reviewed.sv.po'));(p/'password_policy-targets.txt').write_text('\n'.join(v for r in x['rows'] for v in r['target'].values())+'\n')
