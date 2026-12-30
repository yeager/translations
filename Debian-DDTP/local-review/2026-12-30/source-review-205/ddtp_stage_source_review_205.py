#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 205."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-205.json'
SOURCE_HASH='fdab80ccb88d145c1db2c6ac467539aa053871e2f7acc50c56231a846225f640'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'liblangtag-gobject0': (
  'bibliotek för åtkomst till språktaggar',
  ['liblangtag är ett gränssnittsbibliotek för att komma åt och hantera taggar som identifierar språk enligt RFC 5646.'],
  'Språktaggar, gränssnittsbibliotek och RFC 5646 är bevarade.'),
 'r-cran-pan': (
  'multipel imputering för multivariata panel- eller klusterdata',
  ['Paketet tillhandahåller funktioner och exempel för maximum likelihood-skattning för generaliserade linjära blandade modeller och Gibbs-sampling för multivariata linjära blandade modeller med ofullständiga data, enligt Schafer JL (1997) "Imputation of missing covariates under a multivariate linear mixed model". Technical report 97-04, Dept. of Statistics, The Pennsylvania State University.'],
  'Skattningsmetoder, modelltyper och referensuppgifter har jämförts. Publikationens titel är bevarad.'),
 'r-cran-poorman': (
  'återskapande av dplyr utan externa beroenden',
  ['Återskapar centrala funktioner i dplyr och det bredare tidyverse med enbart base.'],
  'dplyr, tidyverse och base är bevarade som paketnamn.'),
 'r-cran-psychotree': (
  'rekursiv partitionering baserad på psykometriska modeller',
  ['Rekursiv partitionering baserad på psykometriska modeller med den allmänna MOB-algoritmen (från paketet partykit) för att skapa Bradley–Terry-träd, Rasch-träd, betygsskaleträd, träd med partiell poäng och MPT-träd, träd för 1PL-, 2PL-, 3PL- och 4PL-modeller samt generaliserade modeller med partiell poäng.'],
  'MOB, partykit, samtliga trädtyper och modellbeteckningar återges.'),
 'r-cran-tsp': (
  'infrastruktur för problemet med handelsresande',
  ['Grundläggande infrastruktur och några algoritmer för problemet med handelsresande (TSP). Paketet innehåller några enkla algoritmer och ett gränssnitt till Concordes TSP-lösare och dess implementation av Chained-Lin-Kernighan-heuristiken. Koden för själva Concorde ingår inte i paketet och måste hämtas separat. Hahsler och Hornik (2007) <doi:10.18637/jss.v023.i02>.'],
  'Concorde, heuristiken, separat kod och DOI återges.'),
 'r-cran-uroot': (
  'tester av enhetsrötter i säsongsbetonade tidsserier för GNU R',
  ['Test av säsongsbundna enhetsrötter och säsongsstabilitet. P-värden baserade på responsyteregressioner finns för båda testerna. P-värden baserade på bootstrap finns för tester av säsongsbundna enhetsrötter. En parallell implementation av bootstrap-metoden kräver en CUDA-kompatibel GPU med beräkningskapacitet >= 3.0. Annars används en felsökningsversion helt skriven i R.'],
  'Båda testtyperna, p-värden, CUDA-kravet och alternativet i R återges.'),
 'r-cran-vioplot': (
  'verktygslåda för violindiagram i GNU R',
  ['Violindiagram används för att rita numeriska data. Ett violindiagram är en kombination av ett låddiagram och ett kärntäthetsdiagram. Det utgår från ett låddiagram och lägger sedan till ett roterat kärntäthetsdiagram på vardera sidan.'],
  'Diagramtyperna och placeringen av täthetsdiagrammen återges med svenska termer.'),
 'snapserver': (
  'Snapcast-server',
  ['Snapcast är en klient-serverbaserad ljudspelare för flera rum där alla klienter är tidssynkroniserade med servern för att spela upp helt synkroniserat ljud. Det är ingen fristående spelare utan ett tillägg som gör din befintliga ljudspelare till en Sonos-liknande lösning för flera rum.',
   'Serverns ljudingång är ett namngivet rör, `/tmp/snapfifo`. Alla data som matas in i filen skickas till de anslutna klienterna. Ett av de mest generella sätten att använda Snapcast är tillsammans med Music Player Daemon eller Mopidy, som kan konfigureras att använda ett namngivet rör som ljudutgång.'],
  'Klienter, synkronisering, namngivet rör och sökväg samt båda ljudspelarna är bevarade.'),
 'dh-make': (
  'verktyg som omvandlar källkodsarkiv till Debians paketkällkod',
  ['Med detta paket kan du omvandla ett vanligt källkodspaket (från uppströmsprojektet) till ett format som gör det möjligt att bygga Debianpaket.',
   'När du har svarat på några frågor ger dh_make dig en uppsättning mallar som efter några mindre ändringar gör det möjligt att skapa ett Debianpaket.'],
  'Källkodsformatet, frågorna, mallarna och kommandot dh_make återges.'),
 'python3-django-haystack': (
  'modulär sökning för Django (Python-version)',
  ['Haystack tillhandahåller modulär sökning för Django. Ett enhetligt och välbekant API gör det möjligt att ansluta olika sökmoduler, exempelvis Solr, Elasticsearch, Whoosh och Xapian, utan att ändra koden.',
   'Det fungerar tillsammans med tredjepartsappar utan ändringar i källkoden och stöder avancerade funktioner som fasettering, More Like This, markering, geografisk sökning och stavningsförslag.',
   'Detta paket innehåller bibliotekets Python 3-version.'],
  'Sökmoduler, tredjepartsappar, avancerade funktioner och Python-version är bevarade.'),
 'python3-jupyter-console': (
  'terminalklient för Jupyter (Python 3)',
  ['Ett terminalbaserat konsolgränssnitt för Jupyter-kärnor, liknande IPython men med stöd för kärnor för andra språk än Python.',
   'Detta paket installerar biblioteket för Python 3.'],
  'Terminalgränssnittet, Jupyter-kärnor, IPython och stödet för andra språk återges.'),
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
