from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1813:[('visas nu även för vägar','visas nu även för linjeobjekt')],
1832:[('**[@\\_hc](https://forum.f-droid.org/u/hans)**s försök med slumpmässiga speglar för indexet','försök som **[@\\_hc](https://forum.f-droid.org/u/hans)** gjort med slumpmässigt val av spegel för indexet')],
1848:[('hindrade öppning av länkar från startskärmen eller delningsfunktionen','gjorde att det inte gick att öppna länkar på startskärmen eller länkar som delats')],
1851:[('förbättrad automatisk länkgenerering','förbättrad automatisk länkning'),('bättre val av infogade bilagor','bättre val av bilagor som infogas i meddelandet')]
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
