from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r/'original.po'))
f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
changes=[]
for e in p:
 if '\u00ad' in e.msgstr or e.msgid=='days':
  v=e.msgstr.replace('\u00ad','') if e.msgid!='days' else 'dagar'
  assert v!=e.msgstr
  changes.append(dict(source=e.msgid,before=e.msgstr,after=v))
  e.msgstr=v;f.append(e)
assert len(changes)==4
p.save(str(r/'submitted.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
