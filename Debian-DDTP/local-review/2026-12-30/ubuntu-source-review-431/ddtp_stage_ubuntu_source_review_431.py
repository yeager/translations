#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 431."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'libdecor-0-plugin-1-gtk': ('Dekorationsinsticksmodul för libdecor med GTK',
                             ['libdecor är ett bibliotek som kan hjälpa Wayland-klienter att rita '
                              'fönsterdekorationer. Det syftar till att tillhandahålla flera bakänder som '
                              'implementerar ritningen av dekorationerna.',
                              'Det här paketet innehåller en bakände som ritar fönsterdekorationer med '
                              'GTK.']),
 'libexporter-lite-perl': ('Lättviktig delmängd av Exporter',
                           ['Exporter::Lite är ett alternativ till Exporter och tillhandahåller en '
                            'lättviktig delmängd av de vanligaste funktionerna. Det stöder import(), @EXPORT '
                            'och @EXPORT_OK och knappast något mer.',
                            'Exporter::Lite exporterar helt enkelt sin funktion import() till ditt '
                            'namnutrymme. Det kan kallas en mixin eller en roll.',
                            'När Exporter::Lite skrevs behövde du göra så här för att använda Exporter:',
                            ' use Exporter; our @ISA = qw/ Exporter /;',
                            'Exporter::Lite besparade dig arbetet med att skriva den andra raden. Sedan före '
                            '2010 har du dock kunnat skriva:',
                            ' use Exporter qw/ import /;',
                            'vilket importerar funktionen import från Exporter till ditt namnutrymme. Därför '
                            'rekommenderas nu Exporter, eftersom det är en kärnmodul som levereras med '
                            'Perl.']),
 'libset-infinite-perl': ('Modul för mängder av intervall',
                          ['Set::Infinite är en mängdteoretisk modul för oändliga mängder.',
                           'Den fungerar med reella tal, heltal och objekt.',
                           'När modulen används med datum tillhandahåller den kontroller av scheman genom '
                           'snittbildning, unioner och oändliga upprepningar.']),
 'libsub-exporter-formethods-perl': ('Sub::Exporter-utökning för metoder',
                                     ['Sub::Exporter::ForMethods är en Perl-modul som gör det enkelt att '
                                      'importera metoder till ett eget namnutrymme. Den omsluter också '
                                      'metodanrop till en transformeringsrutin, som lägger in en namngiven '
                                      'ram i stackspårningar för att underlätta felsökning.']),
 'libtest-fatal-perl': ('Modul för att testa kod som kastar undantag',
                        ['Test::Fatal är ett alternativ till den populära Test::Exception. Den gör betydligt '
                         'mindre men bör ge större flexibilitet vid testning av kod som kastar undantag med '
                         'ungefär lika mycket kod.',
                         'Som standard exporterar den en rutin, exception.']),
 'r-cran-rlrsim': ('GNU R: exakta likelihoodkvottest för blandade och additiva modeller',
                   ['Snabba, simuleringsbaserade exakta (begränsade) likelihoodkvottest för att testa '
                    'förekomsten av varianskomponenter och icke-parametriska termer i modeller anpassade med '
                    'nlme::lme(), lme4::lmer(), lmeTest::lmer(), gamm4::gamm4(), mgcv::gamm() och '
                    'SemiPar::spm().']),
 'ruby-mail': ('Ruby-bibliotek för att skapa, tolka och skicka e-post',
               ['Syftet med biblioteket är att samla alla e-postfunktioner på ett ställe, inklusive sändning '
                'och mottagning. Alla nätverksåtgärder utförs via ombudsmetoder till Net::SMTP, Net::POP3 '
                'med flera.',
                'Med erfarenheterna från TMail som grund är det utformat som en implementation helt i Ruby '
                'som gör det enkelt att skapa, tolka och skicka e-post.',
                'Mail har slutligen ett mycket objektorienterat system som ger full insyn i de '
                'e-postmeddelanden du tolkar. Om du vet vad du gör kan du justera varje liten detalj i '
                'e-postmeddelandet.'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-431.json').read_text()):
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
