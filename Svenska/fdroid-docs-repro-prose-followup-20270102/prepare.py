from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1383:[('att källkodsfilerna har filhuvuden','att varje källkodsfil har ett filhuvud')],
1388:[('Därefter kan kortfattad hjälp för särskilda funktioner eller problem och länkar till externa resurser följa.','Därefter kan du ge kortfattad hjälp för särskilda funktioner eller problem och länka till externa resurser.')],
1401:[('Uppmuntra om möjligt utvecklarna att skapa en särskild sida.','Uppmuntra om möjligt utvecklarna att skapa en särskild donationssida.')],
1432:[('var binärfilerna, APK-filerna, hämtas','var binärfilerna (APK-filerna) hämtas')],
1489:[('en katalog som motsvarar originalutvecklarens','en katalog som motsvarar den som ursprungsprojektet använder')],
1496:[('Rensning av bibliotek med maskinkod','Borttagning av symboler från bibliotek med maskinkod'),('rensa delade bibliotek','ta bort symboler från delade bibliotek'),('Så här stänger du av det i Gradle','Så här stänger du av den här funktionen i Gradle')],
1515:[('De ger inte deterministiska resultat','De ger icke-deterministiska resultat')],
1524:[('ange de optimerade klasserna','ange vilka klasser som optimeras')],
1532:[('den minskade, ett icke-deterministiskt beteende hos Gradle-insticksmodulen','den med färre resurser. Det är ett icke-deterministiskt beteende hos Gradle-insticksmodulen')],
1536:[('utgåve-APK-filer','APK-filer för utgåvor'),('vid den taggade incheckningen','vid incheckningen som taggen pekar på')],
1555:[('i de inbyggda biblioteken','i biblioteken med maskinkod')],
1587:[('en medföljande OpenSSL-källkod','en medföljande version av OpenSSL som byggs från källkod')],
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
