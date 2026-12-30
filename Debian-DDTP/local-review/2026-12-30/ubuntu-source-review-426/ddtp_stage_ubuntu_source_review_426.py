#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 426."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'gnuchess': ('Spelar schack mot användaren eller mot sig självt',
              ['Gnuchess är en uppdaterad version av GNU:s schackprogram. Det bygger nu på schackmotorn '
               'Fruit och använder schackmotorprotokollet UCI. Det har en enkel alfanumerisk brädvisning och '
               'är också kompatibelt med gränssnittsprogram som xboard, scid och eboard.']),
 'libemail-stuffer-perl': ('Enkelt skapande och sändande av e-post med Email::',
                           ['Email::Stuffer är, som namnet antyder, en enkel modul för att fylla '
                            'e-postmeddelanden med innehåll och skicka dem. Det är en högnivåmodul som är '
                            'utformad för att göra en mycket specifik och vanlig uppgift enkel. Den bygger '
                            'på de lätta och smidiga Email::-modulerna.',
                            'Email::Stuffer används vanligen för att bygga och skicka e-postmeddelanden i en '
                            'enda sats, som i synopsisen. Den är endast avsedd för att skapa och skicka '
                            'meddelanden. Den saknar därför funktioner för att tolka e-post och har litet '
                            'eller inget stöd för ändringar.',
                            'Kort sagt är det en modul för tillfällen då man snabbt vill sätta ihop och '
                            'skicka ett meddelande, men som ändå har tillräcklig kraft bakom kulisserna för '
                            'att göra det ordentligt.',
                            'Grunderna bör fungera, men modulens namn och API kan fortfarande komma att '
                            'ändras.']),
 'libgoocanvas2-cairotypes-perl': ('Brygga mellan GooCanvas2 och Cairo-typer',
                                   ['GooCanvas2 är en ritytekomponent för GTK 3 som använder biblioteket '
                                    'Cairo för att rita.',
                                    'Det här paketet tillhandahåller det som behövs för att Cairo::Pattern '
                                    'och GooCanvas2::CairoPattern ska kunna samverka.']),
 'libhts3t64': ('C-bibliotek för dataformat för sekvensering med hög kapacitet',
                ['HTSlib är ett enhetligt C-bibliotek för åtkomst till vanliga filformat som SAM (Sequence '
                 'Alignment/Map), CRAM och VCF (Variant Call Format), vilka används för data från '
                 'sekvensering med hög kapacitet. Det är kärnbiblioteket som används av samtools och '
                 'bcftools. HTSlib är endast beroende av zlib och är känt för att vara kompatibelt med gcc, '
                 'g++ och clang.',
                 'HTSlib implementerar ett generaliserat BAM-index (binärt SAM) med filändelsen ”csi” '
                 '(koordinatsorterat index). HTSlibs filäsare söker först efter det nya indexet och sedan '
                 'efter det gamla om det nya saknas.']),
 'libmail-message-perl': ('Generell klass för e-postmeddelanden (Perl-bibliotek)',
                          ['Ett Mail::Message-objekt är en behållare för MIME-kodad meddelandeinformation '
                           'enligt RFC2822. Allt som inte specifikt rör lagring av meddelanden i postlådor '
                           '(mappar) implementeras i den här klassen. Metoder som rör mappar implementeras i '
                           'utökningen Mail::Box::Message, som ingår i paketet libmail-box-perl.',
                           'De föreslagna paketen används av olika Mail::Message::Convert::*-moduler.']),
 'libnet-z3950-zoom-perl': ('Perl-utökning som implementerar ZOOM-API för informationshämtning via Z39.50',
                            ['Net::Z3950::ZOOM tillhandahåller en smidig, Perl-liknande implementation av '
                             'ZOOM Abstract API som beskrivs och dokumenteras på http://zoom.z3950.org/api/',
                             'ZOOM-modulen är implementerad som en uppsättning tunna klasser ovanpå de '
                             'icke-objektorienterade funktionerna i distributionens Net::Z3950::ZOOM-modul. '
                             'Den är i sin tur ett tunt lager ovanpå ZOOM-C-koden som ingår i Index Datas '
                             'YAZ Toolkit. Eftersom ZOOM-C också är den underliggande koden för '
                             'ZOOM-bindningar i C++, Visual Basic, Scheme, Ruby, .NET (inklusive C#) och '
                             'andra språk fungerar den här Perl-modulen tillsammans med dessa andra '
                             'implementationer. (Syftet med ett offentligt API som ZOOM är förstås att alla '
                             'implementationer ska vara kompatibla, men det är betryggande att veta att '
                             'samma kod körs.)']),
 'libsql-abstract-classic-perl': ('Modul för att skapa SQL från datastrukturer – klassisk version',
                                  ['SQL::Abstract::Classic är en förgrening av SQL::Abstract v1.81 med små '
                                   'ändringar och är nästan identisk med den. Modulen gör det möjligt för '
                                   'användare att gå över till det nya arbetssättet i SQL::Abstract, som '
                                   'utvecklas snabbt, enligt sin egen tidsplan.',
                                   'SQL::Abstract och SQL::Abstract::Classic är Perl-moduler som låter '
                                   'utvecklare skapa SQL från datastrukturer i Perl och som är inspirerade '
                                   'av DBIx::Abstract. Modulerna tillhandahåller metoder för abstrakt '
                                   'SQL-generering samtidigt som användaren behåller full kontroll över '
                                   'satsreferenserna.']),
 'libsub-infix-perl': ('Skapa en simulerad infixoperator',
                       ['Sub::Infix skapar simulerade infixoperatorer genom överlagring. Det använder varken '
                        'källkodsfilter, Devel::Declare eller annan sådan magi. (Devel::Declare är för '
                        'övrigt inte tillräckligt magiskt för att definiera infixoperatorer heller. Jag har '
                        'försökt.) Det är skrivet helt i Perl, har inga beroenden utanför kärnan och körs på '
                        'Perl 5.8.']),
 'libtime-piece-mysql-perl': ('Modul som lägger till MySQL-specifika metoder i Time::Piece',
                              ['Om du använder Time::Piece::MySQL i stället för eller tillsammans med '
                               'Time::Piece läggs några MySQL-specifika datum- och tidsmetoder till i '
                               'Time::Piece-objekt.']),
 'r-cran-emmeans': ('Skattade marginalmedelvärden, även kallade minsta kvadratmedelvärden',
                    ['Beräkna skattade marginalmedelvärden (EMM) för många linjära, generaliserade linjära '
                     'och blandade modeller. Beräkna kontraster eller linjära funktioner av EMM, trender och '
                     'jämförelser av lutningar. Skapa diagram och andra visningar. Minsta kvadratmedelvärden '
                     'diskuteras och termen ”skattade marginalmedelvärden” föreslås i Searle, Speed och '
                     'Milliken (1980), Population marginal means in the linear model: An alternative to '
                     'least squares means, The American Statistician 34(4), 216-221 '
                     '<doi:10.1080/00031305.1980.10483031>.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-426.json').read_text()):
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
