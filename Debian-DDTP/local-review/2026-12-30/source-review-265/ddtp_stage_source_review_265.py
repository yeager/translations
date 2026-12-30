#!/usr/bin/env python3
"""Stage directly source-compared Swedish DDTP revisions from checkpoint 265."""
import fcntl, hashlib, json, time
from ddtp_queue_correct_worker import candidate_sha
from ddtp_workbench_semantic_stage import ROOT, draft, stage, append

SOURCE=ROOT/'DDTP-source-review-265.json'
SOURCE_HASH='e37a7616bea0125f2d2e9f9dcab8766355d2273b10d33f1d496b5b850ca375f6'
REVIEW={'libmojolicious-plugin-oauth2-perl': ('autentisering mot OAuth2-API:er', ['Mojolicious::Plugin::OAuth2 gör det enkelt att autentisera sig mot en OAuth2-leverantör. Det innehåller konfigurationer för några populära leverantörer, men du kan också enkelt lägga till egna.', 'Observera att OAuth2 kräver https, så du behöver det valfria Mojolicious-beroende som krävs för stöd för detta.'], 'OAuth2-leverantörer och https-beroendet återges.'), 'thunderbird-l10n-nl': ('nederländskt språkpaket för Thunderbird', ['Thunderbird är en e-postklient lämpad för fri distribution. Målet med Thunderbird är att skapa ett plattformsoberoende, fristående e-postprogram med hjälp av gränssnittsspråket XUL.', 'Detta paket innehåller lokaliseringen av Thunderbird till nederländska.'], 'Språket, XUL och programmets mål återges.'), 'node-call-bind-apply-helpers': ('hjälpfunktioner för Function call/apply/bind', ['node-call-bind-apply-helpers är en hjälpmodul som används i node-call-bind eller node-get-intrinsic.'], 'Modulnamnen och Function-metoderna återges.'), 'node-typed-array-buffer': ('hämta ArrayBuffer från en TypedArray', ['node-typed-array-buffer gör det möjligt att på ett robust sätt hämta ArrayBuffer från en TypedArray.'], 'Typnamnen och hämtningsfunktionen återges.'), 'php-amqplib': ('AMQP-protokollet implementerat i ren PHP', ['Tidigare videlalvaro/php-amqplib. Detta bibliotek är en implementation av AMQP-protokollet i ren PHP. Det har testats mot RabbitMQ.'], 'AMQP, PHP och RabbitMQ återges.'), 'libboost-mpi-dev': ('C++-gränssnitt till Message Passing Interface (MPI) – standardversion', ['Detta paket ingår i samlingen Boost C++ Libraries.', 'Boost.MPI tillhandahåller ett C++-gränssnitt till MPI som stöder moderna utvecklingssätt i C++, inklusive fullständigt stöd för användardefinierade datatyper och typer i C++-standardbiblioteket, godtyckliga funktionsobjekt för kollektiva algoritmer och användning av moderna C++-bibliotekstekniker för maximal effektivitet.', 'Detta är ett beroendepaket som beror på Debians standardversion av Boost (för närvarande 1.92).'], 'Boost.MPI, datatyper, kollektiva algoritmer och versionen återges.'), 'python3-antlr4': ('ANTLR 4.9-körningsmiljö för Python 3', ['Tillhandahåller Python 3-körningsmiljön för tolkar och lexikala analysatorer som genererats av ANTLR 4.', 'Även känd som ”antlr4-python3-runtime”.'], 'ANTLR-versionerna och paketnamnet återges.'), 'python3-avahi': ('Python-hjälppaket för Avahi', ['Avahi är ett ramverk helt under LGPL för tjänsteidentifiering med multicast-DNS. Det låter program publicera och upptäcka tjänster och värdar som körs i ett lokalt nätverk utan särskild konfiguration. Du kan till exempel ansluta till ett nätverk och omedelbart hitta skrivare att skriva ut på, filer att titta på och personer att tala med.', 'Detta paket innehåller hjälpmoduler som gör det enklare att kommunicera med Avahi från Python.'], 'LGPL, mDNS och tjänsteidentifieringen återges.'), 'python3-elastic-transport': ('transportverktyg som delas av Elastic-klientbiblioteken', ['Detta bibliotek hämtades från elasticsearch-py och omarbetades för att kunna användas av alla Elastic-tjänster, inte bara Elasticsearch.'], 'Ursprung och användningsområde återges.'), 'python3-mediafile': ('läs och skriv ljudfilstaggar i Python', ['MediaFile är ett enkelt gränssnitt till metadatataggar för många ljudfilformat. Det använder Mutagen, ett högkvalitativt bibliotek för tagghantering på låg nivå, och tillhandahåller ett formatoberoende högnivågränssnitt för en gemensam uppsättning taggar.'], 'MediaFile, Mutagen och gränssnittsnivåerna återges.'), 'python3-pyaudio': ('Python 3-bindningar för PortAudio v19', ['PyAudio tillhandahåller Python-bindningar för PortAudio v19, det plattformsoberoende biblioteket för ljud-I/O. PyAudio gör det enkelt att spela upp och spela in ljud i Python via Python-anpassade omslag runt PortAudio-API:t. Detta paket är för Python 3.'], 'PortAudio v19, ljud-I/O och Python 3 återges.'), 'libheif-examples': ('avkodare och kodare för HEIF och AVIF – exempel', ['libheif avkodar och kodar filformaten HEIF och AVIF (AV1 Image File Format) enligt ISO/IEC 23008-12:2017. Det finns partiellt stöd för funktionerna i ISO/IEC 23008-12:2022 (andra utgåvan).', 'HEIF och AVIF är nya bildfilformat som använder HEVC (H.265) respektive AV1 för bildkodning för att få bästa möjliga komprimeringsförhållanden.', 'libheif stöder olika kodekar som tillhandahålls av insticksprogram för avkodning och kodning av bilder.', 'Detta paket tillhandahåller exempelprogram som använder libheif.'], 'Standardutgåvor, kodekar och exempelprogram återges.'), 'xboard': ('schackbräde för X Window System', ['XBoard är ett grafiskt schackbräde som kan fungera som användargränssnitt för schackprogram, Internet Chess Server eller korrespondensschack via e-post. Det stöder alla större schackvarianter, till exempel internationellt schack, xiangqi och shogi. XBoard kan också användas fristående för att visa sparade schackpartier.', 'XBoard använder som standard typsnittet Helvetica, som finns i paketen xfonts-75dpi och xfonts-100dpi. Andra typsnitt kan dock anges med ett kommandoradsalternativ eller en X-resurs.'], 'Schackvarianter, typsnitt och paketnamn återges.'), 'liblomiri-online-accounts-plugin1': ('Qt 5-insticksmodul för Lomiris nätkonton', ['Instickssystemet LomiriOnlineAccounts ger Lomiri-program inställningar för nätkonton via en central konfigurationsmekanism i Lomiri System Settings.', 'Detta paket levererar det Qt 5-baserade delade biblioteket för instickssystemet Lomiri Online Accounts.'], 'Lomiris centrala konfiguration och Qt 5-biblioteket återges.')}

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
