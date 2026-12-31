from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-toolchains-review-20261231/website-docs.sv.po'))
rules={
1587:[('en medföljande OpenSSL-källkod','medföljande OpenSSL-källkod')],
1590:[('Nedan dokumenteras några kända lösningar','Nedan dokumenteras några kända lösningar.')],
1597:[('Det genererar','EventBus genererar')],
1600:[('Sorteringsordning i JAR-filer för APK-filer','Sorteringsordning för JAR-poster i APK-filer')],
1604:[('[Verification Server]','[Verifieringsservern]')],
1628:[('diskutrymmet växer','behovet av diskutrymme växer')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1586,1636)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
