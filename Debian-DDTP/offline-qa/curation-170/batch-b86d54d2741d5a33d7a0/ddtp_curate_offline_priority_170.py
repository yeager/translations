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
EXPECTED_SOURCE = {'gpsd': '383dcefdac2978afa563b83f59242b067977a8456c192e02a1837feba948083a', 'texlive-lang-polish': '641cbf1df6ae44baaf40cad9e4e32699b740252b432c562f19bd5bb64833a6e0'}  # gitleaks:allow - public source SHA256
TEXT = {'gpsd': ['Global Positioning System – bakgrundsprocess', ['Tjänsten gpsd kan övervaka en eller flera GPS-enheter som är anslutna till en värddator och göra alla data om sensorernas position och rörelser tillgängliga för förfrågningar på TCP-port 2947.', 'Med gpsd kan flera GPS-klientprogram dela åtkomsten till enheterna utan konflikter eller dataförlust. gpsd svarar också på förfrågningar i ett format som är betydligt lättare att tolka än de olika standarder som GPS-enheterna använder.', 'Här ingår också de vanliga verktygen ubxtool och gpsctl för att konfigurera den lokala maskinvaran samt ntpshmmon för att kontrollera genererade referensklockdata.']], 'texlive-lang-polish': ['TeX Live: polska', ['Stöd för polska.', 'Detta paket innehåller följande CTAN-paket:', 'babel-polish – Babel-stöd för polska', 'bredzenie – En polsk version av ”lorem ipsum…” i form av ett LaTeX-paket', 'cc-pl – Polskt tillägg till typsnitten Computer Concrete', 'gustlib – Plain-makron för mycket av kärn- och extrafunktionaliteten, från GUST', 'gustprog – Verktygsprogram för polska TeX-användare', 'hyphen-polish – Polska avstavningsmönster.', 'lshort-polish – Introduktion till LaTeX på polska', 'mex – Polska format för TeX', 'mwcls – Polska dokumentklasser', 'pl – Polskt tillägg till typsnitten Computer Modern', 'polski – Sätt polska dokument med LaTeX och polska typsnitt', 'przechlewski-book – Exempel från Przechlewskis LaTeX-bok', 'qpxqtx – Polska makron och typsnitt med stöd för Pagella/pxfonts och Termes/txfonts', 'tap – TeX-makron för sättning av komplexa tabeller', 'tex-virtual-academy-pl – Webbsidor om användning av TeX på polska', 'texlive-pl – TeX Live-handboken (polska)', 'utf8mex – Verktyg för att skapa format som läser polsk inmatning']]}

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
