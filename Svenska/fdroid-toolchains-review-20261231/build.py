from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-build-paths-review-20261231/website-docs.sv.po'))
rules={
1536:[('utgåve-APK-filer','APK-filer för utgåvor'),('rent arbetsområde','rent arbetsträd')],
1538:[('ZIP-metadata','ZIP-metadata')],
1541:[('Verktygskedjor som skiljer sig åt','Olika verktygskedjor')],
1543:[("som dessa, exempelvis","som i de här exemplen,")],
1549:[('Java 17 jämfört med Java 21','Java 17 jämfört med Java 21:')],
1555:[('i de inbyggda biblioteken','i de nativa biblioteken')],
1566:[('Bibliotek med maskinkod','Nativa bibliotek')],
1568:[('`Android.mk` -filer','`Android.mk`-filer'),('`build.gradle` /`build.gradle.kts`','`build.gradle`/`build.gradle.kts`')],
1575:[('bibliotek från pub för Flutter-appar','Flutter-appars bibliotek från pub')],
1584:[('build.rustflags` ]','build.rustflags` ]')]
}
del rules[1538],rules[1584]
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
(d/'reviewed.json').write_text(json.dumps(list(range(1536,1586)),indent=2)+'\n')
(d/'text.txt').write_text('\n'.join(r['after'] for r in changes)+'\n')
