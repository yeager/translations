#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 422."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'dahdi-linux': ('DAHDI-telefoni\xadgränssnitt – Linux-delar för användarutrymmet',
                 ['DAHDI (tidigare Zaptel) är ett gränssnitt för telefoniutrustning som används av '
                  'exempelvis växelprogramvaran Asterisk PBX. Paketen dahdi-* tillhandahåller DAHDI:s '
                  'kärnmoduler och den installationsmiljö som krävs.',
                  'Det här paketet innehåller de minimala Linux-specifika delarna för användarutrymmet, '
                  'udev-konfiguration och initieringsskript för xpp.']),
 'fonts-lohit-deva': ('Lohit TrueType-teckensnitt för devanagari',
                      ['Det här paketet tillhandahåller Lohit TrueType-teckensnitt för devanagari, som '
                       'används för att skriva hindi, kashmiri, konkani, marathi, maithili, nepali, sanskrit '
                       'och sindhi.']),
 'kanshi': ('Definiera skärmprofiler som aktiveras och inaktiveras vid anslutning av skärmar',
            ['Med kanshi kan du definiera skärmprofiler som automatiskt aktiveras och inaktiveras när '
             'skärmar ansluts eller kopplas från. Det kan till exempel användas för att stänga av den '
             'interna skärmen på en bärbar dator när den dockas.',
             'Det här är en motsvarighet för Wayland till verktyg som autorandr. kanshi kan användas med '
             'Wayland-kompositorer som stöder protokollet wlr-output-management.']),
 'libhttp-cache-transparent-perl': ('Perl-modul för transparent cachelagring av HTTP-förfrågningar',
                                    ['HTTP::Cache::Transparent implementerar HTTP GET och sparar hämtade '
                                     'sidor i en lokal cache för att undvika att hämta samma data från '
                                     'servern om den är oförändrad. Cachen lagras på disk och finns därför '
                                     'kvar mellan anrop.',
                                     'HTTP-rubrikerna If-Modified-Since och ETag används så att servern kan '
                                     'avgöra om versionen i cachen är aktuell. Alla HTTP-förfrågningar görs '
                                     'via LWP-modulen. Data lagras på disk med Storable-modulen. Digest::MD5 '
                                     'används för att skapa en hash av URL:en.']),
 'libmodule-cpanfile-perl': ('Format för att beskriva CPAN-beroenden för Perl-program',
                             ['Module::CPANfile är ett verktyg för att hantera cpanfile-formatet och läsa in '
                              'programspecifika beroenden, även för andra program än CPAN-distributioner.',
                              '`cpanfile` beskriver de CPAN-beroenden som krävs för att köra tillhörande '
                              'Perl-kod.',
                              'Placera `cpanfile` i rotkatalogen för den katalog som innehåller den '
                              'tillhörande koden. I ett Catalyst-program placerar du till exempel `cpanfile` '
                              'i samma katalog som `myapp.conf`.',
                              'Verktyg som stöder `cpanfile`-formatet, exempelvis cpanm och carton, '
                              'upptäcker automatiskt filen och installerar de beroenden som krävs för att '
                              'koden ska kunna köras.']),
 'libsasl2-dev': ('Utvecklingsfiler för autentiseringsbiblioteket Cyrus SASL',
                  ['Det här är Cyrus SASL:s implementation av API:et, version 2. Se paketet libsasl2-2 och '
                   'RFC 2222 för mer information.',
                   'Det här paketet innehåller utvecklingsfiler för kompilering av program med SASL-stöd. '
                   'Det behövs endast för utveckling.']),
 'printer-driver-c2esp': ('Skrivardrivrutin för Kodaks ESP AiO-serie av färgbläckstråleskrivare',
                          ['C2esp är en drivrutin med öppen källkod för Kodaks färgbläckstråleskrivare i '
                           'serierna ESP AiO och HERO AiO. Den fungerar troligen med 5100 AiO, 5300 AiO, '
                           '5500 AiO, ESP 1.2 AiO, ESP 2.2 AiO, ESP 3200 Series AiO, ESP 3.2 AiO, ESP 3 AiO, '
                           'ESP 4.2 AiO, ESP 5200 Series AiO, ESP 5 AiO, ESP 7200 Series AiO, ESP 7 AiO, ESP '
                           '9200 Series AiO, ESP 9 AiO, ESP C100 Series AiO, ESP C110 Series AiO, ESP C310 '
                           'Series AiO, ESP Office 4100 Series AiO, ESP Office 6100 Series AiO, HERO 3.1 '
                           'AiO, HERO 5.1 AiO, HERO 6.1 AiO, HERO 7.1 AiO och HERO 9.1 AiO.']),
 'python3-breezy': ('Distribuerat versionshanteringssystem – Python 3-bibliotek',
                    ['Breezy är ett distribuerat versionshanteringssystem som är enkelt och intuitivt att '
                     'använda. Det kan anpassas till många filformat och arbetsflöden, är tillförlitligt och '
                     'lätt att utöka.',
                     'Det här paketet innehåller Python 3-biblioteket för Breezy.']),
 'python3-fastbencode': ('Snabb implementation av bencode',
                         ['Snabb Python-implementation av serialiseringsmekanismen bencode, som används av '
                          'bland annat BitTorrent-protokollet.']),
 'python3-merge3': ('Python-implementation av trevägssammanfogning',
                    ['En Python-implementation av 3-vägssammanfogning av texter.',
                     'Med BASE, OTHER och THIS som indata försöker den skapa en sammanfogad text som '
                     'innehåller ändringarna från både BASE->OTHER och BASE->THIS. Alla tre är vanligtvis '
                     'sekvenser av rader.']),
 'python3-toolz': ('Verktyg för listbearbetning och funktionell programmering',
                   ['En uppsättning verktygsfunktioner för iteratorer, funktioner och ordböcker. '
                    'Funktionerna samverkar väl och utgör byggstenar för vanliga dataanalysoperationer. De '
                    'utökar standardbiblioteken itertools och functools och lånar mycket från '
                    'standardbiblioteken i moderna funktionella språk.']),
 'r-cran-acepack': ('GNU R-paket för regressionstransformationer',
                    ['Det här paketet tillhandahåller funktionerna ace() och avas() för GNU R, vilka kan '
                     'användas för att välja regressionstransformationer.']),
 'r-cran-conquer': ('GNU R-paket för utjämnad kvantilregression med faltning',
                    ['Paketet erbjuder snabb och noggrann utjämnad kvantilregression med faltning. Det '
                     'använder Barzilai–Borweins gradientmetod med en Huber-regression som startvärde. '
                     'Konfidensintervall för regressionskoefficienter beräknas med bootstrap med '
                     'multiplikatorer.']),
 'r-cran-desc': ('GNU R-paket för hantering av DESCRIPTION-filer',
                 ['Det här GNU R-paketet gör det möjligt att läsa, skriva, skapa och bearbeta '
                  'DESCRIPTION-filer. Det är avsett för paket som skapar eller bearbetar andra paket.']),
 'units': ('Omvandlar mellan olika enhetssystem',
           ['GNU-programmet units omvandlar storheter uttryckta på olika skalor till motsvarande värden på '
            'andra skalor. Programmet units kan direkt hantera endast multiplikativa skaländringar. Det '
            'använder funktionell notation för icke-proportionella omvandlingar, exempelvis från Fahrenheit '
            'till Celsius.',
            'Det här paketet innehåller skriptet units_cur för att uppdatera information om valutaomräkning. '
            'Skriptet kräver en Python 3-tolk och biblioteket python3-requests.']),
 'xfce4-genmon-plugin': ('Allmän övervakare för Xfce4-panelen',
                         ['Den här insticksmodulen kör det angivna skriptet eller programmet upprepade '
                          'gånger och visar dess utdata som en sträng i panelen. Den är användbar för '
                          'regelbunden statusövervakning.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-422.json').read_text()):
   name=raw['package']
   if name not in REVIEW or name in existing:continue
   short,paras=REVIEW[name]
   row=s.draft(dict(raw,status='language_review',local_short=short,local_paragraphs=paras))
   if not row:
    print(name,'held by draft checks',flush=True);continue
   row.update(draft_variant='ubuntu',ubuntu_sources=raw['ubuntu_sources'])
   entry=dict(package=name,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
      item=row,status='compared',protocol='local-assistant-source-v1',
      manual_note='Compared Ubuntu suggestion with Debian source and corrected wording and technical terms.',
      compared_at=time.time(),timestamp=time.time())
   jobs.append((row,entry))
  if jobs:
   s.stage(jobs)
   for _,entry in jobs:s.append(entry)
  print('Source-compared candidates processed',len(jobs),flush=True)

if __name__=='__main__':main()
