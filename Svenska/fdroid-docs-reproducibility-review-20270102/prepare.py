from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1376:[('De flesta punkterna är föråldrade','De flesta uppgifterna är inaktuella')],
1392:[('när klientappen inte identifierar dem automatiskt','när klientappen inte automatiskt kan identifiera kompatibiliteten')],
1414:[('katalogiserar tillfälliga lösningar för apputvecklare på den här webbsidan','samlar tillfälliga lösningar för apputvecklare på den här sidan')],
1426:[('påverkas av sorteringsordningen och så vidare','är känsligt för sorteringsordningen och så vidare')],
1452:[('byggen kan bli omöjliga att reproducera','byggen kan bli omöjliga att reproducera exakt')],
1480:[('Samtidig körning –','Parallell körning –')],
1481:[('inbyggd maskinkod, exempelvis Rust','plattformsspecifik maskinkod, exempelvis kod kompilerad från Rust')],
1484:[('en icke-beständig virtuell maskin eller container','en tillfällig virtuell maskin eller container')],
1490:[('få säkerhetskonsekvenser','innebära säkerhetsrisker')],
1529:[('misslyckas reproducerbarheten om klassfilernas namn har bytt plats','går bygget inte att reproducera om klassfilerna har fått varandras namn')],
1531:[('kodminskning med R8 eller ProGuard används','R8 eller ProGuard används för att minska kodmängden')],
1534:[('Sedan Gradle-insticksmodulen för Android 8.3','Från och med version 8.3 av Gradle-insticksmodulen för Android')],
1575:[('hos bibliotek från pub för Flutter-appar, exempelvis för `jni`-paketet från pub','hos bibliotek från pub för Flutter-appar, exempelvis paketet `jni`')],
1590:[('Nedan dokumenteras några kända lösningar','Nedan dokumenteras några kända lösningar:')],
}
changes=[]
f=polib.POFile();f.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for i,rs in replacements.items():
 e=po[i]; before=e.msgstr
 for a,b in rs:
  assert a in e.msgstr,(i,a)
  e.msgstr=e.msgstr.replace(a,b)
 changes.append(dict(source=e.msgid,context=e.msgctxt,before=before,after=e.msgstr))
 f.append(polib.POEntry(msgid=e.msgid,msgstr=e.msgstr,msgctxt=e.msgctxt))
f.save(str(p/'focused.po'))
(p/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
