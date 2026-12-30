#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 214."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-214.json'
SOURCE_HASH='5b29a669312badb47cd8505ce649d922504d2da7a142a707a5548f4d8d7e0dc2'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'firefox-esr-l10n-sq': (
  'albanskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till albanska.'],
  'Albanska och Firefox ESR återges.'),
 'firefox-esr-l10n-te': (
  'teluguspråkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till telugu.'],
  'Telugu och Firefox ESR återges.'),
 'python3-django-hyperkitty': (
  'webbgränssnitt för GNU Mailman3-arkiv',
  ['Django-appen HyperKitty tillhandahåller ett webbgränssnitt för att komma åt och hantera GNU Mailman3-arkiv. Gränssnittet använder Django och kräver viss konfiguration.'],
  'HyperKitty, Django, Mailman3 och konfigurationskravet återges.'),
 'fscrypt': (
  'verktyg för att hantera kryptering av Linux-filsystem',
  ['fscrypt är ett högnivåverktyg för hantering av kryptering av Linux-filsystem. Det hanterar metadata, nyckelgenerering, nyckelomslag och PAM-integration samt tillhandahåller ett enhetligt gränssnitt för att skapa och ändra krypterade kataloger.',
   'För att använda fscrypt måste filsystemet ha kryptering aktiverad och kärnan ha stöd för läsning från och skrivning till filsystemet. För närvarande stöder ext4, F2FS och UBIFS kryptering av Linux-filsystem. Ext4 har haft stöd sedan v4.1, F2FS fick stöd i v4.2 och UBIFS i v4.10. Andra filsystem kan få stöd för inbyggd kryptering i framtiden.'],
  'Funktioner, förutsättningar, filsystem och samtliga kärnversioner återges.'),
 'g++-mingw-w64-x86-64-posix': (
  'GNU C++-kompilator för MinGW-w64, Win64/POSIX',
  ['MinGW-w64 tillhandahåller en utvecklings- och körningsmiljö för 32- och 64-bitars Windows-program (x86 och x64) med Windows API och GNU Compiler Collection (gcc).',
   'Detta paket innehåller C++-kompilatorn med stöd för korskompilering till 64-bitars MinGW-w64-mål med POSIX-trådmodellen.'],
  'Arkitekturer, Windows API, gcc och POSIX-trådmodellen är bevarade.'),
 'python3-i3ipc': (
  'Python-bibliotek för att styra i3wm och sway',
  ['i3ipc-python är ett Python-bibliotek för att styra i3 och sway. Projektet är avsett för allmän skriptning och för program som samverkar med fönsterhanteraren, såsom generatorer för statusrader, meddelandedemoner och fönsterpagers.'],
  'i3 och sway har bevarats som programnamn och användningsområdena återges.'),
 'gir1.2-farstream-0.2': (
  'kommunikationsramverk för ljud och video – GObject-introspektion',
  ['Farstream-projektet syftar till att skapa ett ramverk för alla kända protokoll för ljud- och videokonferenser. Det erbjuder dels ett generiskt API för att skriva insticksmoduler för olika strömningsprotokoll, dels ett API för klienter som använder dessa moduler.',
   'Det kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.'],
  'Farstream, GObject, båda API-typerna och GIRepository återges.'),
 'r-cran-batchjobs': (
  'batchberäkning i GNU R',
  ['Detta GNU R-paket tillhandahåller varianter av Map, Reduce och Filter för att skapa jobb på batchsystem som PBS/Torque, LSF, SLURM och Sun Grid Engine. System med flera kärnor och SSH stöds också. Mer information finns på projektets webbsida.'],
  'Funktionsnamn och samtliga systemnamn är bevarade.'),
 'r-cran-batchtools': (
  'GNU R-verktyg för beräkning på batchsystem',
  ['Paketet efterträder BatchJobs och BatchExperiments och tillhandahåller en parallell implementation av Map-funktionen för högpresterande datorsystem som hanteras av schemaläggarna IBM Spectrum LSF OpenLava, Univa Grid Engine/Oracle Grid Engine, Slurm, TORQUE/PBS eller Docker Swarm.',
   'Lägen för flera kärnor och socklar gör det möjligt att parallellisera på lokala maskiner. Flera maskiner kan kopplas samman via SSH till ett tillfälligt kluster. Paketet tillhandahåller också en abstraktionsmekanism för att definiera storskaliga datorexperiment på ett välorganiserat och reproducerbart sätt.'],
  'Föregångare, schemaläggare, lokala lägen, SSH och reproducerbarhet återges.'),
 'r-cran-brms': (
  'Bayesianska regressionsmodeller med Stan i GNU R',
  ['Anpassa Bayesianska generaliserade (icke-)linjära flervariata flernivåmodeller med Stan för fullständig Bayesiansk inferens. Ett brett spektrum av fördelningar och länkfunktioner stöds. Användaren kan bland annat anpassa linjära, robusta linjära, räkne-, överlevnads-, svarstids-, ordinala, nollinflaterade och hurdle-modeller samt egna blandningsmodeller i ett flernivåsammanhang. Ytterligare alternativ omfattar icke-linjära och mjuka termer, autokorrelationsstrukturer, censurerade data och metaanalytiska standardfel. Alla parametrar i responsfördelningen kan dessutom prediceras för att utföra distributionsregression. Specifikationerna av priorfördelningar är flexibla och uppmuntrar uttryckligen användare att tillämpa fördelningar som återspeglar deras faktiska antaganden. Modellanpassningen kan enkelt bedömas och jämföras med posteriorprediktiva kontroller och korsvalidering där en observation lämnas ute i taget.'],
  'Modelltyper, priorer, distributionsregression och båda utvärderingsmetoderna återges.'),
 'libnl-cli-3-200': (
  'bibliotek för netlink-socklar – kommandoradshjälpare',
  ['Biblioteket är avsett för program som hanterar netlink-socklar. Det tillhandahåller ett gränssnitt för råa netlink-meddelanden och olika familjespecifika netlink-gränssnitt.',
   'Bibliotek för kommandoradshjälpare i libnl-utils.'],
  'Netlink, råa meddelanden, familjegränssnitt och libnl-utils återges.'),
 'r-cran-eaf': (
  'diagram för den empiriska uppnåelsefunktionen',
  ['Beräkning och visualisering av den empiriska uppnåelsefunktionen (EAF) för analys av slumpmässiga mängder vid flerkriterieoptimering. M. López-Ibáñez, L. Paquete och T. Stützle (2010) <doi:10.1007/978-3-642-02538-9_9>.'],
  'EAF, flerkriterieoptimering och bibliografiska uppgifter inklusive DOI återges.'),
 'r-cran-epir': (
  'verktyg för analys av epidemiologiska data',
  ['Verktyg för analys av epidemiologiska data och övervakningsdata. De omfattar funktioner för direkt och indirekt justering av mått på sjukdomsfrekvens, kvantifiering av associationsmått utifrån ett eller flera strata av räknedata i en korstabell, beräkning av konfidensintervall kring skattningar av incidensrisk och incidensfrekvens samt beräkning av urvalsstorlekar för tvärsnitts-, fallkontroll- och kohortstudier. Övervakningsverktygen omfattar funktioner för att beräkna lämpliga urvalsstorlekar för representativa 1- och 2-stegsundersökningar av sjukdomsfrihet, skatta övervakningssystemets känslighet och stödja analyser med scenarioträdsmodellering.'],
  'Epidemiologiska mått, studiedesigner och övervakningsfunktioner återges.'),
 'r-cran-fauxpas': (
  'hjälpfunktioner för HTTP-fel i GNU R',
  ['Hjälpfunktioner för HTTP-fel. Det finns metoder för allmän hantering av HTTP-fel och separata metoder för varje HTTP-statuskod, både via kodnummer och beskrivande namn. Beteendet kan ställas in för att avbryta, visa ett meddelande eller varna. En egen whisker-mall kan användas för att konfigurera statuskod, kort beskrivning och utförligt meddelande. Integration med crul, curl och httr stöds för närvarande.'],
  'HTTP-statuskoder, felbeteenden, whisker och integrationsnamnen är bevarade.'),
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
