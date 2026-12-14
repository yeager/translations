import json,pathlib,polib
p=pathlib.Path(__file__).parent;x=json.load(open(p/'pdf_downloader-reviewed.json'));po=polib.POFile();po.metadata={'Project-Id-Version':'Nextcloud PDF Downloader','PO-Revision-Date':'2026-12-14 00:00+0000','Last-Translator':'Localization review','Language-Team':'Swedish','Language':'sv','MIME-Version':'1.0','Content-Type':'text/plain; charset=UTF-8','Content-Transfer-Encoding':'8bit','Plural-Forms':'nplurals=2; plural=(n != 1);'}
for r in x['rows']:
 s=r['source'];t=r['target'];e=polib.POEntry(msgctxt=r['source_id'],msgid=s.get('one',s['other']),msgstr=t.get('one',t['other']),comment='Review: '+r['review_decision']+'. '+r['review_rationale'])
 if 'one' in s and 'other' in s:e.msgid_plural=s['other'];e.msgstr_plural={0:t['one'],1:t['other']}
 po.append(e)
po.save(str(p/'pdf_downloader-reviewed.sv.po'));(p/'pdf_downloader-targets.txt').write_text('\n'.join(v for r in x['rows'] for v in r['target'].values())+'\n')
