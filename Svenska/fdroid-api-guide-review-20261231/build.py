from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-metadata-precedence-review-20261231/website-docs.sv.po'))
rules={
89:[('som är signerad med en JAR-signatur och en GPG-signatur och listar','som är signerad med både en JAR-signatur och en GPG-signatur. Den listar')],
93:[('Indexformatet för v1-förråd','Förrådsindexet i v1-format')],
101:[('Signerindex','Index över signerare')],
102:[('den officiella <tt>f-droid.org</tt>-signeraren','den officiella signaturen från <tt>f-droid.org</tt>')],
108:[('Apparnas byggmetadata','Byggmetadata för appar')],
118:[('Båda tillhandahåller en enda stor JSON-logg','Vart och ett tillhandahåller en stor JSON-logg')],
123:[('bygger om de officiella utgåvorna','återskapar de officiella utgåvorna genom att bygga dem på nytt')],
124:[('Sedan finns en JSON-fil','Därefter finns en JSON-fil')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(85,125)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
