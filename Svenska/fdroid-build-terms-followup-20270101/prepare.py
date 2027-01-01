from pathlib import Path
import polib,json
r=Path(__file__).parent
p=polib.pofile(str(r.parent/'fdroid-build-docs-technical-20270101/website-docs.sv.po'))
replacements={
513:[('skilja dem åt med ”,”','skilja dem åt med kommatecken')],
515:[('från biblioteket `build/extlib`','från katalogen `build/extlib`')],
518:[('att automatiskt placera\n    biblioteket i _project.properties_ under det angivna numret','att automatiskt lägga till en\n    biblioteksreferens i _project.properties_ med det angivna numret')],
522:[('filer i en katalog under metadata med samma namn\nsom metadatafilen men utan filändelsen','filer i en underkatalog till metadatakatalogen. Underkatalogen ska ha samma namn\nsom metadatafilen, utan filändelsen')],
1464:[('baselin.prof','baseline.prof')],
1481:[('inbyggd maskinkod','nativ kod')],
}
whole={
1492:'Om symboler inte tas bort ordentligt från biblioteket kan felsökningsinformation finnas kvar, och den innehåller ofta många sökvägar. Aktivera borttagning av symboler för att avlägsna felsökningsinformationen. Det går att göra genom att ange rätt NDK-version eller skicka `-s` till länkaren. Du kan också göra det manuellt, exempelvis med `llvm-strip`.\n',
1496:'När symboler tas bort från nativa bibliotek, exempelvis `libfoo.so`, verkar det ibland uppstå reproducerbarhetsproblem. Det är viktigt att använda exakt rätt NDK-version när du bygger om, exempelvis `r21e`. Ibland hjälper det att stänga av symbolborttagningen. Gradle verkar som standard ta bort symboler ur delade bibliotek även när appen får dem via ett AAR-bibliotek. Så här stänger du av det i Gradle: \n',
}
changes=[];f=polib.POFile();f.metadata=dict(p.metadata)
f.metadata.update({'Project-Id-Version':'F-Droid Swedish review','PO-Revision-Date':'2027-01-01 00:00+0000','Last-Translator':'Swedish review'})
for i in sorted(set(replacements)|set(whole)):
 e=p[i];after=e.msgstr
 for old,new in replacements.get(i,[]):
  assert old in after,(i,old);after=after.replace(old,new)
 if i in whole:after=whole[i].rstrip()
 assert after!=e.msgstr
 changes.append(dict(index=i,source=e.msgid,before=e.msgstr,after=after))
 e.msgstr=after;f.append(e)
p.save(str(r/'website-docs.sv.po'));f.save(str(r/'focused.po'))
(r/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(r/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
