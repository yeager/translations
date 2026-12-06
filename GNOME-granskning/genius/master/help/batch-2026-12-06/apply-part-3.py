import json
from pathlib import Path
import polib
base=Path(__file__).parent
po_path=base.parent/'genius.master.help.sv.reviewed.po'
po=polib.pofile(str(po_path))
active=[e for e in po if not e.obsolete]
changes={
51:'Arbetsytan är det huvudsakliga sättet att använda programmet.',
52:'Till en början innehåller arbetsytan bara fliken <guilabel>Konsol</guilabel>, som är det huvudsakliga sättet att använda miniräknaren. Här skriver du in uttryck och får resultaten direkt när du trycker på Retur.',
53:'Du kan också skriva längre program som visas på egna flikar. Programmen består av kommandon eller funktioner som kan köras på en gång i stället för att skrivas in på kommandoraden. De kan sparas i filer så att du kan använda dem senare.',
56:'Vanligtvis använder du miniräknaren på fliken <guilabel>Konsol</guilabel> i arbetsytan. I textversionen är konsolen det enda som finns tillgängligt. Om du bara vill använda <application>Genius matematikverktyg</application> som miniräknare skriver du in uttrycket i konsolen. Det beräknas och resultatet skrivs ut.',
61:'Skriv in uttrycket i arbetsytan <guilabel>Konsol</guilabel> och tryck på Retur för att beräkna det. Uttryck skrivs i språket GEL. De enklaste GEL-uttrycken liknar vanlig matematik. Till exempel <_:screen-1/> eller <_:screen-2/> eller <_:screen-3/> eller <_:screen-4/> (det sista är den harmoniska summan från 1 till 70)',
65:'Skriv så här för att visa en lista över funktioner och kommandon: <_:screen-1/> Skriv så här om du vill ha mer hjälp om en viss funktion: <_:screen-2/> Skriv så här för att visa handboken: <_:screen-3/>',
67:'Anta att du har sparat GEL-kommandon som ett program i en fil och nu vill köra dem. Skriv <_:screen-1/> för att läsa in programmet från filen <filename>sökväg/till/program.gel</filename>. <application>Genius matematikverktyg</application> håller reda på den aktuella katalogen. Skriv <command>ls</command> för att lista filerna i katalogen och <userinput>cd katalog</userinput> för att byta katalog, på samma sätt som i ett UNIX-skal.',
68:'Skapa ett nytt program',
69:'Om du vill skriva flera mer komplicerade kommandon eller en avancerad funktion i språket <link linkend="genius-gel">GEL</link> kan du skapa ett nytt program, som i praktiken bara är en fil med många kommandon.',
70:'Välj <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Nytt program</guimenuitem></menuchoice> för att börja skriva ett nytt program. En ny flik visas i arbetsytan. Där kan du skriva ett program i <link linkend="genius-gel">GEL</link>. När du är klar kör du programmet genom att välja <menuchoice><guimenu>Miniräknare</guimenu><guimenuitem>Kör</guimenuitem></menuchoice> eller klicka på verktygsfältsknappen <guilabel>Kör</guilabel>. Programmet körs och eventuella utdata visas på fliken <guilabel>Konsol</guilabel>. Att köra ett program motsvarar att skriva programmets text i konsolen. Skillnaden är att programmet matas in separat från konsolen och att endast utdata visas där. <menuchoice><guimenu>Miniräknare</guimenu><guimenuitem>Kör</guimenuitem></menuchoice> kör alltid det markerade programmet, även om du står på fliken <guilabel>Konsol</guilabel>. Det markerade programmets flik visas i fetstil. Klicka på programmets flik för att markera det.',
71:'Välj <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Spara som…</guimenuitem></menuchoice> för att spara programmet du just har skrivit. Precis som i andra program kan du välja <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Spara</guimenuitem></menuchoice> för att spara ett program som redan har ett filnamn. Om du har ändrat flera öppna program och vill spara dem kan du också välja <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Spara allt osparat</guimenuitem></menuchoice>.',
72:'Program med osparade ändringar får ett ”[+]” efter filnamnet. Då ser du om filen på disken och den öppna fliken har olika innehåll. Program som ännu inte har något filnamn betraktas alltid som osparade och får inget ”[+]”.',
73:'Öppna och köra ett program',
74:'Välj <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Öppna</guimenuitem></menuchoice> för att öppna en fil. En ny flik med filen öppnas i arbetsytan. Där kan du redigera filen.',
75:'Välj <menuchoice><guimenu>Arkiv</guimenu><guimenuitem>Läs in och kör…</guimenuitem></menuchoice> för att köra ett program från en fil utan att öppna det på en separat flik. Det motsvarar kommandot <command>load</command>.'
}
for i,t in changes.items():
 e=active[i-1]
 assert e.msgid and not e.obsolete, i
 e.msgstr=t
po.save(str(po_path))
print('applied',len(changes),'changes')
