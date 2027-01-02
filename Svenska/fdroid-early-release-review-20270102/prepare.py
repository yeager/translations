from pathlib import Path
import polib,json
p=Path(__file__).parent
po=polib.pofile(str(p.parent/'fdroid-weblate-po-upload-20270101/website-posts.sv.po'))
replacements={
1661:[('Källkoden för version 5.2 har publicerats och vi väntar oss att den snart kommer till F-Droid, även för dem som redan uppdaterat.','För dem som redan har uppdaterat finns nu källkoden till version 5.2 publicerad i ursprungsprojektet. Vi väntar oss att den versionen snart kommer till F-Droid.')],
1663:[('Förändringarna är för många för att lista, men här är ett urval.','Det finns för många ändringar för att lista alla, men här är ett urval.'),('ersätter de separata sidorna, med mycket mer.','ersätter de separata sidorna. Det finns mycket mer.')],
1668:[('Det kan upptäcka sådant som','Det kan bidra till att upptäcka sådant som')],
1684:[('En lättviktig och kraftfull musikspelare.','En resurssnål och kraftfull musikspelare.')],
1689:[('Harpan och Klondike-patiens','Freecell och Klondike-patiens')],
1696:[('och alltför många förbättringar för att lista!','och så många förbättringar att de inte går att lista!')]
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
