#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 425."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'libclass-methodmaker-perl': ('Perl-modul för att skapa generiska metoder',
                               ['Class::MethodMaker är en enkel modul som löser problemet med att ständigt '
                                'behöva skriva åtkomst- och ändringsmetoder för objekt som utför '
                                'standarduppgifter. I stället för att arbeta med enskilda metoder lägger du '
                                'till en eller flera komponenter i en klass, så skapas metoderna '
                                'automatiskt. En komponent är avsedd som en sammanhållen enhet av data som '
                                'endast bör ändras med de tillhandahållna metoderna.']),
 'libdata-float-perl': ('Perl-modul för den inbyggda flyttalstypen',
                        ['Data::Float behandlar den inbyggda numeriska datatypen för flyttal. Ett flyttal är '
                         'en av de datatyper som kan förekomma i den numeriska delen av en Perl-skalär. '
                         'Modulen tillhandahåller konstanter som beskriver den inbyggda flyttalstypen, '
                         'klassificeringsfunktioner och funktioner för att bearbeta flyttalsvärden på låg '
                         'nivå.']),
 'libobject-accessor-perl': ('Gränssnitt för att skapa åtkomstfunktioner per objekt',
                             ['Object::Accessor tillhandahåller ett gränssnitt för att skapa '
                              'åtkomstfunktioner per objekt, till skillnad från de åtkomstfunktioner per '
                              'klass som exempelvis Class::Accessor tillhandahåller.',
                              'Du kan antingen skapa en underklass till modulen och använda dess '
                              'åtkomstfunktioner i din egen modul eller lagra ett Object::Accessor-objekt i '
                              'ditt eget objekt och komma åt funktionerna därifrån.']),
 'libopenni-sensor-pointclouds0': ('Microsoft Kinect-sensormoduler för OpenNI-ramverket',
                                   ['OpenNI är ett ramverk för att hämta data för ”naturlig interaktion”, '
                                    'exempelvis skelettspårning, gestspårning och liknande sätt att hämta '
                                    'data från människor. Det här paketet tillhandahåller moduler för OpenNI '
                                    'som hämtar data från Kinect-kameran för bearbetning med OpenNI '
                                    'Middleware, exempelvis PrimeSense NITE.',
                                    'Det här är en förgrening av den ursprungliga OpenNI-sensordrivrutinen '
                                    'med stöd för både Kinect och de ursprungliga PrimeSense-enheterna.',
                                    'Det här paketet innehåller alla sensormoduler som behövs för att arbeta '
                                    'med Kinect-kameran i OpenNI.']),
 'libproc-simple-perl': ('Perl-gränssnitt för att starta och styra bakgrundsprocesser',
                         ['Paketet Proc::Simple tillhandahåller objekt som efterliknar verkliga processer ur '
                          'användarens perspektiv.',
                          'Antingen externa program eller Perl-underrutiner kan startas och styras som '
                          'processer i bakgrunden.']),
 'libsql-abstract-limit-perl': ('Portabel emulering av LIMIT',
                                ['SQL::Abstract::Limit är ett portabilitetslager för emulering av SQL '
                                 'LIMIT.']),
 'libyaml-syck-perl': ('Perl-modul med snabb och lättviktig YAML-inläsare och -utskrift',
                       ['YAML::Syck tillhandahåller ett Perl-gränssnitt till biblioteket libsyck för '
                        'dataserialisering. Det exporterar funktionerna Dump och Load för att konvertera '
                        'Perl-datastrukturer till YAML-strängar och omvänt.',
                        'Modulen betraktas som föråldrad. Överväg att använda libyaml-libyaml-perl i '
                        'stället.']),
 'python3-audioop-lts': ('LTS-port av Pythons audioop',
                         ['En LTS-port med långtidsunderhåll av Pythons inbyggda modul `audioop`, som förklarades '
                          'föråldrad i version 3.11 och togs bort i 3.13.',
                          'Projektet finns för att underhålla modulen för framtida versioner.']),
 'r-cran-fontliberation': ('Liberation-teckensnitt för GNU R',
                           ['En platshållare för teckensnittssatsen Liberation som är avsedd för paketet '
                            '`fontquiver`. Satsen omfattar de 12 kombinationer av familjer (sans serif, '
                            'serif, fast bredd) och stilar (normal, fet, kursiv, fet kursiv) som stöds av '
                            'R:s grafikenheter.']),
 'r-cran-rtsne': ('GNU R: T-distribuerad stokastisk granninbäddning med Barnes-Hut',
                  ['Det här paketet tillhandahåller ett R-gränssnitt till Van der Maatens snabba '
                   'implementation av T-distributed Stochastic Neighbor Embedding (se '
                   '<https://github.com/lvdmaaten/bhtsne/> för mer information om den ursprungliga '
                   'implementationen).']),
 'recollgui': ('GUI-program och komponenter för recoll',
               ['Det här paketet innehåller det huvudsakliga grafiska gränssnittet (GUI) för recoll för att '
                'konfigurera, styra och söka i recoll-index.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-425.json').read_text()):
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
