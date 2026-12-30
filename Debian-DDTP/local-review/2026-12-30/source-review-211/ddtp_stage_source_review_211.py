#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 211."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-211.json'
SOURCE_HASH='0484aa63b7bc9d7530a10b6f0a308db4b4adee42764c9860c6bb19f5b1f50502'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'r-cran-seqinr': (
  'hämtning och analys av biologiska sekvenser',
  ['Explorativ dataanalys och datavisualisering för biologiska sekvensdata (DNA och protein). Seqinr innehåller verktyg för hantering av sekvensdata i ACNUC-systemet, som beskrivs i Gouy, M. et al. (1984) Nucleic Acids Res. 12:121-127 <doi:10.1093/nar/12.1Part1.121>.'],
  'ACNUC och den bibliografiska referensen, inklusive DOI, är bevarade.'),
 'r-cran-sjlabelled': (
  'verktygsfunktioner för etiketterade data i GNU R',
  ['En samling funktioner för etiketterade data, såsom läsning och skrivning av data mellan R och statistikprogram som SPSS, SAS och Stata samt arbete med etiketterade data. Funktionerna gör det enkelt att hämta, ange eller ändra attribut för värde- och variabeletiketter, konvertera etiketterade vektorer till faktorer eller numeriska vektorer och vice versa samt hantera flera angivna värden för saknade data.'],
  'Programnamn, etikettattribut, konverteringar och saknade värden återges.'),
 'r-cran-mlr': (
  'maskininlärning i R',
  ['Gränssnitt till ett stort antal klassificerings- och regressionstekniker, inklusive maskinläsbara parameterbeskrivningar. Det finns också en experimentell utökning för överlevnadsanalys, klustring och allmän, exempelspecifik kostnadskänslig inlärning. Generisk omsampling omfattar korsvalidering, bootstrap och delsampling. Hyperparametrar kan trimmas med moderna optimeringstekniker för problem med ett eller flera mål. Filter- och omslagsmetoder för variabelurval ingår. Grundläggande inlärningsalgoritmer utökas med vanliga operationer inom maskininlärning, inklusive stöd för enkel nästlad omsampling. De flesta operationer kan parallelliseras.'],
  'Klassificering, regression, omsampling, trimning och parallellisering återges.'),
 'r-cran-tgp': (
  'Bayesianska Gaussprocessmodeller med träd för GNU R',
  ['Bayesiansk icke-stationär, semiparametrisk olinjär regression och försöksplanering med Gaussprocesser i trädstruktur (GP) och övergångar till den begränsande linjära modellen (LLM). Specialfall omfattar Bayesianska linjära modeller, CART, linjära modeller i trädstruktur, stationära separerbara och isotropa GP samt GP-modeller med ett enda index. Funktioner för att rita diagram i 1-d och 2-d med projektioner och snitt samt för att rita träd finns för visualisering av utdata av klassen tgp. Känslighetsanalys och modeller med flera upplösningar stöds. Funktioner för sekventiell försöksplanering och adaptiv sampling ingår också, inklusive ALM, ALC och förväntad förbättring. Den sistnämnda stöder derivatafri optimering av brusiga svartlådefunktioner.'],
  'Modelltyper, diagram, ALM, ALC och förväntad förbättring återges.'),
 'r-cran-zeallot': (
  'multipel tilldelning, uppackning och destrukturering i GNU R',
  ['Tillhandahåller operatorn %<-% för multipel tilldelning, uppackning och destrukturering i R. Operatorn packar upp högerledet i en tilldelning till flera värden och tilldelar dem till variabler i vänsterledet.'],
  'Operatorn %<-% är oförändrad och dess riktning och funktion återges.'),
 'rdate': (
  'ställ in systemdatum från en fjärrvärd med nätverkstidsprotokoll',
  ['OpenRdate, openrdate eller rdate visar och ställer in lokalt datum och klockslag från värdnamnet eller adressen som anges som argument. Tidskällan kan vara en RFC 868 TCP-server, vanligen implementerad som en inbyggd tjänst i inetd(8), eller en SNTP/NTP-server enligt RFC 5905. Som standard använder rdate RFC 868 TCP.',
   'OpenRdate stöder IPv4- och IPv6-protokollen.'],
  'Programnamn, RFC-nummer, standardprotokoll och IP-versioner återges.'),
 'autocutsel': (
  'håll X-klippbordet och klippbufferten synkroniserade',
  ['Programmet följer ändringar i serverns klippbuffert och klippbordsselektion. När klippbordet ändras uppdateras klippbufferten. När klippbufferten ändras tar programmet över klippbordsselektionen. Klippbufferten och klippbordsselektionen är alltid synkroniserade. Med en VNC-klient synkroniseras Windows klippbord och serverns klippbuffert, så att alla tre klippborden hålls synkroniserade. När du kopierar text i Windows uppdateras klippbufferten och klippbordsselektionen. När du kopierar text på servern med antingen klippbufferten eller klippbordsselektionen uppdateras alltid Windows klippbord.'],
  'Alla tre lagringsplatser och båda kopieringsriktningarna återges.'),
 'cherrytree': (
  'program för hierarkiska anteckningar',
  ['CherryTree är ett program för hierarkiska anteckningar med stöd för formaterad text, syntaxmarkering, bildhantering, hyperlänkar, import och export i flera format samt flera språk och annat.'],
  'Samtliga angivna funktioner och programnamnet återges.'),
 'workrave-data': (
  'verktyg för att förebygga belastningsskador (datafiler)',
  ['Workrave hjälper till med återhämtning från och förebyggande av belastningsskador vid upprepade rörelser (RSI). Programmet påminner dig ofta om att ta mikropauser och vilopauser och begränsar användningen till din dagliga gräns.',
   'Det innehåller ett program för systembrickan som fungerar med GNOME och KDE och har nätverksfunktioner för att övervaka din aktivitet även om du växlar mellan olika datorer i arbetet.',
   'Workrave har många fler konfigurationsalternativ än andra liknande verktyg.',
   'Detta paket innehåller de nödvändiga datafiler som är gemensamma för alla arkitekturer.'],
  'RSI, pauser, nätverksfunktioner, konfiguration och datafiler återges.'),
 'firefox-esr-l10n-gu-in': (
  'gujaratiskt språkpaket för Firefox ESR (Indien)',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till gujarati (Indien).'],
  'Gujarati, Indien och Firefox ESR återges.'),
 'firefox-esr-l10n-mr': (
  'marathiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till marathi.'],
  'Marathi och Firefox ESR återges.'),
 'firefox-esr-l10n-pa-in': (
  'panjabiskt språkpaket för Firefox ESR (Indien)',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till panjabi (Indien).'],
  'Panjabi, Indien och Firefox ESR återges.'),
 'firefox-esr-l10n-si': (
  'singalesiskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till singalesiska.'],
  'Singalesiska och Firefox ESR återges.'),
 'firefox-esr-l10n-ta': (
  'tamilskt språkpaket för Firefox ESR',
  ['Firefox ESR är en kraftfull, utbyggbar webbläsare med stöd för modern webbapplikationsteknik.',
   'Detta paket innehåller lokaliseringen av Firefox ESR till tamil.'],
  'Tamil och Firefox ESR återges.'),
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
