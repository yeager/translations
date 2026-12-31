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
EXPECTED_SOURCE = {'rust-llvm': '4b2656212a2e6a246d71e42d5a189d8c2f59642611a52c434c8431d42da0e619', 'mate-user-share-common': 'e8eb6804771919803933e9116504dd5c539a2b79d70aa802122459ef679ce2ec'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'rust-llvm': ['LLVM-integrering för Rust', ['Rust är ett uttrycksbaserat språk med klammerparenteser och blockstruktur. Det liknar visuellt C-språkfamiljen men skiljer sig avsevärt i syntaktiska och semantiska detaljer. Det är utformat med ”programmering i stor skala” i åtanke, alltså att skapa och upprätthålla både abstrakta och operationella gränser som bevarar stora systems integritet, tillgänglighet och samtidighet.', 'Det stöder en blandning av imperativ procedurprogrammering, samtidiga aktörer, objektorienterad programmering och rent funktionella stilar. Rust stöder också generisk programmering och metaprogrammering i både statiska och dynamiska former.', 'Detta paket innehåller symboliska länkar för integrering med LLVM-verktyg såsom lld och grcov samt hjälpprogrammet wasm-component-ld för målet wasm-wasip2.']], 'mate-user-share-common': ['Offentlig fildelning på användarnivå via WebDAV (gemensamma filer)', ['MATE user share är ett litet verktyg som binder samman olika fria program för att göra fildelning på användarnivå enkel.', 'Programmet är avsett att köras i bakgrunden när användaren är inloggad. När fildelning aktiveras startas en WebDAV-server som delar mappen $HOME/Public. Delningen annonseras sedan för alla datorer i det lokala nätverket med mDNS/rendezvous så att den visas under Nätverk i GNOME.', 'Den DAV-server som används är Apache, så den måste vara installerad. Avahi eller Howl används för mDNS-stöd, så något av dem måste vara installerat och mDNSResolver måste köras.', 'Detta paket innehåller de arkitekturoberoende filerna.']]}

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
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
