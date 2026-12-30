#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 210."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-210.json'
SOURCE_HASH='ea39a16b3a2d3dbe563550ca005a4980d29f7ab138bc3eb1ff78eb085c4ad9c3'
# Short text, paragraph translations, and the source comparison.
REVIEW={
 'libcache-memcached-fast-perl': (
  'Perl-klient för memcached, skriven i C',
  ['Cache::Memcached::Fast är en Perl-klient för memcached, en minnescachedemon (http://www.danga.com/memcached/). Modulkärnan är implementerad i C och försöker minimera antalet systemanrop och undvika kopiering av nycklar och värden för att öka hastigheten. Därför är CPU-förbrukningen mycket låg.',
   'API:t är till stor del kompatibelt med Cache::Memcached, den ursprungliga klienten skriven helt i Perl. De flesta användare av originalmodulen kan börja använda den här modulen genom att installera den och lägga till "::Fast" efter det gamla namnet i sina skript.'],
  'Modulnamn, API-kompatibilitet, URL och det bokstavliga suffixet ::Fast är bevarade.'),
 'libxpp3-java': (
  'XML-pullparserbibliotek för Java',
  ['Xml Pull Parser (XPP) är en strömmande XML-pullparser för Java. Den här versionen, XPP3, efterträder XPP2 (se paketet libxpp2-java) och implementerar XmlPull-API:t (se http://www.xmlpull.org).',
   'XPP3 stöder dock för närvarande endast parsning och saknar stödet för inkrementella nodträd från XPP2.'],
  'XPP-versioner, paketnamn, API, URL och begränsningen är återgivna.'),
 'node-path-exists': (
  'kontrollera om en sökväg finns',
  ['Hjälper till att kontrollera om en sökväg finns.',
   'Node.js är en händelsebaserad JavaScript-motor på serversidan.'],
  'Sökväg och Node.js beskrivs enligt källan.'),
 'prometheus-redis-exporter': (
  'Prometheus-exportör för Valkey-mätvärden (Redis-kompatibel)',
  ['Stöder Valkey och Redis 2.x, 3.x, 4.x, 5.x, 6.x och 7.x.'],
  'Valkey, Redis, Prometheus och samtliga versionsnummer är bevarade.'),
 'python3-msrestazure': (
  'körningsbibliotek för AutoRest-genererade Python 3.x-klienter',
  ['Verktyget AutoRest genererar klientbibliotek för åtkomst till Azures REST-baserade webbtjänster. Indata till AutoRest är en specifikation som beskriver REST-API:t i Swagger-format. Detta paket innehåller en Swagger-generator för AutoRest för program i Python 3.x.'],
  'AutoRest, Azure, REST, Swagger och Python-versionen återges.'),
 'python3-django-appconf': (
  'hjälpklass för att hantera appars standardinställningar – Python 3.x',
  ['Om en app har några standardvärden som du vill referera till i appens kod utan att hela tiden upprepa dem, tillhandahåller Django-appconf en enkel hjälpklass för att implementera dessa värden.',
   'Detta paket innehåller modulen för Python 3.x.'],
  'Standardvärden, hjälpklassen och Python-versionen återges.'),
 'r-cran-base64url': (
  'snabb och URL-säker Base64-kodare och avkodare',
  ['Till skillnad från RFC3548 ersätts det 62:a tecknet ("+") med "-" och det 63:e tecknet ("/") med "_". Kodaren fyller heller inte ut strängen med avslutande "=". De kodade strängarna följer mönstret "[A-Za-z0-9_-]" och kan därför användas säkert i webbadresser och filnamn. Paketet innehåller också en enkel Base32-kodare och avkodare för skiftlägesokänsliga filsystem.'],
  'Tecken, reguljärt uttryck, utfyllnad och Base32 är exakt återgivna.'),
 'r-cran-broom.mixed': (
  'metoder för att strukturera blandade modeller i GNU R',
  ['Omvandla anpassade objekt från olika R-paket för blandade modeller till strukturerade dataramar enligt principerna i paketet broom. Paketet tillhandahåller tre S3-generiska funktioner för varje modell. tidy() sammanfattar modellens statistiska resultat, såsom regressionskoefficienter. augment() lägger till kolumner i ursprungsdata, såsom prediktioner, residualer och klustertilldelningar. glance() ger en sammanfattning på en rad av statistiken på modellnivå.'],
  'De tre funktionsnamnen och deras skilda resultat återges utan översättning av identifierare.'),
 'r-cran-chk': (
  'kontrollera funktionsargument som användaren anger',
  ['För utvecklare som vill kontrollera funktionsargument från användare. Det är utformat för att vara enkelt, snabbt och anpassningsbart. Felmeddelandena följer tidyverses stilguide.'],
  'Argumentkontroll och tidyverses stilguide återges.'),
 'r-cran-extradistr': (
  'ytterligare univariata och multivariata fördelningar',
  ['Täthetsfunktioner, fördelningsfunktioner, kvantilfunktioner och slumpgenerering för ett antal univariata och multivariata fördelningar. Paketet implementerar följande fördelningar: Bernoulli, beta-binomial, beta-negativ binomial, beta prime, Bhattacharjee, Birnbaum–Saunders, bivariat normal, bivariat Poisson, kategorisk, Dirichlet, Dirichlet-multinomial, diskret gamma, diskret Laplace, diskret normal, diskret likformig, diskret Weibull, Fréchet, gamma-Poisson, generaliserad extremvärdesfördelning, Gompertz, generaliserad Pareto, Gumbel, halv-Cauchy, halvnormal, halv-t, Huber-täthet, invers chi-två, invers gamma, Kumaraswamy, Laplace, läges-skala-t, logaritmisk, Lomax, multivariat hypergeometrisk, multinomial, negativ hypergeometrisk, icke-standardiserad beta, normalblandning, Poissonblandning, Pareto, potens, omparameteriserad beta, Rayleigh, förskjuten Gompertz, Skellam, slash, triangulär, trunkerad binomial, trunkerad normal, trunkerad Poisson, Tukey lambda, Wald, nollinflaterad binomial, nollinflaterad negativ binomial och nollinflaterad Poisson.'],
  'Alla namngivna fördelningar har jämförts med källan i ursprunglig ordning.'),
 'r-cran-factominer': (
  'multivariat explorativ dataanalys och datautvinning',
  ['Explorativa dataanalysmetoder för att sammanfatta, visualisera och beskriva datamängder. De viktigaste huvudkomponentmetoderna finns tillgängliga, inklusive de med störst användningsområde. Huvudkomponentanalys (PCA) används för kvantitativa variabler, korrespondensanalys (CA) och multipel korrespondensanalys (MCA) för kategoriska variabler och multipel faktoranalys när variablerna är strukturerade i grupper. Även hierarkisk klusteranalys ingår. F. Husson, S. Le och J. Pages (2017).'],
  'PCA, CA, MCA, faktoranalys, klusteranalys och referensnamn återges.'),
 'r-cran-ggeffects': (
  'skapa strukturerade dataramar med marginella effekter för ggplot i GNU R',
  ['Beräkna marginella effekter vid medelvärdet eller genomsnittliga marginella effekter från statistiska modeller och returnera resultatet som strukturerade dataramar. Dessa kan användas direkt med paketet ggplot2. Marginella effekter kan beräknas för många olika modeller. Även interaktionstermer, splines och polynomtermer stöds. De två huvudfunktionerna är ggpredict() och ggaverage(), men det finns också praktiska omslagsfunktioner, särskilt för polynom och interaktioner. En generisk plot()-metod ritar resultaten med ggplot2.'],
  'Funktionsnamnen ggpredict(), ggaverage() och plot() samt ggplot2 är bevarade.'),
 'r-cran-nnls': (
  'icke-negativ minsta kvadratmetod för GNU R (Lawson–Hanson)',
  ['Ett R-paket med Lawson–Hansons implementation av en algoritm för minsta kvadratmetoden med icke-negativa koefficienter (NNLS). Det tillåter också en kombination av icke-negativa och icke-positiva begränsningar.'],
  'Lawson–Hanson, NNLS och båda typerna av begränsningar återges.'),
 'r-cran-parallelmap': (
  'enhetligt gränssnitt till bakändar för parallellisering i GNU R',
  ['Ett enhetligt ramverk för parallellisering med flera bakändar, avsett för intern användning i paket och för interaktiv användning. Huvudoperationen är en parallell map-operation över listor. Lokalt läge, multicore, mpi och BatchJobs stöds. Parallelloperationen kan märkas med ett nivånamn som användaren senare kan välja för att aktivera parallell körning av just den operationen.'],
  'Bakändarna och nivånamnets funktion återges.'),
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
