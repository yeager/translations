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
EXPECTED_SOURCE = {'libmatekbd-common': '95e992dde2ba318e8d2cb4910e1e075148f210ce50218eebebb7c7c904d8914d', 'rng-tools-debian': 'bb77c97b12fa0932880816352fc6ccf6674412b4acc8f5b2fb4a61f220a488c0'}  # gitleaks:allow (public source SHA-256 hashes)
TEXT = {'libmatekbd-common': ['MATE-bibliotek för tangentbordskonfiguration (gemensamma filer)', ['libmatekbd erbjuder ett API för att hantera tangentbordet i MATE-program.', 'libmatekbdui erbjuder ett API för att visa ett grafiskt användargränssnitt för libmatekbd:s operationer.', 'Detta paket innehåller de filer som är oberoende av maskinarkitekturen.']], 'rng-tools-debian': ['Demon för användning av en slumptalsgenerator i maskinvara (klassisk version)', ['Demonen rngd fungerar som en brygga mellan en slumptalsgenerator i maskinvara (HWRNG), såsom de som finns i vissa Intel/AMD/VIA-kretsuppsättningar, och kärnans pseudorandom number generator (PRNG).', 'Den testar data som tas emot från HWRNG med testerna i FIPS 140-2 (2002-10-10) för att verifiera att de verkligen är slumpmässiga och matar sedan in slumpdata i kärnans entropipool.', 'Detta ökar bandbredden för enheten /dev/random med en källa som inte beror på yttre aktivitet. Det kan också förbättra kvaliteten (entropin) hos slumpmässigheten i /dev/random.', 'En HWRNG-kärnmodul såsom hw_random, eller någon annan källa till äkta entropi som är åtkomlig som en enhet eller FIFO, krävs för att använda paketet. Det är också möjligt att på ett säkert sätt tunnla entropi över nätverket och mata in den i rngd.', 'Detta är en inofficiell version av rng-tools, version 2, som den traditionellt distribuerades av Debian till och med utgåva 10 ”buster”. Den har ändrats kraftigt för att lägga till flertrådning och många nya funktioner. De flesta användare med nyare HWRNG:er eller HWRNG:er med hög bandbredd kan dock vilja installera den senaste versionen från rng-tools uppströms (paketerad som rng-tools5) i stället. Det paketet erbjuder effektivare stöd för dessa även om det saknar de nya funktionerna i denna version.']]}

def main():
 db = connect()
 selected = []
 for name, (short, paras) in TEXT.items():
  row = db.execute("SELECT source,candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared') ORDER BY CASE WHEN status IN ('model_pending','needs_check','qa_pending') THEN 0 ELSE 1 END,rank LIMIT 1", (name, EXPECTED_SOURCE[name])).fetchone()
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
   updated=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status IN ('model_pending','needs_check','qa_pending','assistant_compared')",(name,source,old)).rowcount
   if not updated:continue
   entry=dict(package=name,source_sha256=source,candidate_sha256=new,item=item,status='local_assistant_compared',compared_at=time.time(),independent_account_review=False,manual_note='Assistant compared the complete source and corrected Swedish text, including technical names and paragraph coverage.')
   if new==old:
    db.execute("UPDATE jobs SET status='assistant_compared',item=?,evidence=?,retry=0 WHERE package=? AND source=? AND candidate=?",(json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False),name,source,new))
   else:
    db.execute("INSERT INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'assistant_compared',?) ON CONFLICT(package,source,candidate) DO UPDATE SET item=excluded.item,evidence=excluded.evidence,status=excluded.status,retry=0 WHERE jobs.status='superseded'",(name,source,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(entry,ensure_ascii=False)))
   print(name,'local comparison recorded',flush=True)
 db.close()

if __name__=='__main__':main()
