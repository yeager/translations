from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
163:[('_FDroid.apk_','_F-Droid.apk_')],
170:[('för nya användare som vill få en inblick','för nya användare som ger en inblick'),('Det här är en bra introduktion för nya användare som ger en inblick','Det här är en bra introduktion för nya användare och ger en inblick')],
173:[('och inte apparnas','medan apparna saknar lika framträdande knappar')],
179:[('Senast uppdaterad ändras nu korrekt','Fältet Senast uppdaterad ändras nu korrekt')],
182:[('som projektmedlemmarna kan gå med i och sedan fördela donationerna inom genom att var och en anger hur stor andel de vill få','som projektmedlemmarna kan gå med i. Inom teamet kan de sedan fördela donationerna genom att var och en anger hur stor andel de vill få')],
187:[('det tredje mest finansierade [teamet]','det [team] som får tredje mest i donationer')],
190:[('lägga till det i [apparnas metadata]','lägga till kontouppgifterna i [apparnas metadata]')],
199:[('Lägsta SDK-versionen, minSdk,','Den lägsta Android-API-nivån, minSdk,')]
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
