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
EXPECTED_SOURCE = {'libboost1.92-dev': '3e930d00bc7c17b0da4dbab7f1a18583cb41df18a77076212a2657f3d4c6308b', 'libjs-d3-format': 'aa3b8c5aa875d4dfe8f476cbb99f25b29aa03a197d65a931a36a478145bd9616'}  # gitleaks:allow - public source SHA256
TEXT = {'libboost1.92-dev': ('utvecklingsfiler för Boost C++ Libraries', ['Boosts webbplats tillhandahåller fria, kollegialt granskade, portabla C++-källkodsbibliotek. Tyngdpunkten ligger på bibliotek som fungerar bra med C++ Standard Library. Ett mål är att fastställa ”befintlig praxis” och tillhandahålla referensimplementationer så att Boost-biblioteken lämpar sig för framtida standardisering. Några av biblioteken har redan föreslagits för inkludering i C++ Standards Committees kommande C++ Standard Library Technical Report.', 'Detta paket tillhandahåller headerfiler för alla Boost-bibliotek.', 'Paketet för aritmetik med utökad precision libmpfrc++-dev eller libntl-dev krävs för att använda Boost.Multiprecisions omslag för respektive bibliotek.']), 'libjs-d3-format': ('formatering av tal för mänskliga läsare – webbläsarbibliotek', ['Ibland visar JavaScript inte tal som man förväntar sig. Om man skriver ut tiondelar i en naiv enkel loop kan man exempelvis få 0, 0.1, 0.2, 0.30000000000000004, 0.4, 0.5, 0.6000000000000001, 0.7000000000000001, 0.8, 0.9. Välkommen till binär flyttalsaritmetik!', 'Avrundningsfel är dock inte det enda skälet att anpassa talformatering. En tabell med tal bör formateras enhetligt för jämförelse. I exemplet ovan vore 0.0 bättre än 0. Stora tal bör ha grupperade siffror (till exempel 42,000) eller anges i vetenskaplig notation eller metriskt (4.2e+4, 42k). Valutor bör ha fast precision ($3.50). Rapporterade numeriska resultat bör avrundas till signifikanta siffror (4021 blir 4000). Talformat bör passa läsarens lokalinställningar (42.000,00 eller 42,000.00). Exemplen kan göras fler.', 'Att formatera tal för mänskliga läsare är syftet med d3-format, som är modellerat efter det lilla språket för formatspecifikationer i Python 3 (PEP 3101).', 'Detta paket innehåller det vanliga JS-biblioteket samt en minifierad version.'])}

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
