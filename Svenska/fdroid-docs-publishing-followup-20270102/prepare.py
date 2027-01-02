from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-docs.sv.po'))
replacements={
1785:[('kan heta vad du vill, som standard heter den','kan heta vad du vill. Som standard heter den')],
1806:[('De två lösenorden du anger anges','De två lösenorden du har angett sparas')],
1850:[('Sedan checkas `commit` ut.','Sedan checkas revisionen som `commit` anger ut.')],
1853:[('Köraren för checkupdates går varje dag igenom förrådet','Den automatiska kontrollen med `checkupdates` går varje dag igenom förrådet')],
1866:[('uppmuntrar vi framför allt nya appar att använda reproducerbara byggen','uppmuntrar vi framför allt utvecklare av nya appar att använda reproducerbara byggen')],
1892:[('skickar den till din förgrening','skickar den till din fork')],
1935:[('I resten av dokumentet kallas det distributören.','I resten av dokumentet kallas detta förråd ”downstream” (nedströms).'),('kallas i resten av dokumentet originalutvecklarna','kallas i resten av dokumentet ”upstream” (uppströms)')],
1940:[('Vissa appar som distributören tillhandahåller','Vissa appar som det officiella förrådet tillhandahåller'),('Distributören ansluter inte','Förrådet ansluter inte'),('mot distributören','mot förrådet')],
1974:[('så kallade lokaler','så kallade lokalinställningar')],
1985:[('\\\\[E\\\\]ditera metadata, \\\\[I\\\\]gnorera uppdateringen eller helt enkelt \\\\[Q\\\\]uitta.','redigera metadata med \\\\[E\\\\], ignorera uppdateringen med \\\\[I\\\\] eller avsluta med \\\\[Q\\\\].')],
2030:[('Det är därför vårt rekommenderade sätt att börja anpassa ditt F-Droid-bygge.','Därför rekommenderar vi att du börjar anpassa ditt F-Droid-bygge på det här sättet.')],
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
