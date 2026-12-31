#!/usr/bin/env python3
"""Correct eleven source-compared drafts, then run all local QA tools."""
import hashlib
import json
import subprocess
import sys
import textwrap
import time
from ddtp_offline_review import ROOT, SPOOL, connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

# Exact source revisions and source-compared translations.
EXPECTED_SOURCE = {'vobcopy': '6f0a08bcd16db2139101df008553602d3f1cd704bb55c141cfa3bb422925f318', 'xmrig': 'd422b8ba0f24512814427de4c916d91d2110d8816b4c17bad97a49c1f36d53b4', 'hatop': 'f9c6b15cdd74ab65b49e53035b93727bd562fe3a9c1db784724e972fad80e97e', 'kthresher': 'bfc565b306bd772d1cc0176aab1800dd6b34807f9f68f5aa8a4f73a23cfe5262', 'libcqrlib2': 'ee72adde72e0262b9ad1c565450a83d1cf7784438b2759cc877e0e1fc18033ef', 'libhtml-lint-perl': '4c241c2e0d163f870da9ec968541d13a52d360940395d41eb2f3d606c9c49ae9', 'libigloo0t64': '4743143a59cddc8e63349f8857607a254144089f0f63a4e914b3dae383a92ffd', 'liblingua-en-findnumber-perl': 'ee883af820fe02223d07467849fb8f588df5cbf25a65f8008df04dde458a93f2', 'liblingua-en-inflect-number-perl': '671f2299934cbfabea21f3e4ad04b07ae2135d5f212159ac9b4d9c742da6e3db', 'libmpathcmd0': 'f9f7dadc3207b4a45d053e73cc7297efc4bd2412817a9d647e5993f1cb2f9ad5', 'libmpathpersist0': 'bdbaf4edb306ca79d8824c23917233357af7a9504cffb8ba235df4e6a1f35031', 'libmultipath0': '0dd10f8dee89a150b41f5334b3cdb0503ba85f29f6f2165d0403833e35875473'}  # gitleaks:allow - public source SHA256
TEXT = {'vobcopy': ['Verktyg för att kopiera DVD-VOB-filer till hårddisk', ['Kopierar .vob-filer från DVD till hårddisken och slår samman dem till en eller flera filer med namn hämtade från skivan. Det kontrollerar att det finns tillräckligt med ledigt utrymme på målenheten och jämför den kopierade storleken med storleken på DVD:n för att upptäcka eventuella fel.', 'Kan också spegla DVD-filminnehållet och kopiera enskilda angivna filer.']], 'xmrig': ['Snabb, öppen CPU/GPU-utvinnare och RandomX-testverktyg', ['XMRig är en snabb plattformsoberoende CPU/GPU-utvinnare med öppen källkod som stöder RandomX, KawPow, CryptoNight och GhostRider samt ett testverktyg för RandomX.']], 'hatop': ['Interaktiv ncurses-klient för haproxy', ['HATop är en interaktiv ncurses-klient som övervakar lastbalanseraren HAProxy för TCP/HTTP och visar statistik i realtid.', 'HATops utseende liknar top(1). Det stöder olika lägen för detaljerad statistik över alla konfigurerade proxyservrar och tjänster i nästan realtid. Det har också ett interaktivt kommandogränssnitt för haproxys Unix-uttag. Det gör att administratörer kan styra den aktuella haproxy-instansen direkt från hatop, till exempel ändra servervikt och sätta servrar i underhållsläge, med kortkommandon eller kommandogränssnittet och omedelbart följa resultaten.']], 'kthresher': ['Rensa bort oanvända kärnor', ['Verktyg för att ta bort oanvända kärnor som installerats automatiskt. Detta verktyg tar bort de kärnpaket som markerats som kandidater för automatisk borttagning. Paketen installeras vanligen via obevakad uppgradering eller metapaket. Som standard markeras den senaste kärnan och manuella installationer så att de aldrig tas bort automatiskt.', 'Tröskverk – en anordning som först skiljer axet från halmen och sedan skiljer sädeskornen från resten av axet.']], 'libcqrlib2': ['Bibliotek för kvaternionaritmetik och rotationsberäkningar', ['Kvaternioner är fyrdimensionella tal som bildar en associativ normerad divisionsalgebra över de reella talen. Enhetskvaternioner är ett praktiskt och effektivt sätt att representera orienteringar och rotationer i tre dimensioner.', 'CQRlib är en ANSI C-implementation av ett verktygsbibliotek för kvaternionaritmetik och kvaternionbaserade rotationsberäkningar.']], 'libhtml-lint-perl': ['Kontroll av HTML-fel i strängar eller filer', ['HTML::Lint är en HTML-tolk och syntaxkontroll skriven helt i Perl.', 'Skriptet ”weblint”, som tillhandahålls i det separata paketet ”weblint-perl”, är ett omslag kring HTML::Lint.', 'Du kan också titta på Apache::Lint som är ett mod_perl-omslag kring HTML::Lint.', 'För den som gör automatiserade tester med Test::More och liknande låter Test::HTML::Lint dig automatisera HTML-kontrollen.']], 'libigloo0t64': ['Allmänt C-körningsramverk för moderna programmeringsmönster', ['libigloo är ett allmänt ramverk för utveckling i C.', 'libigloo abstraherar minnesallokering, tillhandahåller högnivåtyper (inklusive stöd för att definiera sådana typer) och ger ett bibliotek för vanliga programmeringsproblem.']], 'liblingua-en-findnumber-perl': ['Modul för att hitta tal (även utskrivna) i engelsk text', ['Lingua::EN::FindNumber tillhandahåller ett reguljärt uttryck för att hitta tal i engelsk text. Det tillhandahåller också funktioner för att extrahera och bearbeta sådana tal.']], 'liblingua-en-inflect-number-perl': ['Perl-modul för att omvandla ord till singular eller plural', ['Modulen Lingua::EN::Inflect::Number utökar funktionaliteten i Lingua::EN::Inflect (paketet liblingua-en-inflect-perl) med tre nya funktioner.', 'number() tar ett ord och avgör dess numerus. Den returnerar om ordet står i singular eller plural eller är tvetydigt när båda formerna är möjliga.', 'Utifrån funktionen number() finns to_S() och to_PL(), som tar ett ord och uttryckligen omvandlar det till singular respektive plural. I Lingua::EN::Inflect kan oväntade saker hända om du försöker pluralisera ett ord som redan står i plural, men denna modul gör rätt.']], 'libmpathcmd0': ['Kommandobibliotek för multipath', ['Detta är körningsbiblioteket för att skicka kommandon till multipath-systemet eller -demonen.']], 'libmpathpersist0': ['Bibliotek för multipath-persistens', ['Detta är körningsbiblioteket för att hantera beständiga SCSI-reservationer på multipath-enheter.']], 'libmultipath0': ['Interna bibliotek för multipath-tools', ['Detta paket innehåller bibliotek som betraktas som interna för multipath-systemet eller -demonen. Inga andra paket än src:multipath-tools får använda symboler från biblioteken i detta paket.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
  if not row:
   continue
  source, old, raw, rank, release = row
  item = json.loads(raw)
  if sha(item['original_short'],item['original_long']) != source or candidate_sha(item) != old:
   raise ValueError('Revision mismatch: '+name)
  long = '\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',break_long_words=False,break_on_hyphens=False) for p in paras)
  if name == 'kde-config-screenlocker':
   parts = long.split('\n .\n')
   parts[3] = (' Information om PAM finns på dess webbplats\n'
               '       http://www.kernel.org/pub/linux/libs/pam/\n'
               ' Trots webbadressen är informationen inte specifik för Linux.')
   long = '\n .\n'.join(parts)
  revised = dict(item,candidate_short=short,candidate_long=long,language_checked=True,second_pass_checked=False,advisory_only=True)
  validate(revised)
  if structure_issues(item['original_long'],long) or issues(revised):
   raise ValueError('Language gate: '+name+' '+str(issues(revised)))
  selected.append((name,source,old,revised,rank,release))
 if not selected:
  return
 rows=[r[3] for r in selected]
 token=hashlib.sha256(json.dumps(rows,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 batch=SPOOL/('batch-'+token+'.json')
 if not batch.exists():
  batch.write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],check=True,cwd=ROOT,timeout=900)
 report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(batch.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 with db:
  for name,source,old,item,rank,release in selected:
   q=checks[name]; new=candidate_sha(item)
   if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new or q['source_sha256']!=source:
    print(name,'QA rejected',flush=True)
    continue
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?)",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
