#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 420."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'fonts-lobstertwo': ('Uppdaterad och förbättrad familjeversion av typsnittet Lobster',
                      ['Lobster Two är den uppdaterade och förbättrade familjeversionen av The Lobster Font '
                       'och har en ny, lättare vikt och två nya upprätta varianter.',
                       'Det ursprungliga Lobster heter nu LobsterTwo Bold Italic.']),
 'git-delta': ('Textvisare med syntaxmarkering för utdata från git, diff och grep',
               ['Kod utvecklas och vi ägnar alla tid åt att studera diffar. Delta gör detta effektivt och '
                'behagligt genom att låta dig ändra layout och stil för diffar i stor utsträckning eller '
                'hålla dig så nära standardutmatningen från git/diff som du vill.',
                'Det här paketet innehåller den körbara binärfilen /usr/bin/delta.',
                '(Den fristående binärfilen /usr/bin/git-delta finns i paketet git-extras, och de fristående '
                'binärfilerna /usr/bin/multidelta och /usr/bin/singledelta finns i paketet delta.)']),
 'gperf': ('Generator för perfekta hashfunktioner',
           ['gperf är ett program som genererar perfekta hashfunktioner för mängder av nyckelord.',
            'En perfekt hashfunktion är helt enkelt en hashfunktion och en datastruktur som gör det möjligt '
            'att känna igen ett nyckelord i en mängd ord med exakt 1 uppslagning i datastrukturen.']),
 'icedtea-netx': ('Implementering av Java Network Launching Protocol (JNLP)',
                  ['NetX erbjuder en direkt ersättning för javaws (Java Web Start). Eftersom utvecklingen av '
                   'ursprungliga NetX har upphört underhåller IcedTea Web-projektet en förgrening av den '
                   'ursprungliga koden. IcedTea-Web har dock utvecklats till en komplex uppsättning verktyg, '
                   'tillägg och tester och delar nu bara ett fåtal kodrader med den ursprungliga '
                   'implementationen.',
                   'IcedTeas NetX stöder för närvarande verifiering av signerade JAR-filer, lagring av '
                   'betrodda certifikat och kontroll av systemets certifikatlager samt tillhandahåller '
                   'tjänsterna som anges i JNLP-API:et.']),
 'libantlr3-runtime-java': ('Körningsbibliotek för ANTLR 3',
                            ['ANTLR, ANother Tool for Language Recognition (tidigare PCCTS), är ett '
                             'språkverktyg som tillhandahåller ett ramverk för att konstruera igenkännare, '
                             'kompilatorer och översättare från grammatiska beskrivningar som innehåller '
                             'C++- eller Java-åtgärder [PCCTS 1.xx kan användas för att generera C-baserade '
                             'parsrar].',
                             'Det här paketet tillhandahåller körningsbiblioteket som behövs för att köra de '
                             'parsrar som ANTLR 3 genererar.']),
 'libdate-calc-xs-perl': ('Perl-bibliotek för arbete med datum',
                          ['Date::Calc::XS är en C/XS-baserad implementation av Perl-modulen Date::Calc. Det '
                           'använder ett C-bibliotek för en mängd beräkningar baserade på den gregorianska '
                           'kalendern. Det här paketet används aldrig direkt. Se dokumentationen för '
                           'Date::Calc (libdate-calc-perl) för information om användningen.']),
 'libipc-sharelite-perl': ('Perl-modul med ett enkelt gränssnitt till delat minne',
                           ['IPC::ShareLite tillhandahåller ett enkelt gränssnitt till delat minne, vilket '
                            'gör det möjligt att effektivt överföra data mellan processer. Operativsystemet '
                            'måste stödja SysV IPC (delat minne och semaforer) för att modulen ska kunna '
                            'användas.']),
 'libtagsoup-java': ('SAX-kompatibel parser för HTML i verkligheten',
                     ['TagSoup är en SAX-kompatibel parser skriven i Java som analyserar HTML sådan den '
                      'förekommer i verkligheten, ofta bristfällig och otymplig men långt ifrån kort, i '
                      'stället för välformaterad eller giltig XML. TagSoup är avsett för personer som '
                      'behöver bearbeta sådant material inom en någorlunda rationellt utformad applikation.',
                      'Genom att tillhandahålla ett SAX-gränssnitt gör det möjligt att använda vanliga '
                      'XML-verktyg även på den sämsta HTML-koden. TagSoup innehåller också ett '
                      'kommandoradsverktyg som läser HTML-filer och kan generera antingen ren HTML eller '
                      'välformaterad XML som ligger nära XHTML.',
                      'TagSoup är utformat som en parser och utför ingen permanent upprensning av felaktig '
                      'HTML som HTML Tidy gör, utan analyserar den under körning. Det konverterar därför '
                      'inte presentations-HTML till CSS eller något liknande. Det garanterar '
                      'välstrukturerade resultat genom att bland annat nästla taggar korrekt och placera '
                      'standardattribut där de hör hemma.']),
 'networkd-dispatcher': ('Fördelningstjänst för ändringar i systemd-networkds anslutningsstatus',
                         ['Networkd-dispatcher är en bakgrundsprocess som hanterar ändringar i '
                          'systemd-networkds anslutningsstatus. Den liknar NetworkManager-dispatcher men '
                          'stöder betydligt färre typer av händelser eftersom systemd-networkd har begränsat '
                          'stöd för sådana.']),
 'python3-erfa': ('Python-bindningar för ERFA-rutiner',
                  ['PyERFA tillhandahåller Python-bindningar för ERFA-biblioteket (Essential Routines for '
                   'Fundamental Astronomy), ett C-bibliotek med viktiga algoritmer för astronomi som bygger '
                   'på SOFA-biblioteket från Internationella astronomiska unionen (IAU). Alla C-rutiner är '
                   'omslutna av NumPy-universalfunktioner och kan därför anropas med skalärer eller arrayer '
                   'som indata.']),
 'r-cran-tidyr': ('Ordna upp röriga data',
                  ['Verktyg för att ordna data så att varje kolumn är en variabel, varje rad en observation '
                   'och varje cell innehåller ett enda värde. tidyr innehåller verktyg för att ändra formen '
                   'på en datauppsättning genom pivotering och dess hierarki genom nästling och avnästling, '
                   'omvandla djupt nästlade listor till rektangulära dataramar och extrahera värden ur '
                   'strängkolumner. Det innehåller också verktyg för att arbeta med saknade värden, både '
                   'implicita och explicita.']),
 'r-cran-tidyselect': ('Välj från en uppsättning strängar',
                       ['En bakände för urvalsfunktionerna i tidyverse. Den gör det enkelt att implementera '
                        'select-liknande funktioner i egna paket på ett sätt som är förenligt med andra '
                        'gränssnitt för urval i tidyverse.']),
 'rlwrap': ('Kommandoradsskal med readline-funktioner',
            ['Det här paketet tillhandahåller ett litet verktyg som använder GNU readline-biblioteket för '
             'att göra det möjligt att redigera tangentbordsinmatning för andra kommandon. '
             'Inmatningshistoriken sparas mellan anrop, separat för varje kommando. Komplettering och '
             'sökning i historiken fungerar som i bash, och ordlistor för komplettering kan anges på '
             'kommandoraden.']),
 'smistrip': ('Extrahera MIB från textfiler som RFC:er',
              ['Programmet smistrip används för att extrahera MIB- och PIB-modulfiler från ASCII-dokument '
               'som RFC:er eller Internetutkast. Moduler identifieras av en inledande ASN.1 DEFINITIONS-sats '
               'och motsvarande END-sats. Utdata skrivs till filer med modulernas namn.']),
 'sysuser-helper': ('Intern implementationsdetalj för dh-sysuser',
                    ['sysuser-helper tillhandahåller minsysusers, en tolk för konfigurationsfiler enligt '
                     'sysusers.d(5), som dh-sysuser använder som reservlösning. Det kan också tillhandahålla '
                     'kod för ytterligare funktioner åt dh-sysuser. Uppdelningen gör att paket kan dra nytta '
                     'av förbättringar och rättningar i dh-sysuser utan att behöva byggas om.',
                     'Det här paketet är en implementationsdetalj i dh-sysuser. Inga antaganden kan göras om '
                     'dess innehåll.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-420.json').read_text()):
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
