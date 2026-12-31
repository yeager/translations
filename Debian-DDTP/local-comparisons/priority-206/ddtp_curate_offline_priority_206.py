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
EXPECTED_SOURCE = {'libmime-charset-perl': 'e67c194509b62f6d2ef82fd735b94725d8b99a1edb366ee0818a21cf94db6025', 'python3-numexpr': '6cd7ccc856e11c7e941a9e67880f4c2eb4b5662167d0ae0b4a71c95e439696f4', 'ruby-text': 'f4fc0e90b8ab9f8253951e80044c5d3a7ab410a2a13d406145e949405a40bc44'}
TEXT = {'libmime-charset-perl': ['modul för information om MIME-teckenuppsättningar', ['MIME::Charset tillhandahåller information om teckenuppsättningar som anges i MIME-formatet (Multipurpose Internet Mail Extensions). Det används ofta för att beskriva teckenuppsättningar och kodningsinformation för meddelanden på Internet.', 'Den här modulen gör det möjligt att arbeta med teckenuppsättningar och kodningar, och erbjuder en enkel funktion för att konvertera mellan dem.']], 'python3-numexpr': ['snabb utvärderare av arrayuttryck för Python 3 och NumPy', ['Numexpr-paketet utvärderar arrayuttryck med flera operatorer många gånger snabbare än NumPy kan. Det accepterar uttrycket som en sträng, analyserar det, skriver om det på ett mer effektivt sätt och kompilerar det till snabbare Python-kod vid körning. Det är det näst bästa alternativet till att skriva uttrycket i C och kompilera det med en specialiserad just-in-time-kompilator (JIT), dvs. det kräver ingen kompilator vid körning.']], 'ruby-text': ['samling av textalgoritmer för Ruby', ['En samling textalgoritmer: Levenshtein, Soundex, Metaphone, Double Metaphone, Figlet, Porter Stemming. Biblioteket kan användas för att utöka String och jämföra strängar med fel eller använda andra algoritmer för strängjämförelse.']]}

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
