#!/usr/bin/env python3
"""Stage a corrected Xinerama description after checking live source and QA."""
import fcntl
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_queue_correct_worker import candidate_sha,sha,dc
from ddtp_send_parallel import verify_description,validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues
from ddtp_advisory_triage import triage

ROOT=Path(__file__).resolve().parent
NAME='libxinerama1'
def main():
 batch=ROOT/'DDTP-archive-yeager-reviewed-559.json'
 if batch.exists():raise FileExistsError(batch)
 prior=next(r for r in json.loads((ROOT/'DDTP-archive-yeager-reviewed-433.json').read_text()) if r['package']==NAME)
 journal=[json.loads(l) for l in (ROOT/'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines()]
 if any(r['package']==NAME for r in journal):raise ValueError('Prior write requires reconciliation')
 assert sha(prior['original_short'],prior['original_long'])==prior['source_sha256']
 desc,published=verify_description(prior,delay=8,with_publication=True)
 if published:raise ValueError('Source already published')
 client=dc.DDTSSClient('sv')
 time.sleep(8)
 if NAME in {r['package'] for r in client.get_package_statuses()['pending_review']}:
  raise ValueError('Review already pending')
 target=(' libXinerama tillhandahåller ett klientgränssnitt i X Window System till\n'
 ' tillägget XINERAMA för X-protokollet.\n .\n'
 ' Tillägget Xinerama, även känt som panoramiX, gör att flera skärmar som är\n'
 ' anslutna till samma display kan betraktas som sammanhörande. Det ger\n'
 ' skrivbordsprogram en bättre bild av skärmarnas placering.\n .\n'
 ' Mer information om X.Org finns på: <URL:http://www.X.org>\n .\n'
 ' Denna modul finns på git://anongit.freedesktop.org/git/xorg/lib/libXinerama')
 row=dict(prior,candidate_long=target,review_stage='yeager_local',language_checked=True,
  second_pass_checked=True,live_source_checked=True,
  review_note='Compared Xinerama display terminology, X protocol names, monitor layout and both URLs; clarified X display versus physical monitor.')
 validate(row)
 if structure_issues(row['original_long'],target) or issues(row) or triage(row)['issues']:
  raise ValueError('Language or structure gate')
 assert candidate_sha(row)!=candidate_sha(prior)
 with tempfile.TemporaryDirectory(dir=ROOT) as temp:
  stage=Path(temp)/batch.name
  write_json(stage,[row])
  subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(stage)],cwd=ROOT,check=True)
  qa=json.loads(stage.with_name(stage.stem+'-alla-granskningar.json').read_text())
  assert qa['batch_sha256']==hashlib.sha256(stage.read_bytes()).hexdigest()
  assert qa['all_five_reports_current']==1 and not qa['lint_errors']
  with (ROOT/'.ddtp-independent-evidence.lock').open('a') as lock:
   fcntl.flock(lock,fcntl.LOCK_EX)
   evidence=ROOT/'DDTP-separate-language-reviews.json'
   reviews=json.loads(evidence.read_text())
   old=[r for r in reviews if r['package']==NAME]
   if any(r['source_sha256']!=prior['source_sha256'] or
          r['candidate_sha256']!=candidate_sha(prior) for r in old):
    raise ValueError('Unexpected prior comparison')
   if old:
    with (ROOT/'DDTP-separate-language-reviews-history.jsonl').open('a') as f:
     for r in old:f.write(json.dumps(r,ensure_ascii=False)+'\n')
     f.flush();os.fsync(f.fileno())
   reviews=[r for r in reviews if r['package']!=NAME]
   reviews.append(dict(package=NAME,batch=batch.name,source_sha256=row['source_sha256'],
    candidate_sha256=candidate_sha(row),review_method='local_assistant_source_comparison',
    review_note=row['review_note'],compared_at=time.time()))
   for p in Path(temp).iterdir():
    if p!=stage:shutil.copyfile(p,ROOT/p.name)
   os.replace(stage,batch)
   write_json(evidence,reviews)
 print('Staged corrected',NAME,'description',desc)
if __name__=='__main__':main()
