from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
102:[('Driv ett eget app-”förråd”','Driv ett eget appförråd')],
104:[('uppgifterna i butiken om dina paket','butiksuppgifterna för dina paket')],
132:[('utgör de ofta en unik dataprofil för en användare som kan avslöja privata detaljer','bildar de ofta en unik dataprofil som kan avslöja privata detaljer om användaren')],
138:[('funktioner som öppnade F-Droid som ekosystem och frångick modellen med en central server','funktioner som gjorde F-Droid till ett öppnare ekosystem och innebar ett steg bort från modellen med en central server')],
139:[('i frivilliga betafunktioner','i betafunktioner som användaren själv måste aktivera')],
141:[('De allvarliga problemen som påverkade ekosystemet var följande.','De allvarliga problemen som påverkade ekosystemet var följande:')],
170:[('Det här är en bra introduktion för nya användare och ger en inblick','Det här är en bra introduktion för nya användare som vill få en inblick')],
187:[('det [team] som får tredje mest i donationer(https://en.liberapay.com/explore/teams)','det [team](https://en.liberapay.com/explore/teams) som får tredje mest i donationer')]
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
