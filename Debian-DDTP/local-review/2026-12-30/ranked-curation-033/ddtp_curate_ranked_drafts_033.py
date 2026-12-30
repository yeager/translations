#!/usr/bin/env python3
"""Compare ranked drafts with the complete English descriptions."""
import json,re,textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
# Translations compared against the full source descriptions.
T={
'libavcodec-extra63':('FFmpeg-bibliotek med ytterligare avkodare och kodare för ljud- och videokodekar',[
'FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, koda om, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från mycket gamla och ovanliga format till de allra senaste.',
'Detta bibliotek tillhandahåller ett generellt ramverk för kodning och avkodning och innehåller flera avkodare och kodare för ljud-, video- och undertextströmmar samt flera filter för bitströmmar.',
'DEN_DELade',
'Detta paket ersätter paketet libavcodec63 och innehåller följande ytterligare kodekar:\n  * ARIB STD-B24-textning (undertextavkodare)\n  * OpenCORE Adaptive Multi-Rate (AMR) med smalt band (kodare och avkodare)\n  * OpenCORE Adaptive Multi-Rate (AMR) med brett band (avkodare)\n  * Android VisualOn Adaptive Multi-Rate (AMR) med brett band (kodare)',
'Eftersom detta paket länkar till bibliotek som är licensierade under Apache License 2.0 distribueras de resulterande binärfilerna under GPL version 3 eller senare.']),
'libqt6quick3d6':('Qt 6 Quick 3D-bibliotek',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller Qt 6 Quick 3D-biblioteket.']),
'libpyside6-py3-6.11':('Python-bindningar för Qt 6 – grundfiler',[
'PySide6 tillhandahåller Python-bindningar för ramverket Qt 6.x.',
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller de Python 3-grundfiler som används av alla moduler.']),
'linguist-qt6':('Qt 6 Linguist',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.\nQt Linguist är ett verktyg för att lägga till översättningar i Qt-program.']),
'qt6-documentation-tools':('Dokumentationsverktyg för Qt 6',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Detta paket innehåller verktyg som qtattributionsscanner och qhelpgenerator.',
'qtattributionsscanner är ett kommandoradsverktyg som söker efter qt_attribution.json-filer i källkoden och skapar JSON- eller qdoc-filer som beskriver upphovsrättsangivelser för tredjepartskod.',
'qhelpgenerator paketerar HTML-dokumentation som skapats av qdoc i .qch-filer.']),
'python3-partd':('Nyckel-värdelagring med möjlighet att lägga till data i Python 3',[
'Nyckel-värdelager för bytevärden som kan byggas på',
'  - Partd lagrar nyckel-värdepar.\n  - Värdena är råa byte.\n  - Data kan läggas till befintliga värden.',
'Partd lämpar sig särskilt väl för omblandningsoperationer.',
'Detta är Python 3-versionen.']),
'skanpage':('Skanning och lagring av dokument och bilder med flera sidor',[
'Skanpage är ett enkelt skanningsprogram för att skanna och spara dokument och bilder med flera sidor.',
'Funktioner:',
'  - Skanning från flatbädds- och dokumentmatarskannrar\n  - Inställningsbara alternativ för skannern\n  - Omordning, rotation och borttagning av skannade sidor\n  - Lagring i flersidiga PDF-dokument och bildfiler']),
'python3-peewee':('Enkel ORM för PostgreSQL, MySQL och SQLite – Python 3',[
'Peewee är en enkel och liten ORM. Den har få men uttrycksfulla begrepp, vilket gör den lätt att lära sig och intuitiv att använda.',
'  * En liten och uttrycksfull ORM\n  * Skriven i Python med stöd för version 3.2 och senare.\n  * Inbyggt stöd för SQLite, MySQL och PostgreSQL. Många tillägg finns, bland annat hstore, JSON och arrayer för PostgreSQL, fulltextsökning för SQLite och schemamigreringar.',
'Detta är Python 3-paketet.']),
'libqt6networkauth6':('Qt 6 NetworkAuth-bibliotek',[
'Qt är ett plattformsoberoende ramverk för C++-program. En av Qts främsta egenskaper är dess omfattande uppsättning widgetar som tillhandahåller grundläggande grafisk funktionalitet.',
'Qt Network Authorization tillhandahåller API:er som gör det möjligt för Qt-program att få begränsad åtkomst till konton på nätet och HTTP-tjänster utan att användarnas lösenord röjs.',
'Detta paket innehåller Qt 6 NetworkAuth-biblioteken.'])
}
T['libavcodec-extra63'][1][2]='Den gemensamma arkitekturen tillhandahåller olika tjänster, från in- och utmatning av bitströmmar till DSP-optimeringar. Den lämpar sig för att implementera robusta och snabba kodekar samt för experiment.'
T.update({
'hyprland':('Dynamisk kaklad Wayland-kompositor',[
'Hyprland är en helt fristående, dynamiskt kaklande Wayland-kompositor som också lägger vikt vid utseendet.',
'Det erbjuder de senaste Wayland-funktionerna, omfattande anpassningsmöjligheter, visuella effekter, kraftfulla insticksmoduler, enkel IPC och många andra bekvämligheter. Några av funktionerna är:',
'  - Visuella effekter som tonade kanter, oskärpa, animationer och skuggor\n  - Många anpassningsmöjligheter\n  - Helt fristående, utan wlroots, libweston, kwin eller mutter\n  - Anpassade Bézierkurvor för animationer\n  - Kraftfullt stöd för insticksmoduler\n  - Inbyggd hanterare för insticksmoduler\n  - Stöd för bildrivning för bättre spelprestanda\n  - Konfigurationen läses om direkt när den sparas\n  - Helt dynamiska arbetsytor\n  - Två inbyggda layouter och fler som insticksmoduler\n  - Globala tangentbindningar skickas vidare till valda program\n  - Kaklade, pseudokaklade, flytande fönster och helskärmsfönster\n  - Särskilda arbetsytor (scratchpads)\n  - Fönstergrupper med flikar\n  - Kraftfulla regler för fönster, bildskärmar och lager\n  - Socketbaserad IPC\n  - Inbyggt stöd för inmatningsmetoder och inmatningspaneler']),
'mediainfo-gui':('Grafiskt verktyg för information om ljud- och videofiler',[
'MediaInfo är ett verktyg för att hämta teknisk information och andra metadata om ljud- och videofiler.',
'Exempel på information som MediaInfo kan hämta från mediefiler är:\n  - Allmänt: titel, författare, regissör, album, spårnummer, datum, längd med mera\n  - Video: kodek, bildförhållande, bildfrekvens, bithastighet med mera\n  - Ljud: kodek, samplingsfrekvens, kanaler, språk, bithastighet med mera\n  - Text: undertextens språk\n  - Kapitel: antal kapitel och kapitellista',
'MediaInfo stöder följande format:\n  - Video: MKV, OGM, AVI, DivX, WMV, QuickTime, Real, MPEG-1, MPEG-2, MPEG-4, DVD (VOB) med flera\n  - Videokodekar: DivX, XviD, MSMPEG4, ASP, H.264, AVC med flera\n  - Ljud: OGG, MP3, WAV, RA, AC3, DTS, AAC, M4A, AU, AIFF med flera\n  - Undertexter: SRT, SSA, ASS, SAMI med flera',
'Detta paket innehåller det grafiska gränssnittet.']),
'python3-psycopg-c':('PostgreSQL-databasadapter för Python 3 – binärmodul',[
'Psycopg 3 är en nyutformad PostgreSQL-databasadapter för programmeringsspråket Python.',
'Psycopg 3 är en fullständig omskrivning av Psycopg 2. Den behåller den grundläggande arkitekturen med ett omslag runt libpq och DB-API-gränssnittets utformning, men erbjuder nya funktioner för bättre samarbete med nyare versioner av Python och PostgreSQL.',
'På Python-sidan möjliggör Psycopg 3 samtidighet baserad på asyncio och statisk typning. Många förbättringar av Python-gränssnittet gör biblioteket enklare och mer idiomatiskt att använda.',
'På PostgreSQL-sidan använder Psycopg 3 serverbaserade parametrar, förberedda satser, binära parametrar och omfattande stöd för COPY-operationer.',
'Psycopg 3 erbjuder ett välbekant gränssnitt för dem som använt Psycopg 2 eller andra adaptrar för `DB-API 2.0`, men gör det möjligt att använda modernare funktioner i PostgreSQL och Python, såsom:\n  - strikt stark typning\n  - asynkront stöd\n  - bindning av parametrar på serversidan\n  - binär kommunikation\n  - god integrering av COPY-stödet\n  - direkt åtkomst till libpq-funktioner',
'Detta paket innehåller binärmodulen, som ökar operationernas prestanda.']),
'libreoffice-voikko':('Stavningskontroll, grammatikkontroll och avstavning för LibreOffice',[
'LibreOffice är en komplett kontorssvit som i stort sett kan ersätta Microsoft(R) Office.',
'Detta paket innehåller tillägget libreoffice-voikko för LibreOffice, med stavningskontroll för flera språk, grammatikkontroll och avstavning. Det använder libvoikko för alla språkliga operationer.',
'Beroende på hur libvoikko har konfigurerats stöds stavningskontroll för flera språk. Övriga funktioner är för närvarande endast tillgängliga för finska.',
'Observera att stavningskontroll, grammatikkontroll och avstavning normalt ska aktiveras automatiskt när detta paket har installerats. Om det inte sker kan du gå till inställningarna för språkhjälpmedel i LibreOffice och aktivera Voikko-komponenterna manuellt.']),
'libproj-dev':('Bibliotek för kartprojektioner – utvecklingsfiler',[
'Proj och invproj utför framåt- respektive invers transformation mellan kartografiska och kartesiska data med ett stort antal valbara projektionsfunktioner, över 100 projektioner.',
'Geod och invgeod utför geodetiska beräkningar längs storcirklar. Vid direkt beräkning bestäms slutpunktens latitud, longitud och återazimut utifrån startpunktens latitud, longitud, azimut och avståndet. Vid invers beräkning bestäms framåt- och återazimuten samt avståndet utifrån start- och slutpunkternas latituder och longituder.',
'Detta paket innehåller utvecklingsfilerna för PROJ.']),
'ffplay':('Verktyg för uppspelning av multimediefiler',[
'FFmpeg är ett ledande multimedieramverk som kan avkoda, koda, koda om, multiplexera, demultiplexera, strömma, filtrera och spela upp nästan allt som människor och maskiner har skapat. Det stöder allt från mycket gamla och ovanliga format till de allra senaste.',
'Detta paket innehåller:\n  * ffplay: en enkel mediespelare baserad på SDL och FFmpeg-biblioteken'])
})

T['libcommons-collections3-java']=('Apache Commons Collections – utökat samlings-API för Java',[
'Java Collections Framework var ett betydande tillskott i JDK 1.2. Det tillförde många kraftfulla datastrukturer som påskyndar utvecklingen av de flesta större Java-program. Sedan dess har det blivit den vedertagna standarden för hantering av samlingar i Java.',
'Commons Collections syftar till att bygga vidare på JDK-klasserna genom att tillhandahålla nya gränssnitt, implementationer och verktyg. Några av funktionerna är:',
'  * Gränssnittet Bag för samlingar med ett visst antal kopior av varje objekt\n  * BidiMap för avbildningar som kan slås upp både från värde till nyckel och från nyckel till värde\n  * MapIterator för enkel och snabb genomgång av avbildningar\n  * Transformerande dekoratorer som ändrar varje objekt när det läggs till i samlingen\n  * Sammansatta samlingar som får flera samlingar att se ut som en enda\n  * Ordnade avbildningar och mängder som behåller den ordning elementen lades till i, inklusive en LRU-baserad avbildning\n  * Referensavbildningar som låter nycklar och/eller värden samlas in av skräpsamlaren under noggrann kontroll\n  * Många jämförarimplementationer\n  * Många iteratorimplementationer\n  * Adapterklasser från arrayer och uppräkningar till samlingar\n  * Verktyg för att testa eller skapa vanliga mängdteoretiska egenskaper som union, snitt och transitiv slutning'])
short,parts=T['libavcodec-extra63']
intro,bullets=parts[3].split("\n",1)
T['libavcodec-extra63']=(short,[parts[0],parts[1],parts[2],intro,bullets,parts[4]])
short,parts=T['linguist-qt6']
T['linguist-qt6']=(short,parts[0].split("\n",1))
def formatted(parts):
 out=[]
 for p in parts:
  lines=[]
  for line in p.splitlines():
   m=re.match(r'  ([*+-]) (.*)',line)
   if m:
    lines.append(textwrap.fill(m[2],77,initial_indent='  '+m[1]+' ',subsequent_indent='    ',break_on_hyphens=False))
   else:lines.append(textwrap.fill(line,75,initial_indent=' ',subsequent_indent=' ',break_on_hyphens=False))
  out.append('\n'.join(lines))
 return '\n .\n'.join(out)
rows=[]
for r in json.loads((root/'DDTP-ranked-draft-review-input-033.json').read_text()):
 n=r['package']
 if n not in T:continue
 short,paras=T[n];long=formatted(paras)
 row={k:r[k] for k in ('package','popcon_rank','description_md5','description_id','original_short','original_long','source_sha256')}
 row.update(candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=True,
  live_source_checked=True,review_stage='yeager_local',advisory_only=True,
  review_note='Compared source paragraphs, lists, technical names and package functions; corrected Swedish wording.')
 validate(row)
 assert sha(row['original_short'],row['original_long'])==row['source_sha256']
 assert not structure_issues(row['original_long'],long),(n,structure_issues(row['original_long'],long))
 assert not issues(row),(n,issues(row))
 rows.append(row)
write_json(root/'DDTP-ranked-curated-033.json',rows)
print('Curated',len(rows))
