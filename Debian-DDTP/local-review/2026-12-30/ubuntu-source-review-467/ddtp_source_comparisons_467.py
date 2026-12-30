"""Locally compared descriptions in Popcon order."""
from ddtp_source_comparisons_446 import wrap, paras, bullets
N=chr(10)
P=N+' .'+N
REVIEW={
 'python3-ges-1.0': ('Python-bindningar för GES-biblioteket',
  wrap('Multimedieramverket GStreamer och den tillhörande uppsättningen NLE-insticksmoduler för icke-linjär redigering ger alla byggstenar för:')+N+bullets([
   'Avkodning och kodning till en mängd format genom alla tillgängliga GStreamer-insticksmoduler',
   'Enkelt val av segment ur strömmar och placering av dem på en tidslinje med hjälp av NLE-insticksmodulerna'],'*')+
  N+wrap('Alla dessa byggstenar ger dock bara åtkomst på strömnivå. Utvecklare som vill skriva icke-linjära redigerare behöver därför skriva en stor mängd kod för att nå nivån av begrepp för icke-linjär redigering som ligger närmare slutanvändaren och därmed programmet.')+
  P+wrap('GStreamer Editing Services (GES) syftar till att överbrygga klyftan mellan GStreamer/NLE och programutvecklaren genom att erbjuda en serie klasser som förenklar skapandet av många slags redigeringsprogram.')+
  P+wrap('Paketet innehåller Python-bindningar för GStreamer Editing Services.')),
 'libg810-led0': ('Bibliotek för Logitech-tangentbordens LED-konfiguration (körningstid)',
  wrap('g810-led är ett konfigurationsverktyg för lysdioderna på Logitechs Gx10-speltangentbord. Det omfattar G213, G410, G413, G512, G513, G610, G810, G815, G910 och G Pro.')+
  P+wrap('Lysdioderna kan konfigureras på olika sätt beroende på tangentbordets funktioner:')+
  P+bullets(['Fördefinierade effekter som pulsering, färgväxling och vågor',
   'Färger och/eller ljusstyrka för enskilda tangenter','Färger och/eller ljusstyrka för tangentgrupper'],'*')+
  P+wrap('Paketet tillhandahåller ett körningsbibliotek som kapslar in dessa funktioner.')),
 'libsemantic-version-java': ('Implementation av semantisk versionering i en Java-klass',
  wrap('Semantic-Version kräver inga ytterligare beroenden och är därför enkelt att använda i projekt. Viktiga egenskaper är:')+
  P+bullets(['Resurssnålt: består av en enda fil utan beroenden.',
   'Oföränderligt: strikt oföränderlighet förenklar hanteringen och ger trådsäkerhet.',
   'Serialiserbart: objekten kan serialiseras med Javas ObjectOutputStream.',
   'Snabbt: många prestandaförbättringar gör detta till den snabbaste semver-implementationen i Java enligt mätningar av tolkning och sortering.'])),
 'python3-httpx2': ('Ny generation HTTP-klientbibliotek för Python, för httpx',
  wrap('HTTPX2 är en fullfjädrad HTTP-klient för Python som tillhandahåller synkrona och asynkrona API:er samt stöd för både HTTP/1.1 och HTTP/2. Det är en fortsättning på arbetet som påbörjades av @lovelydinosaur och den bredare HTTPX-gemenskapen.')+
  P+wrap('Följande funktioner ingår:')+N+bullets([
   'Ett API som till stor del är kompatibelt med requests','En integrerad kommandoradsklient',
   'Stöd för HTTP/1.1 och HTTP/2','Standardmässigt synkront gränssnitt med asynkront stöd vid behov',
   'Möjlighet att göra förfrågningar direkt till WSGI- eller ASGI-program',
   'Strikta tidsgränser överallt','Fullständiga typannoteringar'],'*')+
  P+wrap('Dessutom ingår alla standardfunktioner i requests:')+N+bullets([
   'Internationaliserade domännamn och URL:er','Beständiga anslutningar och anslutningspooler',
   'Sessioner med beständiga kakor','SSL-verifiering som i webbläsare','Basic/Digest-autentisering',
   'Smidiga nyckel/värde-kakor','Automatisk dekomprimering','Automatisk avkodning av innehåll',
   'Svarskroppar i Unicode','Uppladdningar med flera delar','Stöd för HTTP(S)-proxy',
   'Anslutningstidsgränser','Strömmande nedladdningar','Stöd för .netrc','Förfrågningar i delar'],'*')),
 'rclone-browser': ('Enkelt plattformsoberoende gränssnitt för rclone',
  wrap('Det här är ett grafiskt gränssnitt för rclone, ett program för att synkronisera filer och kataloger mellan det lokala filsystemet och en mängd kommersiella molnlagringstjänster.')),
 'dnstop': ('Terminalverktyg för analys av DNS-trafik',
  wrap('dnstop är ett terminalverktyg för att analysera och visa olika tabeller över DNS-trafik. Det visar för närvarande bland annat tabeller över:')+N+bullets([
   'Käll-IP-adresser','Mål-IP-adresser','Frågetyper','Toppdomäner','Andranivådomäner'],'*')),
 'libmaxmind-db-common-perl': ('Gemensam kod för MaxMind DB:s Perl-moduler',
  wrap('MaxMind::DB::Common tillhandahåller gemensam kod för Perl-modulerna som läser och skriver MaxMind DB.')+
  P+wrap('För närvarande är MaxMind::DB::Metadata den enda delen som dokumenteras för offentlig användning.')),
 'furo': ('Rent och anpassningsbart Sphinx-tema för dokumentation',
  wrap('Furo är ett rent och anpassningsbart Sphinx-tema för dokumentation.')+N+bullets([
   'Avsiktligt minimalistiskt: innehållet är viktigast och omgivande struktur tar liten plats.',
   'Responsivt: anpassar sig till tillgängligt skärmutrymme på alla slags enheter.',
   'Anpassningsbart: ändra färgpalett, teckensnitt, logotyp med mera.',
   'Lättnavigerat med genomtänkt navigering i sidopanelen och länkar mellan sidor.',
   'Lättläst innehåll med tydlig typografi och väl utformade element.',
   'Tydlig sökning som hjälper läsarna att snabbt hitta det de söker.',
   'Anpassat för mindre dokumentationssamlingar där hela hierarkin ryms i sidopanelen.'],'-')),
 'libflexdock-java': ('Java-ramverk för dockning i Swing',
  wrap('FlexDock är ett Java-ramverk för dockning i plattformsoberoende Swing-program. Det erbjuder funktioner som man väntar sig av ett dockningsramverk för skrivbordet:')+N+bullets([
   'Flik- och delade layouter','Stöd för dra och släpp','Flytande fönster',
   'Utfällbara behållare för att spara skärmutrymme','Beständiga layouter',
   'Flera plattformar, fullständigt testat på Microsoft Windows, många fönsterhanterare för GNU/Linux, Mac OS X och OpenSolaris med flera',
   'Inget JNI'],'*')),
 'plantuml': ('Konverterare från text till UML',
  wrap('PlantUML är ett program för att rita UML-diagram med en enkel, människoläsbar textbeskrivning.')+
  P+wrap('PlantUML stöder följande UML-diagram:')+N+bullets([
   'Sekvensdiagram','Användningsfalldiagram','Klassdiagram','Aktivitetsdiagram','Komponentdiagram',
   'Tillståndsdiagram','Objektdiagram','Distributionsdiagram','Tidsdiagram'])+
  P+wrap('Följande diagram utanför UML stöds också:')+N+bullets([
   'Trådmodell för grafiska gränssnitt (Salt)','Archimate-diagram',
   'Specification and Description Language (SDL)','Ditaa-diagram','Gantt-diagram',
   'Matematik med AsciiMath- eller JLaTeXMath-notation'])+
  P+wrap('Utdatabilder kan skapas i PNG-, SVG- eller LaTeX-format.')+
  P+wrap('PlantUML kan också skapa ASCII-konstdiagram, men endast sekvensdiagram.')),
}
_s,_l=REVIEW['libsemantic-version-java']
_l=_l.replace(N+'  - ', P+'  - ')
REVIEW['libsemantic-version-java']=(_s,_l)
_s,_l=REVIEW['rclone-browser']
REVIEW['rclone-browser']=('Enkelt plattformsoberoende GUI för rclone',_l.replace('grafiskt gränssnitt','grafiskt användargränssnitt (GUI)'))
_s,_l=REVIEW['plantuml']
REVIEW['plantuml']=(_s,_l.replace(P+' PlantUML kan också',N+' PlantUML kan också'))
_s,_l=REVIEW['rclone-browser']
REVIEW['rclone-browser']=(_s,wrap('Det här är ett grafiskt användargränssnitt (GUI) för rclone, ett program för att synkronisera filer och kataloger mellan det lokala filsystemet och en mängd kommersiella molnlagringstjänster.'))
