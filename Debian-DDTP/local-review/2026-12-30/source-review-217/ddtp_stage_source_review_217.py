#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 217."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-217.json'
SOURCE_HASH='8572e2e4cebf5a90a9dae04db8d9828d50701d1faad7bc91c0ddb6f2a7d1c8aa'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'r-cran-fit.models': (
  'jämför anpassade modeller',
  ['Funktionen fit.models och dess tillhörande metoder för koefficienter, utskrift, sammanfattning och diagram fanns ursprungligen i paketet robust för att jämföra robust och klassiskt anpassade modellobjekt. Paketet fit.models syftar till att skilja denna funktion för modelljämförelse från robust och utöka den till att mer allmänt stödja anpassningsmetoder som klassiska, robusta, Bayesianska och regulariserade metoder.'],
  'fit.models, robust och de olika anpassningsmetoderna är bevarade.'),
 'r-cran-irace': (
  'itererad racing för automatisk algoritmkonfiguration',
  ['Iterated race är en utökning av metoden Iterated F-race för automatisk konfiguration av optimeringsalgoritmer. Metoden trimmar deras parametrar offline genom att hitta de lämpligaste inställningarna för en given uppsättning instanser av ett optimeringsproblem. M. López-Ibáñez, J. Dubois-Lacoste, L. Pérez Cáceres, T. Stützle och M. Birattari (2016) <doi:10.1016/j.orp.2016.09.002>.'],
  'Iterated F-race, parameterkonfiguration och referensens DOI återges.'),
 'r-cran-marginaleffects': (
  'prediktioner, jämförelser, lutningar, marginalmedelvärden och hypotestester',
  ['Beräkna och plotta prediktioner, lutningar, marginalmedelvärden och jämförelser som kontraster, riskkvoter och odds för över 100 klasser av statistiska modeller och maskininlärningsmodeller i R. Utför linjära och icke-linjära hypotestester eller ekvivalenstester. Beräkna osäkerhetsskattningar med deltametoden, bootstrap eller simuleringsbaserad inferens. Mer information finns i Arel-Bundock, Greifer och Heiss (2024) <doi:10.18637/jss.v111.i09>.'],
  'Modellklasser, jämförelser, tester, osäkerhetsmetoder och DOI återges.'),
 'r-cran-memisc': (
  'hantering av undersökningsdata och presentation av analysresultat i GNU R',
  ['Paketet tillhandahåller infrastruktur för hantering av undersökningsdata, inklusive värdeetiketter, definierbara saknade värden, omkodning av variabler, framställning av kodböcker och import av hela eller delar av SPSS- och Stata-filer. Det kan också skapa tabeller och dataramar med valfri beskrivande statistik samt nästan publiceringsklara tabeller med skattningar från regressionsmodeller. Dessa kan exporteras till LaTeX och HTML.'],
  'Datahantering, import, tabeller och exportformat återges.'),
 'r-cran-publish': (
  'formatera utdata från olika rutiner i GNU R',
  ['Paketet gör det möjligt att formatera utdata från olika rutiner för rapporter och publikationer. Hjälpfunktionerna omvandlar resultat från grundläggande statistiska analyser till nästan publiceringsklara tabeller. Det omfattar beskrivande tabeller, tabeller med resultat från logistisk regression och Cox-regression samt skogsdiagram.'],
  'Rapporter, publikationer, regressionsresultat och skogsdiagram återges.'),
 'r-cran-rcppml': (
  'Rcpp-bibliotek för maskininlärning',
  ['Snabba maskininlärningsalgoritmer, inklusive matrisfaktorisering och delande klustring för stora glesa och täta matriser.'],
  'Matrisfaktorisering, delande klustring och matristyper återges.'),
 'r-cran-rmariadb': (
  'databasgränssnitt och MariaDB-drivrutin',
  ['Implementerar ett DBI-kompatibelt gränssnitt mot databaserna MariaDB (<https://mariadb.org/>) och MySQL (<https://www.mysql.com/>).'],
  'DBI, båda databaserna och deras URL:er är bevarade.'),
 'r-cran-rrcov': (
  'skalbara robusta skattare med hög nedbrytningspunkt',
  ['Robust skattning av läge och spridning samt robust multivariat analys med hög nedbrytningspunkt.'],
  'Robust läges- och spridningsskattning samt nedbrytningspunkt återges.'),
 'python3-csscompressor': (
  'Python-port av YUI CSS Compressor – Python 3.x',
  ['Python-paketet csscompressor tillhandahåller en nästan exakt portning av YUI CSS Compressor. Det klarar alla ursprungliga enhetstester.',
   'Detta paket innehåller modulen för Python 3.x.'],
  'Paketnamn, portning, enhetstester och Python-version återges.'),
 'r-cran-venndiagram': (
  'skapa Venn- och Eulermängddiagram i hög upplösning',
  ['En samling funktioner för att skapa Venn- och Eulerdiagram i hög upplösning. Flera specialfall hanteras, inklusive skalning för två mängder och omfattande anpassning av diagrammens form och struktur.'],
  'Båda diagramtyperna, skalningen och anpassningsmöjligheterna återges.'),
 'binutils-dev': (
  'GNU-verktyg för binärfiler (utvecklingsfiler för BFD)',
  ['Detta paket innehåller headerfiler och statiska bibliotek som behövs för att bygga program som använder GNU BFD-biblioteket, en del av binutils. Observera att det inte är tillåtet att bygga Debianpaket som beror på det delade biblioteket libbfd.'],
  'BFD, statiska bibliotek och förbudet mot beroende på delat libbfd återges.'),
 'fonts-ecolier-lignes-court': (
  'skrivstilstypsnitt med réglure Seyès och små underhäng',
  ['Paketet tillhandahåller ett skrivstilstypsnitt som täcker det grundläggande latinska teckenområdet och efterliknar skrift med bläck och dopppenna. Den här versionen har réglure Seyès och små underhäng. Sådana typsnitt används ofta i undervisningen.'],
  'Réglure Seyès, teckenområde, pennstil och underhäng återges.'),
 'gtk-doc-tools': (
  'dokumentationsverktyg för GTK+',
  ['Verktygen extraherar dokumentation inbäddad i GNOME:s källkod och skapar formaterad utdata via DocBook SGML.'],
  'Källkodsextraktion, GNOME och DocBook SGML återges.'),
 'libjs-excanvas': (
  'HTML5 Canvas för Internet Explorer',
  ['Moderna webbläsare som Firefox, Safari, Chrome och Opera stöder HTML5:s canvas-tagg för kommandobaserad 2D-ritning. ExplorerCanvas ger Internet Explorer samma funktionalitet. För att använda det behöver webbutvecklare bara lägga till en enda script-tagg i sina befintliga webbsidor.'],
  'Webbläsare, canvas, 2D-ritning och script-taggen återges.'),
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
