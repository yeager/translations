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
EXPECTED_SOURCE = {'libodfgen-0.1-1': '2ba78609cee684dd76953b4f12d80624cc7850174eacea04cf76ddd1386ee2e5', 'asterisk-config': 'a4b2be3b6563153ff0fcafc1720b8a880076229113c8308370fe57d1f86a51e4', 'python3-numpydoc': '04bcbf615d4a46daae226c26bea15da2bae50b195be9246f20a72dcb0b562952', 'liblog-dispatch-perl': 'db057685c607a00ddc783fddd5ac02985baff4eedac786a6806636ef40748037'}  # gitleaks:allow (public source hashes)
TEXT = {'libodfgen-0.1-1': ['Bibliotek för att skapa ODF-dokument', ['Libodfgen är ett bibliotek som kan skapa ODF-dokument från API-anrop till libwpd och libwps.']], 'asterisk-config': ['Konfigurationsfiler för Asterisk', ['Asterisk är en telefonväxel (PBX) och verktygslåda för telefoni med öppen källkod.', 'Detta paket innehåller standardkonfigurationsfilerna för Asterisk.', 'Med programmet asterisk-config-custom i paketet asterisk kan du skapa ett ersättningspaket för asterisk-config.']], 'python3-numpydoc': ['Sphinx-tillägg med stöd för docstrings i NumPy-format – Python 3', ['Detta paket definierar flera tillägg för dokumentationssystemet Sphinx som levereras i Python-paketet numpydoc. De ger särskilt stöd för docstring-formatet i NumPy i Sphinx.']], 'liblog-dispatch-perl': ['Vidarebefordrar meddelanden till flera Log::Dispatch::*‑objekt', ['Log::Dispatch är en samling Perl-moduler som kan logga meddelanden till flera utdataenheter, var och en med en lägsta och högsta loggnivå. Det är utformat för att enkelt kunna underklassas, både för att skapa en ny vidarebefordrare och framför allt för att skapa nya utdataenheter.', 'Det tillåter också återanropsfunktioner för meddelandeformatering både globalt (på vidarebefordrarnivå) och lokalt (för loggningsobjektet). Det ger större flexibilitet och minskar behovet av underklassning.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared','local_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
