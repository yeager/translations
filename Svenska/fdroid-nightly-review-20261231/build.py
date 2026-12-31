from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-licenses-mia-review-20261231/website-docs.sv.po'))
rules={
1290:[('hålla de nattliga byggena uppdaterade','låta användarna hålla sig uppdaterade med de nattliga byggena')],
1291:[('den vanliga Android-filen','Androids vanliga fil')],
1292:[('felsökningsbyggen','felsökningsbyggen'),('byta ut mot varandra','använda omväxlande')],
1296:[('Öka `versionCode` för den senaste utgåvan','Utgå från den senaste utgåvans `versionCode` och öka värdet')],
1298:[('Koderna kan då se ut så här,','Koderna kan då se ut så här, till exempel')],
1304:[('Klistra i CI/CD-inställningarna för projektet som byggs in värdet','Klistra in värdet i CI/CD-inställningarna för projektet som byggs')],
1312:[('Alla F-Droids verktyg är fri programvara','Alla F-Droids verktyg är fria program')],
1314:[('Lägg i det nya projektets säkerhetsinställningar till den publika SSH-nyckeln','Lägg till den publika SSH-nyckeln'),('som en driftsättningsnyckel','som driftsättningsnyckel i det nya projektets säkerhetsinställningar')],
1316:[('bygget för nattpublicering','bygget som ska publiceras som nattligt bygge')]
}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if before==e.msgstr: continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-docs.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(1286,1326)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
