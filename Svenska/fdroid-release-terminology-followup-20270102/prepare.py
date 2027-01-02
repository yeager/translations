from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1702:[('Innehållet bläddras nu i delar, asynkront och utan att blockera gränssnittstråden.','Bläddring i innehållet sker nu i delar, asynkront och utan att blockera gränssnittstråden.'),('Yaacc UPnP Server respekterar nu begäran om att läsa in delar','Yaacc UPnP Server följer nu begäran om att läsa in innehåll i delar')],
1703:[('en läs senare-app som du själv kan vara värd för','en app för att spara artiklar till senare som du kan drifta själv'),('hålla skärmen på','hålla skärmen tänd')],
1705:[('Den [släppte](https://github.com/MCMrARM/revolution-irc/releases) version 0.5.0','Version 0.5.0 [släpptes](https://github.com/MCMrARM/revolution-irc/releases)')],
1706:[('exportera och återimportera alla inställningar till en fil','exportera alla inställningar till en fil och importera dem igen')],
1721:[('med **[@Izzy](https://forum.f-droid.org/u/izzy)**s ärendesortering i spetsen','med **[@Izzy](https://forum.f-droid.org/u/izzy)** som ansvarig för ärendesorteringen')],
1772:[('genom att trycka på en serie, manuell hämtning av saknade serier','genom att trycka på en seriestripp, manuell hämtning av saknade seriestrippar')],
1774:[('Mastalab heter numera','**Mastalab** heter numera'),('expandera alla innehållsvarningar i en tråd','visa allt innehåll bakom innehållsvarningarna i en tråd')]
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
