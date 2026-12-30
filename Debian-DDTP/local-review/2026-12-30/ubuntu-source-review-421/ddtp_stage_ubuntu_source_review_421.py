#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 421."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'drawing': ('Enkelt ritprogram för GNOME-skrivbordet',
             ['Drawing är en enkel bildredigerare som liknar MS Paint och är utformad för '
              'GNOME-skrivbordsmiljön. Det innehåller en uppsättning bildbehandlingsverktyg för '
              'grundläggande daglig bildredigering.']),
 'fonts-unfonts-extra': ('Koreanska TrueType-teckensnitt i Un-serien (extra)',
                         ['Det här är en uppsättning koreanska TrueType-teckensnitt. De har skapats utifrån '
                          'HLaTeX:s PostScript-teckensnitt och modifierats något.',
                          'Paketet innehåller de mindre vanliga teckensnittsfamiljerna. I de flesta fall '
                          'räcker paketet fonts-unfonts-core för daglig användning.']),
 'getmail6': ('E-posthämtare med stöd för POP3, IMAP4 och SDPS',
              ['getmail6 är avsett som en enkel ersättning för fetchmail. Det hämtar e-post, antingen alla '
               'meddelanden eller bara olästa meddelanden, från en eller flera POP3-, IMAP4- eller '
               'SDPS-servrar för ett eller flera e-postkonton. För varje konto kan det leverera meddelandena '
               'till en qmail-liknande Maildir, en mbox-fil eller via ett rör till ett kommando som maildrop '
               'eller procmail. getmail6 har också stöd för domänbaserade brevlådor (multidrop).',
               'Protokoll som stöds är POP3, POP3 över SSL, IMAP4, IMAP4 över SSL och SDPS.',
               'getmail6 bygger på getmail med anpassningar för Python 3.']),
 'gnome-epub-thumbnailer': ('Miniatyrbildsgenerator för EPUB- och MOBI-böcker',
                            ['Visar förhandsgranskningar av EPUB- och MOBI-filer i Nautilus.']),
 'libdata-perl-perl': ('Klasser som kapslar in grundläggande datatyper i Perl',
                       ['Data::Perl är en samling klasser som kapslar in grundläggande datatyper i Perl. '
                        'Dessa klasser och metoder försöker efterlikna den funktionalitet som Moose Native '
                        'Traits tillhandahåller. Observera att ingen av klasserna för närvarande validerar '
                        'indata till konstruktorn.']),
 'python3-backcall': ('Återanropsfunktioner för Python',
                      ['En specifikation för återanropsfunktioner som skickas till ett API. Den '
                       'tillhandahåller en mekanism för att ange återanropets signatur med en '
                       'prototypfunktion och anpassar återanrop med överflödiga argument så att de är '
                       'kompatibla med den ursprungliga signaturen.']),
 'python3-markups': ('Gränssnitt till olika märkspråk för text, implementerat i Python 3',
                     ['Den här modulen tillhandahåller ett gränssnitt till olika märkspråk för text.',
                      'Markdown, reStructuredText och Textile finns tillgängliga som standard, men du kan '
                      'enkelt lägga till egna märkspråk.',
                      'Det går också att implementera egna märkspråk genom att ärva från klassen '
                      'AbstractMarkup.']),
 'python3-pastedeploy-tpl': ('Läs in, konfigurera och sammanställ WSGI-program och servrar (mallar)',
                             ['Paste Deployment är ett system för att hitta och konfigurera WSGI-program och '
                              'servrar. För dem som använder WSGI-program tillhandahåller det en enkel '
                              'funktion (loadapp) för att läsa in ett WSGI-program från en konfigurationsfil '
                              'eller ett Python Egg. Av dem som tillhandahåller WSGI-program kräver det bara '
                              'en enkel ingångspunkt till programmet, så att användarna slipper ta del av '
                              'programmets implementationsdetaljer.',
                              'Det här paketet innehåller Paste Deploys paster-mall.']),
 'r-cran-chron': ('GNU R-paket för kronologiskt ordnade objekt',
                  ['Det här paketet innehåller funktioner för kronologiskt ordnade objekt för att hantera '
                   'datum och tider i GNU R.']),
 'r-cran-latticeextra': ('GNU R-paket med ytterligare grafiska visningar baserade på lattice',
                         ['Detta CRAN-paket tillhandahåller generiska funktioner och standardmetoder för '
                          'trellisbaserade grafiska visningar.']),
 'r-cran-utf8': ('Bearbetning av Unicode-text',
                 ['Bearbeta och skriv ut internationell text kodad i UTF-8 (Unicode). Läs in, validera, '
                  'normalisera, koda, formatera och visa text.']),
 'ratbagd': ('D-Bus-bakgrundsprocess som hanterar musinställningar',
             ['ratbagd ger åtkomst via D-Bus till inställningar som exponeras av libratbag, exempelvis DPI '
              'och knappmappningar på spelmöss.',
              'För närvarande stöder den vissa möss från Etekcity, G.Skill, Roccat och SteelSeries, de '
              'flesta spelmöss från Logitech samt vissa tangentbord och möss som inte är spelmöss från '
              'Logitech.']),
 'spice-webdavd': ('WebDAV-vidarebefordrare för Spices virtio-kanal',
                   ['phởdav är en implementation av en WebDAV-server som använder libsoup (RFC 4918).',
                    'Det här paketet innehåller en bakgrundsprocess som vidarebefordrar WebDAV-förfrågningar '
                    'till Spices virtio-kanal.']),
 'virt-p2v': ('Konverterare från fysisk till virtuell maskin',
              ['Virt-p2v är ett grafiskt gränssnitt (GUI) för att konvertera en fysisk maskin så att den kan köras '
               'som en virtuell maskin på KVM.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-421.json').read_text()):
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
