from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
e=next(e for e in po if e.msgid.startswith('L<Locale::Po4a::Dia'))
assert not e.fuzzy and '(15:00)' in e.msgstr
before=e.msgstr
e.msgstr=e.msgid
(p/'changes.json').write_text(json.dumps([dict(source=e.msgid,context=e.msgctxt,before=before,translation=e.msgstr)],ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'submitted.po'))
f=polib.POFile();f.metadata=po.metadata;f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr));f.save(str(p/'focused.po'))
(p/'text.txt').write_text(e.msgstr+'\n')
