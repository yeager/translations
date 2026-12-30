#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 423."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'cfortran': ('Headerfil som låter C/C++ anropa Fortran-rutiner',
              ['cfortran.h är ett lättanvänt och kraftfullt gränssnitt mellan C och FORTRAN. Det '
               'tillhandahåller ett helt transparent och maskinoberoende gränssnitt mellan C- och '
               'Fortran-rutiner (underrutiner och/eller funktioner) samt globala data, det vill säga '
               'strukturer och COMMON-block.']),
 'elpa-org': ('För anteckningar, att göra-listor och projektplanering i Emacs',
              ['Org-mode är ett läge för att föra anteckningar, hantera att göra-listor och planera projekt '
               'med ett snabbt och effektivt system för ren text.',
               'Org-mode organiserar arbetet kring NOTES-filer som innehåller projektinformation i ren text. '
               'Org-mode bygger på outline-mode, vilket gör det möjligt att hålla innehållet i stora filer '
               'välstrukturerat. Genom att växla synlighet och redigera strukturen blir det lättare att '
               'arbeta med trädet. Tabeller skapas enkelt med en inbyggd tabellredigerare. Org-mode stöder '
               'att göra-poster, tidsfrister, tidsstämplar och schemaläggning. Det sammanställer dynamiskt '
               'poster till en agenda. URL-liknande länkar i ren text leder till webbplatser, e-post, '
               'Usenet-meddelanden, BBDB-poster och alla filer som rör projekten. För utskrift och delning '
               'av anteckningar kan en Org-mode-fil exporteras som strukturerad ASCII-text, HTML och '
               'LaTeX.']),
 'emacs-lucid': ('GNU Emacs-redigerare (med stöd för Lucid-GUI)',
                 ['GNU Emacs är en utbyggbar, självdokumenterande textredigerare. Det här paketet innehåller '
                  'en version av Emacs med stöd för ett grafiskt användargränssnitt baserat på verktygslådan '
                  'Lucid i stället för GTK+-gränssnittet som paketet emacs-gtk tillhandahåller. Till dess '
                  'att vissa kända GTK+-problem har åtgärdats kan den här versionen hjälpa till att undvika '
                  'att Emacs kraschar när emacsclient kopplas från. Se '
                  'https://bugs.debian.org/cgi-bin/bugreport.cgi?bug=567934 och '
                  'https://bugzilla.gnome.org/show_bug.cgi?id=85715 för mer information.']),
 'fil-plugins': ('LADSPA-insticksmodul med parametrisk equalizer',
                 ['Parametrisk equalizer med fyra band. Varje sektion har en omkopplare för aktivt läge '
                  'eller förbikoppling samt reglage för frekvens, bandbredd och förstärkning. Det finns '
                  'också en övergripande omkopplare för förbikoppling och ett förstärkningsreglage.',
                  'Resonansfiltren av andra ordningen implementeras med ett gitterfilter av typen '
                  'Mitra-Regalia, som har fördelen att vara stabilt även när parametrarna ändras.',
                  'Alla omkopplare och reglage jämnas ut internt så att de kan användas direkt under '
                  'framförandet utan klick eller stegvisa brusljud. Det gör insticksmodulen lämplig för '
                  'system som tillåter automatisering av insticksmodulens kontrollportar, exempelvis Ardour, '
                  'och för användning på scen.']),
 'ifuse': ('FUSE-modul för iPhone och iPod Touch',
           ['iFuse är en FUSE-filsystemsdrivrutin som använder libiphone för att ansluta till iPhone- och '
            'iPod Touch-enheter utan att de behöver jailbreakas. iFuse använder Apples inbyggda '
            'AFC-protokoll via en vanlig USB-kabel för att komma åt enhetens mediefiler.',
            'Även om iFuse fungerar nu är det fortfarande under intensiv utveckling och bör betraktas som '
            'experimentellt.']),
 'libconvert-base32-perl': ('Modul för kodning och avkodning av Base32-strängar',
                            ['Convert::Base32 tillhandahåller funktioner för att konvertera strängar till '
                             'och från Base32-kodning enligt Internetutkastet RACE. Base32-kodningen är '
                             'utformad för att koda tecken utanför ASCII i DNS-kompatibla delar av värdnamn.',
                             'Se http://tools.ietf.org/html/draft-ietf-idn-race-03 för mer information.']),
 'libdatetime-format-mysql-perl': ('Modul för att tolka och formatera MySQL-datum och -tider',
                                   ['DateTime::Format::MySQL känner till formaten som MySQL använder för '
                                    'datatyperna DATE, DATETIME, TIME och TIMESTAMP. Det kan tolka dessa '
                                    'format för att skapa DateTime-objekt och omvandla ett DateTime-objekt '
                                    'till en sträng i MySQL-format.']),
 'libmarc-charset-perl': ('Perl-modul för konvertering mellan MARC-8 och Unicode i båda riktningarna',
                          ['MARC::Charset låter dig omvandla MARC-8-kodade strängar till UTF-8-strängar.',
                           'MARC-8 är en teckenkodning med en byte per tecken som föregår Unicode och gör '
                           'det möjligt att använda icke-latinska skriftsystem i bibliografiska MARC-poster.',
                           'MARC21-standarden stöder nu kodning av teckendata i Unicode, närmare bestämt UCS '
                           'Transformation Formats-8 (UTF-8). Bibliotek har fortfarande en stor mängd data '
                           'kodade med MARC-8. Vissa nya dataformat, som XML, kräver dock att tecken kodas '
                           'med Unicode. För att underlätta konvertering har Library of Congress publicerat '
                           'teckenmappningar som möjliggör konvertering av MARC-8-data till Unicode.']),
 'libusb-dev': ('Utvecklingsfiler för USB-programbiblioteket i användarutrymmet',
                ['Bibliotek för att programmera USB-program utan kännedom om Linux-kärnans interna '
                 'funktioner.',
                 'Det här paketet innehåller det som behövs för att kompilera källkod som använder '
                 'biblioteket i egna program.']),
 'r-cran-future': ('Enhetlig parallell och distribuerad bearbetning i R',
                   ['Det här paketet tillhandahåller ett lättviktigt och enhetligt Future-API för '
                    'sekventiell och parallell bearbetning av R-uttryck via futures. Det enklaste sättet att '
                    'utvärdera ett uttryck parallellt är att använda `x %<-% { expression }` med '
                    '`plan(multisession)`. Paketet implementerar sekventiella, flerkärniga, multisessions- '
                    'och klusterbaserade futures. Med dessa kan R-uttryck utvärderas på den lokala datorn, '
                    'parallellt på en uppsättning lokala datorer eller distribuerat över en blandning av '
                    'lokala datorer och fjärrdatorer. Utökningar av paketet implementerar ytterligare '
                    'bakändar för att bearbeta futures via schemaläggare för beräkningskluster med mera. '
                    'Tack vare det enhetliga API:et behöver ingen kod ändras för att växla från sekventiell '
                    'bearbetning på den lokala datorn till exempelvis distribuerad bearbetning på ett '
                    'beräkningskluster på en fjärrplats. En annan fördel är att globala variabler och '
                    'funktioner identifieras automatiskt och exporteras vid behov, vilket gör det enkelt att '
                    'anpassa befintlig kod så att den använder futures.']),
 'rocm-smi': ('Kommandoradsgränssnitt för ROCm System Management Interface (ROCm SMI)',
              ['Det här är AMD:s referensimplementation som ger användaren åtkomst till ROCm '
               'SMI-biblioteket. Den tillhandahåller en körbar Python-fil, `rocm-smi`.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-423.json').read_text()):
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
