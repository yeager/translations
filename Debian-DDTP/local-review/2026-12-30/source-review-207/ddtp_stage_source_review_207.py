#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 207."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-207.json'
SOURCE_HASH='45b8378c793f819a1538e5761584581c26d6b19a206d23eed7f6a15bae088de5'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'r-cran-fpc': (
  'flexibla metoder för klustring',
  ['Olika metoder för klustring och klustervalidering. Fixpunktsklustring. Klustring med linjär regression. Klustring genom sammanslagning av gaussiska blandningskomponenter. Symmetriska och asymmetriska diskriminantprojektioner för att visualisera hur grupperingar skiljer sig åt. Statistik för validering av avståndsbaserad klustring, inklusive korrigerat Randindex. Standardisering av klustervalideringsstatistik med slumpmässiga klustringar och jämförelse av många klustermetoder och antal kluster utifrån denna statistik. Bedömning av stabiliteten för varje kluster. Metoder för att uppskatta antalet kluster är Calinski–Harabasz, Tibshiranis och Walthers prediktionsstyrka samt Fang och Wangs bootstrap-stabilitet. Anpassning av gaussiska och multinomiska blandningar för blandade kontinuerliga och kategoriska variabler. Variabelvis statistik för tolkning av kluster. DBSCAN-klustring. Gränssnitt till många klustermetoder i R, inklusive skattning av antalet kluster med kmeans, pam och clara. Analys av modalitet för gaussiska blandningar. För en översikt, se package?fpc.'],
  'Samtliga klustermetoder, valideringsmått, namn och R-funktioner har jämförts.'),
 'r-cran-glmmtmb': (
  'generaliserade linjära blandade modeller med Template Model Builder',
  ['Anpassa linjära och generaliserade linjära blandade modeller med olika utökningar, inklusive nollinflation. Modellerna anpassas med maximum likelihood-skattning via TMB (Template Model Builder). Slumpmässiga effekter antas vara gaussiska på den linjära prediktorns skala och integreras bort med Laplace-approximationen. Gradienter beräknas med automatisk differentiering.'],
  'Modelltyper, nollinflation, TMB, Laplace-approximation och differentiering återges.'),
 'fcitx5-chinese-addons-bin': (
  'kinesiskt tillägg för fcitx5 (binära verktyg)',
  ['För användare som skriver kinesiska med fcitx5 tillhandahåller fcitx5-chinese-addons stöd för kinesiska inmatningsmetoder med pinyin och tabeller.',
   'Detta paket innehåller de binära verktygen från fcitx5-chinese-addons.'],
  'Pinyin, tabellbaserad inmatning och paketnamnet är bevarade.'),
 'r-cran-officer': (
  'bearbetning av Microsoft Word- och PowerPoint-dokument',
  ['Få åtkomst till och bearbeta dokument i Microsoft Word-, RTF- och Microsoft PowerPoint-format från R. Paketet fokuserar på rapportering i tabellform och grafisk rapportering från R. Det tillhandahåller också två funktioner för att hämta dokumentinnehåll till dataobjekt. En uppsättning funktioner gör det möjligt att lägga till och ta bort bilder, tabeller och textstycken i nya eller befintliga dokument. Paketet kräver inga installerade Microsoft-produkter för att skriva Microsoft-filer.'],
  'Dokumentformaten, dataobjekten och funktionerna för dokumentändringar återges.'),
 'firefox-esr-l10n-ast': (
  'asturiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för moderna webbapplikationstekniker.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till asturiska.'],
  'Språket asturiska, Firefox ESR och webbläsarens funktioner återges.'),
 'r-cran-prabclus': (
  'klustring av närvaro-, frånvaro-, abundans- och multilokusgenetiska data i GNU R',
  ['Avståndsbaserade parametriska bootstrap-test för klustring med information om rumsliga grannskap. Några avståndsmått. Klustring av närvaro- och frånvarodata, abundansdata och multilokusgenetiska data för avgränsning av arter. Brusdetektering baserad på närmaste granne.'],
  'Datatyper, rumsliga grannskap, artavgränsning och brusdetektering återges.'),
 'firefox-esr-l10n-sr': (
  'serbiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för moderna webbapplikationstekniker.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till serbiska.'],
  'Språket serbiska och Firefox ESR är bevarade.'),
 'r-cran-qvcalc': (
  'kvasivarianser för faktoreffekter i statistiska modeller i GNU R',
  ['Detta GNU R-paket tillhandahåller funktioner för att beräkna kvasivarianser och tillhörande mått på approximationsfel i statistiska modeller.'],
  'Kvasivarianser och approximationsfel motsvarar källtexten.'),
 'r-cran-rsolnp': (
  'allmän icke-linjär optimering',
  ['Allmän icke-linjär optimering med metoden med förstärkta Lagrangemultiplikatorer.'],
  'Metoden med förstärkta Lagrangemultiplikatorer återges.'),
 'fpga-icestorm': (
  'verktyg för att hantera bitströmsformatet för Lattice iCE40-FPGA:er',
  ['Projektet IceStorm syftar till att dokumentera bitströmsformatet för Lattice iCE40-FPGA:er och tillhandahålla enkla verktyg för att analysera och skapa bitströmsfiler.',
   'Projektet fokuserar på kretsarna iCE40 LP/HX 1K/4K/8K. Även iCE40 UltraPlus stöds, inklusive DSP:er, oscillatorer, RGB och SPRAM. Kretsarna iCE40 LM, Ultra och UltraLite stöds ännu inte.',
   'Detta paket innehåller flera verktyg som behövs för att hantera bitströmmen.'],
  'Kretsfamiljer, stödda funktioner och begränsningar är bevarade.'),
 'r-cran-statnet.common': (
  'gemensamma R-skript och verktyg för Statnet-projektet',
  ['Icke-statistiska verktyg som används av programvaran från Statnet-projektet. De kan också vara användbara för andra.'],
  'Statnet och de icke-statistiska verktygens användning återges.'),
 'gir1.2-ical-3.0': (
  'implementation av iCalendar-biblioteket i C (GObject-introspektion)',
  ['libical är en implementation med öppen källkod av IETF:s protokoll för kalenderhantering och schemaläggning i iCalendar (RFC 2445, 2446 och 2447). Det tolkar iCal-komponenter och tillhandahåller ett C-API för att bearbeta komponenternas egenskaper, parametrar och underkomponenter.',
   'Detta paket innehåller introspektionsdata.',
   'De kan användas av paket som använder GIRepository-formatet för att generera dynamiska bindningar.'],
  'RFC-nummer, C-API, introspektionsdata och GIRepository är bevarade.'),
 'sdparm': (
  'visa och ändra parametrar för SCSI-enheter',
  ['Verktyget sdparm visar och ändrar i vissa fall parametrar för SCSI-enheter. Det kan användas för att visa och ändra parametrar på alla enheter som använder en SCSI-kommandouppsättning. Förutom SCSI-diskar omfattar sådana enheter CD/DVD-enheter oavsett transport, SCSI- och ATAPI-bandenheter samt SCSI-kapslingar.'],
  'Enhetstyperna, transportoberoendet och parameterfunktionerna återges.'),
 'aspell-pl': (
  'polsk ordbok för aspell',
  ['En polsk stavningsordbok för stavningskontrollen aspell.',
   'Den kommer från projektet http://www.sjp.pl/slownik/en/.'],
  'Språk, aspell och projektets URL är bevarade.'),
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
