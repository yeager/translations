from pathlib import Path
import polib,json
d=Path(__file__).parent
p=polib.pofile(str(d.parent/'fdroid-posts-consolidated-20261231/website-posts.sv.po'))
rules={
275:[('en raderingsåtgärd, öppning av länkar i webbläsaren','en åtgärd för att radera och möjlighet att öppna länkar i webbläsaren')],
276:[('samlingens synkronisering','synkronisering av samlingar')],
278:[('förbättrade gester och dra och släpp för favoriter','förbättrade gester och stöd för att dra och släppa favoriter')],
279:[('rättade batteri- och prestandaproblem, en krasch vid hämtning av byggnadsuppdrag samt förbättrade kompassen och annat','fick rättningar för problem med batteriförbrukning och prestanda samt en krasch vid hämtning av byggnadsuppdrag. Bland annat förbättrades också kompassen')],
283:[('Allt som intresserar F-Droids användare är av intresse','Allt som kan vara intressant för F-Droids användare är välkommet')],
288:[('de flesta av de rekordmånga 12 nya apparna','merparten av de tolv nya apparna, ett rekord')],
307:[('Frysningar i det egna flödet rättades','Problemet med att hemmaflödet frös har rättats')],
308:[('sökningen hittar även inlägg och mycket mer har ändrats','sökningen hittar även inlägg, och mycket annat har ändrats')],
309:[('stöder nu valfritt platsleverantörer av typen ”network”, hanterar omdirigeringar från http till https och TLS 1.2 för äldre Android-versioner samt innehåller flera mindre ändringar och felrättningar','kan nu vid behov använda platsleverantörer av typen ”network”. Den hanterar också omdirigeringar från http till https och TLS 1.2 för äldre Android-versioner samt innehåller flera mindre ändringar och felrättningar')],
311:[('några irriterande krascher rättades','några irriterande kraschfel rättades')],
315:[('intressantaste ändringarna','intressantaste ändringarna')],
318:[('rapportörsåtkomst','rapportörsbehörighet')],
323:[('byggserverns basbox','byggserverns basavbildning')],
324:[('många plattformsberoende komponenter','många nativa beroenden')],
338:[('proffsfunktioner','premiumfunktioner')]
}
rules={i:r for i,r in rules.items() if i!=315}
changes=[];out=polib.POFile();out.metadata=p.metadata
for i,rs in rules.items():
 e=p[i];before=e.msgstr
 for old,new in rs:
  assert old in e.msgstr,(i,old)
  e.msgstr=e.msgstr.replace(old,new)
 if e.msgstr==before:continue
 changes.append(dict(index=i,source=e.msgid,before=before,after=e.msgstr))
 out.append(polib.POEntry(msgctxt=str(i),msgid=e.msgid,msgstr=e.msgstr))
p.save(str(d/'website-posts.sv.po'));out.save(str(d/'catalog.po'))
(d/'changes.json').write_text(json.dumps(changes,ensure_ascii=False,indent=2)+'\n')
(d/'reviewed.json').write_text(json.dumps(list(range(265,340)))+'\n')
(d/'text.txt').write_text('\n'.join(c['after'] for c in changes)+'\n')
