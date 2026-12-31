from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-antifeatures-detail-review-20261231/website-docs.sv.po'))
rules={
216:[('Märkenas källkod','Källkoden till märkena')],
220:[('med instruktioner för att lägga till','med anvisningar för hur du lägger till')],
226:[('binära APK-filer','färdigbyggda APK-filer')],
237:[('Appdatakatalogen','Katalogen med förrådsdata')],
248:[('version med kod 16','versionen med versionskod 16')],
254:[('zipalign-behandlad version','version som justerats med `zipalign`')],
257:[('steg för steg:  android update project, ndk-build och ant debug','steg för steg med `android update project`, `ndk-build` och `ant debug`')],
258:[('förbyggda bibliotek','färdigbyggda bibliotek')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(215,260)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
