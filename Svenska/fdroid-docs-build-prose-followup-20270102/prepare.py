from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
304:[('städas automatiskt','rensas upp automatiskt')],
397:[('antingen fullständigt, förkortat eller som pseudonym','antingen i fullständig eller förkortad form eller som pseudonym'),('i sin upphovsrätts- eller författarfil','i sin upphovsrättsfil eller författarfil')],
408:[('beskrivningen av de incheckningar som skapas','incheckningsmeddelandena som skapas')],
446:[('eller om ett högsta SDK har angetts','eller om en högsta SDK-version har angetts')],
568:[('vilken signeringsnyckel som förväntas för de insamlade APK-filerna','vilka signeringsnycklar som förväntas för de insamlade APK-filerna')],
586:[('för att rensa bort en APK-fil, se','för att ta bort en APK-fil, se')],
588:[('i beskrivningen ange under vilka omständigheter den kan begäras och varför','lägga till ett stycke i beskrivningen om när och varför rotbehörighet kan begäras')],
594:[('hur nya byggen skapas automatiskt','hur nya byggposter skapas automatiskt'),('När den upptäcker en uppdatering bearbetas uppdateringen också av den här inställningen.','När den funktionen upptäcker en uppdatering bearbetas den också enligt den här inställningen.')],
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
