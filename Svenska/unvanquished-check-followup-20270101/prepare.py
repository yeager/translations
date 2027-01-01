from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
fix={
255:'Visa himlen.',
265:'Återger materialens utseende utifrån fysikaliska approximationer.',
276:'Cachelagra på disk',
278:'Automatisk generering av kubkartor för statiska reflektioner',
290:'Visa ytmärken, till exempel kulhål eller creep.',
}
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for i,v in fix.items():
 e=p[i];assert e.msgstr and not e.msgid_plural and e.msgstr!=v
 changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
 e.msgstr=v;f.append(e)
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
