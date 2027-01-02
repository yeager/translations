from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
2016:[('har märkt upp 1.6-alpha2 för utgivning','har skapat en versionstagg för 1.6-alpha2')],
2018:[('som han för närvarande väntar på att andra ska ge återkoppling om och slå samman rättningen för.','och väntar nu på att andra ska ge återkoppling och slå samman rättningen.')],
2028:[('med anpassningsbara färger som matchar tangentbordet mot den aktuella appen','med färger som automatiskt anpassar tangentbordets färger efter den aktuella appen')],
2034:[('är en omstart av DroidSeries Offline TV Shows Tracker','är en nystart för DroidSeries Offline TV Shows Tracker')],
2035:[('tre kartservrar','tre servrar för kartplattor')],
2051:[('Hanteringen av skrivskyddade kontakter har förbättrats, utöver sedvanliga mindre förbättringar och felrättningar.','Hanteringen av skrivskyddade kontakter har förbättrats. Dessutom finns sedvanliga mindre förbättringar och felrättningar.')],
2064:[('Några fel med enbart nollor i nycklarna rättades','Ett fel med nycklar som bara innehåller nollor rättades')],
2065:[('En ny navigeringsrad finns längst ned.','Navigeringen finns nu längst ned.')]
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
