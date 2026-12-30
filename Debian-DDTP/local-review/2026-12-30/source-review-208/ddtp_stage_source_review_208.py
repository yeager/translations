#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 208."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-208.json'
SOURCE_HASH='695a49f966a91c6568967a7525b786be08895257826f2fcbb61c4e8d0b3741b9'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'kcachegrind': (
  'visualiseringsverktyg för profileraren Valgrind',
  ['KCachegrind visualiserar profileringsdata som genereras av calltree, ett verktyg för minnesprofilering i Valgrind. Alla körbara program kan profileras med calltree utan omkompilering, även flertrådade program, delade bibliotek och insticksmoduler.',
   'För att visualisera utdata från andra profileringsverktyg än Valgrind finns flera konverterare i paketet kcachegrind-converters.',
   'Detta paket ingår i modulen KDE Software Development Kit.'],
  'Calltree, profileringsdata, programtyper och konverterarpaketet återges.'),
 'libglm-dev': (
  'C++-bibliotek för matematik med OpenGL GLSL-typer',
  ['OpenGL Mathematics (GLM) är ett C++-matematikbibliotek för grafikprogram som består enbart av headerfiler och bygger på specifikationen OpenGL Shading Language (GLSL).',
   'GLM tillhandahåller klasser och funktioner med samma namngivningskonventioner och funktionalitet som GLSL, så att den som kan GLSL även kan använda GLM i C++.',
   'Projektet är inte begränsat till GLSL-funktioner. Ett tilläggssystem baserat på GLSL:s konventioner för tillägg ger utökade möjligheter som matristransformationer, kvaternioner, datapackning, slumptal och brus.',
   'Biblioteket fungerar med OpenGL och kan även samverka med andra tredjepartsbibliotek och SDK:er. Det lämpar sig för programvarurendering med strålspårning eller rasterisering, bildbehandling, fysiksimuleringar och andra utvecklingssammanhang som kräver ett enkelt och lättanvänt matematikbibliotek.'],
  'Headerfiler, GLSL, tillägg och samtliga användningsområden återges.'),
 'libintellij-annotations-java': (
  'övergångspaket för libjetbrains-annotations-java',
  ['JetBrains Annotations är en uppsättning annoteringar som används som stöd för kodinspektion och för koddokumentation. Det ingår i IntelliJ IDEA Community Edition och kan bland annat användas för att annotera strängfält, lokala variabler, metodparametrar och metoder som returnerar strängar.',
   'Detta paket tillhandahåller com.intellij.annotations.jar och Maven-metadata för kompatibilitet med tidigare versioner från uppströmsprojektet.'],
  'Paketnamn, JAR-fil, Maven och annoteringarnas användning återges.'),
 'r-cran-amelia': (
  'GNU R-paket för multipel imputering av saknade data',
  ['Amelia II utför multipel imputering av saknade data i ett enda tvärsnitt, såsom en enkät, i en tidsserie, såsom variabler insamlade varje år i ett land, eller i en datamängd med både tidsserier och tvärsnitt, såsom årliga data för flera länder. Amelia II använder en bootstrap-baserad algoritm som ger i huvudsak samma resultat som standardmetoderna IP eller EMis, vanligen är betydligt snabbare än befintliga metoder och kan hantera många fler variabler.',
   'Programmet utvidgar också befintliga metoder genom att tillåta trender i tidsserier över observationer inom en tvärsnittsenhet och a priori-fördelningar som låter experter ange sina antaganden om värdena i saknade celler. Amelia II innehåller även användbara diagnostiska mått på hur väl modellerna för multipel imputering passar. Programmet fungerar från R:s kommandorad eller via ett grafiskt gränssnitt som inte kräver kunskaper i R.'],
  'Tvärsnitt, tidsserier, bootstrap, IP, EMis, priorer och båda gränssnitten återges.'),
 'r-cran-emdbook': (
  'stödfunktioner och data för "Ecological Models and Data"',
  ['Hjälpfunktioner och datamängder för "Ecological Models and Data", en bok som presenterar maximum likelihood-skattning och relaterade ämnen för ekologer (ISBN 978-0-691-12522-0).'],
  'Boktitel, skattningsmetod och ISBN har jämförts med källan.'),
 'r-cran-enrichwith': (
  'metoder för att berika R-objekt med extra komponenter',
  ['Tillhandahåller metoden enrich() för att utöka listliknande R-objekt med ytterligare modellspecifika komponenter. Metoder finns för närvarande för objekt av klasserna family, link-glm, lm, glm och betareg. Berikade objekt behåller sin ursprungliga klass och förblir kompatibla med befintliga metoder. När ett glm-objekt berikas skapas exempelvis ett enriched_glm-objekt som också ärver från glm. Utöver standardkomponenterna innehåller enriched_glm metoder för simulering och funktioner för att beräkna score, observerade och förväntade informationsmatriser, bias av första ordningen och andra modellstorheter som densiteter, sannolikheter och kvantiler. Dessa kan utvärderas vid parametervärden som användaren anger. Paketet tillhandahåller också verktyg för att generera anpassningsbara källkodsmallar för strukturerad implementering av metoder som beräknar nya komponenter och berikar godtyckliga objekt.'],
  'Klassnamn, metoder, informationsmatriser och kodmallar återges med oförändrade identifierare.'),
 'r-cran-etm': (
  'empirisk övergångsmatris för GNU R',
  ['Detta GNU R-paket tillhandahåller en matris med övergångssannolikheter för valfri tidsinhomogen flertillståndsmodell med ändligt tillståndsrum.'],
  'Övergångssannolikheter, tidsinhomogenitet och ändligt tillståndsrum återges.'),
 'r-cran-flashclust': (
  'implementation av snabb hierarkisk klustring',
  ['En snabb implementation av hierarkisk klustring som innehåller originalkod från Fionn Murtagh.'],
  'Hierarkisk klustring och upphovspersonen är bevarade.'),
 'r-cran-flextable': (
  'funktioner för rapportering i tabellform',
  ['Använder en grammatik för att skapa och anpassa tilltalande tabeller. Följande format stöds: HTML, PDF, Typst, RTF, Microsoft Word, Microsoft PowerPoint, R Grid Graphics och patchwork. R Markdown, Quarto och paketet officer kan användas för att skapa resultatfilerna. Syntaxen är densamma oavsett vilket utdataformat användaren väljer. En uppsättning funktioner gör det möjligt att skapa och definiera cellarrangemang, lägga till huvuden eller fötter, formatera och definiera cellinnehåll med text, bilder eller båda. Paketet erbjuder också högnivåfunktioner för rapportering av statistiska modeller i tabellform och för att skapa komplexa korstabeller.'],
  'Samtliga format, cellfunktioner och rapporteringsmöjligheter återges.'),
 'r-cran-gbutils': (
  'GNU R-paket med verktyg för simulering, diagram och annat',
  ['Rita täthets- och fördelningsfunktioner med automatiskt val av lämpliga regioner. Invertera fördelningsfunktioner numeriskt för att beräkna kvantiler. Simulera reella och komplexa tal utifrån fördelningar för deras belopp och argument. Beloppen eller argumenten, eller båda, kan vid behov fixeras på nästan godtyckliga sätt. Skapa polynom från rötter angivna i kartesisk form eller polär form. Små programmeringsverktyg kan kontrollera om ett objekt är identiskt med NA, räkna positionsargument i ett anrop, beräkna snittet av fler än två mängder, kontrollera om ett argument saknar namn och beräkna grafen över S4-klasser i paket.'],
  'Numerisk invertering, komplexa tal, polynom och programmeringsverktyg återges.'),
 'r-cran-gridgraphics': (
  'rita om basgrafik i GNU R med grid-grafik',
  ['Funktioner för att omvandla en sida med diagram ritade med paketet graphics till identiska diagram ritade med paketet grid. Resultatet ser ut som det ursprungliga graphics-diagrammet men består av grid-grobs och vyportar som sedan kan bearbetas med grid-funktioner, exempelvis för att redigera grobs och återbesöka vyportar.'],
  'Paketnamnen graphics och grid samt grobs och vyportar är bevarade.'),
 'r-cran-network': (
  'klasser för relationsdata',
  ['Verktyg för att skapa och ändra nätverksobjekt. Klassen network kan representera flera typer av relationsdata och stöder godtyckliga attribut för hörn, kanter och grafer.'],
  'Relationsdata och attribut för hörn, kanter och grafer återges.'),
 'r-cran-optimparallel': (
  'parallell version av optimeringsmetoden L-BFGS-B',
  ['Tillhandahåller en parallell version av L-BFGS-B-metoden i optim(). Paketets huvudfunktion optimParallel() används på samma sätt och ger samma utdata som optim(). optimParallel() kan minska optimeringstiden avsevärt.'],
  'Metodnamnet, funktionerna och deras användning och utdata återges.'),
 'workrave': (
  'verktyg för att förebygga belastningsskador vid upprepade rörelser',
  ['Workrave hjälper till med återhämtning från och förebyggande av belastningsskador vid upprepade rörelser (RSI). Programmet påminner dig ofta om att ta mikropauser och vilopauser och begränsar användningen till din dagliga gräns.',
   'Det innehåller ett program för systembrickan som fungerar med GNOME och KDE och har nätverksfunktioner för att övervaka din aktivitet även om du växlar mellan olika datorer i arbetet.',
   'Workrave har många fler konfigurationsalternativ än andra liknande verktyg.'],
  'RSI, pauser, daglig gräns, systembricka och nätverksövervakning återges.'),
}
def main():
 if hashlib.sha256(SOURCE.read_bytes()).hexdigest()!=SOURCE_HASH:
  raise ValueError('Reviewed snapshot changed')
 with (ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  staged={r['package'] for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
  jobs=[]
  for raw in json.loads(SOURCE.read_text()):
   name=raw['package']
   if name not in REVIEW or name in staged:continue
   short,paragraphs,note=REVIEW[name]
   row=draft(dict(raw,local_short=short,local_paragraphs=paragraphs))
   if not row:
    print(name,'held by draft checks',flush=True)
    continue
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Assistentens direkta källjämförelse. '+note,
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   stage(jobs)
   for _,entry in jobs:append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
