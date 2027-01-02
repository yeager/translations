from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
e=next(e for e in po if e.msgid.startswith('We initially planned to explain users'))
before=e.msgstr
after=before.replace('försökte också hålla den vid liv däremellan','försökte också hålla den vid liv efteråt')
assert after!=before
e.msgstr=after
po.save(str(p/'candidate.po'))
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
f.append(polib.POEntry(msgid=e.msgid,msgstr=after));f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps([dict(source=e.msgid,context=e.msgctxt,before=before,after=after)],ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text(after+'\n')
