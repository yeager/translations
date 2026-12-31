from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-metadata-fields-review-20261231/website-docs.sv.po'))
rules={
417:[('Maskinläsbar källkod hanteras i fältet _Repo_.','Adressen för maskinläsbar åtkomst till källkoden anges i fältet _Repo_.')],
441:[('ett ”.”.','en punkt (`.`).')],
446:[('förbyggda filer','färdigbyggda filer'),('ett högsta SDK har angetts','en högsta SDK-version har angetts')],
452:[('automatisk byggning','automatiskt byggande')],
463:[('versionsbunden','versionsspecifik')],
475:[('med ”!” (för äldre versioner)','med ”!”')],
478:[('vara sökvägen där katalogen `build` skapas','vara sökvägen till katalogen där `build` skapas'),('vara katalogen med','vara katalogen som innehåller')]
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
(d/'reviewed.json').write_text(json.dumps(list(range(411,485)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
