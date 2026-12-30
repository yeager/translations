"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'icingadb': ('Databaskoppling för Icinga 2',
  wrap('Icinga DB är en uppsättning komponenter för att publicera, synkronisera och visualisera övervakningsdata i Icingas ekosystem. Den består av:')+
  P+bullets([
   'Icinga DB-demonen, som synkroniserar övervakningsdata mellan en Redis-server och en databas.',
   'Icinga 2 med Icinga DB-funktionen aktiverad, som publicerar data till Redis-servern. Det omfattar konfiguration och uppdateringar under körning, kontrollresultat, tillståndsändringar, schemalagda avbrott, kvittenser, aviseringar och andra händelser som växlande tillstånd.',
   'Icinga Web med Icinga DB Web-modulen aktiverad, som ansluter till både Redis och databasen för att visa och arbeta med de senast uppdaterade uppgifterna.'])),
 'fonts-orya-extra': ('Fria teckensnitt för odia-skriften',
  wrap('Paketet tillhandahåller fria teckensnitt för odia-skriften (or), som främst används i den indiska delstaten Odisha.')+
  P+wrap('Paketet innehåller följande teckensnitt:')+N+bullets(['Utkal'],'*')),
 'webcamoid-plugins': ('Funktionsrik webbkameraapplikation – insticksmoduler',
  wrap('Med webcamoid kan du fånga, spara och visa en videoström. Det har också många roliga funktioner.')+
  P+wrap('Funktioner:')+P+bullets([
   'Ta bilder och spela in video med webbkameran','Hantera flera webbkameror','Grafiskt användargränssnitt (GUI)',
   'Anpassade kontroller för varje webbkamera','Lägg till roliga effekter på webbkamerabilden',
   'Över 60 tillgängliga effekter','Effekter med direk förhandsvisning',
   'Översatt till många språk','Använd egna nätverks- och lokala filer som bildkällor',
   'Fånga skrivbordet','Många inspelningsformat','Stöd för virtuell webbkamera som källa för andra program'],'*')+
  P+wrap('Paketet innehåller insticksmodulerna för webcamoid.')),
 'xine-ui': ('Grafiskt användargränssnitt för videospelaren xine',
  wrap('Det här är ett X11-baserat grafiskt gränssnitt (GUI) för videobiblioteket libxine. Det tillhandahåller xine, en mediespelare med skal som kan spela alla ljud- och videoformat som libxine stöder. För närvarande omfattar det MPEG1/2, vissa AVI- och QuickTime-filer, vissa metoder för nätverksströmning samt skivmedier (VCD, SVCD, DVD). En fullständigare lista finns på http://xinehq.de/index.php/features/.')+
  P+wrap('De flesta dvd-skivor på marknaden i dag har uppspelningsskyddet Content Scrambling System (CSS). Xine tillhandahåller ingen kod för att avkoda dessa skivor på grund av rättslig osäkerhet. Se /usr/share/doc/xine-ui/README.Debian för mer information.')),
 'ace-of-penguins': ('Patienser med pingvintema',
  wrap('The Ace of Penguins är en samling patiensspel inspirerade av dem som finns för MS Windows, med ett antal förbättringar.')+
  P+wrap('Paketet består av spelen Canfield, Freecell, Golf, Mastermind, Merlin, Minesweeper, Pegged, Solitaire, Spider, Taipei (med en banredigerare) och Thornq.')+
  P+wrap('NOTE: Om du har problem med hjälpknappen F1, kontrollera att paketet xfonts-100dpi är installerat.')),
 'python3-paraview': ('ParaView för parallell visualisering – Python-stöd',
  wrap('ParaView är ett plattformsoberoende program med öppen källkod för att visualisera datamängder från små till mycket stora. Projektets mål är följande:')+
  P+bullets(['Utveckla ett plattformsoberoende visualiseringsprogram med öppen källkod.',
   'Stödja distribuerade beräkningsmodeller för att bearbeta stora datamängder.',
   'Skapa ett öppet, flexibelt och intuitivt användargränssnitt.',
   'Utveckla en utbyggbar arkitektur baserad på öppna standarder.'],'*')+
  P+wrap('ParaView körs på parallella system med distribuerat eller delat minne samt på system med en enda processor. Det har testats framgångsrikt på Windows, Mac OS X, Linux och olika Unix-arbetsstationer, kluster och superdatorer. ParaView använder Visualization Toolkit för databehandling och rendering och har ett användargränssnitt skrivet i Qt. Paketet aktiverar Python-stöd.')),
 'fonts-mononoki': ('Teckensnitt för programmering och kodgranskning',
  wrap('Paketet tillhandahåller ett teckensnitt utformat för att förbättra kodens formatering.')+
  P+wrap('Teckensnittet har följande egenskaper')+N+bullets([
   'Fungerar på skärmar med hög och låg upplösning',
   'Varje tecken går tydligt att skilja från andra liknande tecken.'],'*')),
 'libjgit-java': ('Java-implementation av versionshanteringssystemet Git',
  wrap('JGit är ett resurssnålt bibliotek helt skrivet i Java som implementerar versionshanteringssystemet Git:')+N+bullets([
   'Rutiner för åtkomst till arkiv','Nätverksprotokoll','Grundläggande algoritmer för versionshantering'],'*')),
 'qastools-common': ('Gemensamma filer för QasTools',
  wrap('QasTools är en samling skrivbordsprogram för Linux ljudsystem ALSA.')+
  P+wrap('Följande program ingår:')+N+bullets([
   'QasConfig – bläddrare för ALSA:s konfigurationsträd',
   'QasHctl – mixer för ALSA:s High level Control Interface',
   'QasMixer – skrivbordsmixer med funktioner liknande alsamixers'],'-')+
  P+wrap('Paketet innehåller gemensamma filer som används av alla programmen.')),
 'cscope': ('Undersök C-källkod interaktivt',
  wrap('Cscope är ett interaktivt textbaserat verktyg för att bläddra i källkod. Det är främst avsett för att söka i C-kod, inklusive lex- och yacc-filer, men kan även användas för C++-kod. Med cscope kan du enkelt söka efter var symboler används och definieras. Det är utformat för att besvara frågor som:')+N+bullets([
   'Var används den här variabeln?','Vad är värdet på den här preprocessorsymbolen?',
   'Var finns den här funktionen i källfilerna?','Vilka funktioner anropar den här funktionen?',
   'Vilka funktioner anropas av den här funktionen?','Varifrån kommer meddelandet ”out of space”?',
   'Var finns den här källfilen i katalogstrukturen?','Vilka filer inkluderar den här headerfilen?'],'*')),
}
_s,_l=REVIEW['libjgit-java']
REVIEW['libjgit-java']=('Java-implementation av GIT',_l)
_s,_l=REVIEW['cscope']
_l=_l.replace(N+' Med cscope',P+' Med cscope').replace(N+'  - Var används',P+'  - Var används')
REVIEW['cscope']=(_s,_l)
_s,_l=REVIEW['cscope']
REVIEW['cscope']=(_s,wrap('Cscope är ett interaktivt textbaserat verktyg för att bläddra i källkod. Det är främst avsett för att söka i C-kod, inklusive lex- och yacc-filer, men kan även användas för C++-kod.')+
 P+wrap('Med cscope kan du enkelt söka efter var symboler används och definieras. Det är utformat för att besvara frågor som:')+
 P+bullets(['Var används den här variabeln?','Vad är värdet på den här preprocessorsymbolen?',
 'Var finns den här funktionen i källfilerna?','Vilka funktioner anropar den här funktionen?',
 'Vilka funktioner anropas av den här funktionen?','Varifrån kommer meddelandet ”out of space”?',
 'Var finns den här källfilen i katalogstrukturen?','Vilka filer inkluderar den här headerfilen?']))
