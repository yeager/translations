#!/usr/bin/env python3
"""Stage source-compared Ubuntu suggestions, batch 428."""
import fcntl,json,time
from pathlib import Path
import ddtp_workbench_semantic_stage as s
from ddtp_queue_correct_worker import candidate_sha

REVIEW={'htpdate': ('Verktyg för tidssynkronisering via HTTP',
             ['HTTP Time Protocol (HTP) används för att synkronisera en dators klocka med webbservrar som '
              'referenskällor. Programmet kan användas i stället för ntpdate eller liknande i nätverk där en '
              'brandvägg blockerar NTP-porten.',
              'Htpdate synkroniserar datorns klocka till Greenwich Mean Time (GMT) med tidsstämplar från '
              'webbservrarnas HTTP-huvuden. Informationen hämtas med metoden HEAD.',
              'Htpdate fungerar via proxyservrar. Noggrannheten ligger vanligen inom 0.5 sekunder och blir '
              'bättre med flera servrar.']),
 'libcompress-raw-lzma-perl': ('Lågnivågränssnitt till komprimeringsbiblioteket lzma',
                               ['Compress::Raw::Lzma tillhandahåller ett Perl-gränssnitt på låg nivå för '
                                'läsning och skrivning av lzma- och xz-filer och buffertar.',
                                'Det främsta syftet med Compress::Raw::Lzma är att användas av modulerna '
                                'IO::Compress::Lzma, IO::Uncompress::UnLzma, IO::Compress::Xz och '
                                'IO::Uncompress::UnXz, som ingår i paketet libio-compress-lzma-perl. Det kan '
                                'också användas fristående för enkla komprimerings- och '
                                'dekomprimeringsuppgifter.']),
 'nbd-server': ('Network Block Device-protokoll – server',
                ['Network Block Device (NBD) är ett klient/server-protokoll som emulerar en blockenhet, '
                 'exempelvis en hårddisk, diskett eller CD-ROM, över nätverket. Systemet kan därmed använda '
                 'nätverket för växling eller nyttja rått diskutrymme via nätverket för andra ändamål.',
                 'Det rekommenderas inte att flera klienter skriver till samma Network Block Device '
                 'samtidigt, eftersom det sannolikt leder till dataförlust. Om flera klienter behöver dela '
                 'en fjärresurs bör du använda ett nätverksfilsystem som NFS eller Coda.',
                 'Det här paketet tillhandahåller serverns binärfil för NBD.']),
 'python3-ttystatus': ('Förloppsindikator och statusutmatning för terminaler i Python',
                       ['ttystatus är ett Python-bibliotek för att visa förlopp och statusuppdateringar i '
                        'terminaler för kommandoradsprogram på Unix. Utdata anpassas automatiskt till '
                        'terminalens bredd. Den kortas av om den inte får plats och storleksanpassas när '
                        'terminalens storlek ändras.',
                        'Utdata tillhandahålls via komponenter. Varje komponent formaterar data för visning '
                        'och hämtar dem antingen via sin konstruktor eller från nyckel/värde-par som '
                        'huvudobjektet hanterar. Användaren anger värdena. När ett värde uppdateras '
                        'uppdateras komponenterna, även om terminalen bara uppdateras då och då så att '
                        'användaren hinner läsa utdata.',
                        'Utdata från ttystatus skickas till terminalen (`/dev/tty`) och begränsas till en '
                        'enda rad.']),
 'r-cran-cvar': ('GNU R-paket för beräkning av Expected Shortfall och Value at Risk',
                 ['Beräkna Expected Shortfall (ES) och Value at Risk (VaR) från en kvantilfunktion, '
                  'fördelningsfunktion, slumptalsgenerator eller sannolikhetstäthetsfunktion. ES kallas '
                  'också Conditional Value at Risk (CVaR). Nästan alla kontinuerliga fördelningar kan anges. '
                  'Funktionerna är vektoriserade över argumenten. Beräkningarna görs direkt från '
                  'definitionerna, se exempelvis Acerbi och Tasche (2002) <doi:10.1111/1468-0300.00091>. Det '
                  'finns också visst stöd för GARCH-modeller.']),
 'r-cran-lhs': ('Latin hypercube-sampel',
                ['Tillhandahåller flera metoder för att skapa och utöka Latin hypercube-sampel och Latin '
                 'hypercube-sampel med ortogonala arrayer.']),
 'r-cran-rcsdp': ('R-gränssnitt till biblioteket CSDP för semidefinit programmering',
                  ['R-gränssnitt till biblioteket CSDP för semidefinit programmering. Installerar version '
                   '6.1.1 av CSDP från COIN-OR:s webbplats vid behov. Om det redan finns en installation av '
                   'CSDP kan du använda den. Se filen INSTALL för mer information.']),
 'r-cran-seriation': ('GNU R-infrastruktur för att ordna objekt med seriation',
                      ['Infrastruktur för seriation med implementationer av flera metoder för att ordna om '
                       'matriser, olikhetsmatriser och dendrogram. Den tillhandahåller också värmekartor med '
                       '(optimalt) omordnade data, färgbilder och visualiseringar av klustring, exempelvis '
                       'olikhetsdiagram och diagram för visuell bedömning av klustertendens (VAT och '
                       'iVAT).'])}

def main():
 with (s.ROOT/'.ddtp-workbench-stage.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  existing={r['package'] for r in json.loads(s.EVIDENCE.read_text())}
  jobs=[]
  for raw in json.loads(Path('DDTP-ubuntu-source-review-428.json').read_text()):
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
