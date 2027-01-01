from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p/'original.po'))
e=next(e for e in po if not e.obsolete and e.msgid.startswith('By default, msgids containing only one entity'))
assert not e.fuzzy and 'C<< <title>Á</title> >>' in e.msgstr and '&Aacute;' in e.msgid
before=e.msgstr
e.msgstr=before.replace('C<< <title>Á</title> >>','C<< <title>&Aacute;</title> >>')
c={'source':e.msgid,'context':e.msgctxt,'before':before,'translation':e.msgstr}
(p/'changes.json').write_text(json.dumps([c],ensure_ascii=False,indent=2)+'\n')
po.save(str(p/'submitted.po'))
f=polib.POFile();f.metadata=po.metadata;f.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=e.msgstr));f.save(str(p/'focused.po'))
(p/'text.txt').write_text(e.msgstr+'\n')
