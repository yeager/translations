#!/usr/bin/env python3
"""Correct the pending libdw development-library description before review."""
import argparse
import fcntl
import json
import re
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, correct_one, candidate_sha, sha, append, review_count
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_package_flags import flag

ROOT=Path(__file__).resolve().parent
BATCH=ROOT/'DDTP-libdw-owner-correction.json'
JOURNAL=BATCH.with_suffix('.jsonl')
NAME='libdw-dev'

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--apply',action='store_true')
 args=ap.parse_args()
 with (ROOT/'.ddtp-libdw-owner.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  if not BATCH.exists():
   receipts,rows=current_submitted_index(ROOT)
   old=rows[NAME]
   assert receipts[NAME]['status']=='saved_verified'
   assert sha(old['original_short'],old['original_long'])==old['source_sha256']
   assert 'Only link to the static version' in old['original_long']
   paragraphs=[
    'libdw1t64 tillhandahåller ett bibliotek för åtkomst till DWARF-felsökningsinformation som lagrats i ELF-filer.',
    'Detta paket innehåller utvecklingsbibliotek och headerfiler för libdw1.',
    'Det innehåller också en statisk version av libdw. Länka endast till den statiska versionen i särskilda fall och när du inte behöver något från ebl-bakändarna.'
   ]
   long='\n .\n'.join(textwrap.fill(p,79,initial_indent=' ',subsequent_indent=' ',
                break_long_words=False,break_on_hyphens=False) for p in paragraphs)
   row=dict(old,candidate_short='Bibliotek för DWARF-felsökningsinformation (utvecklingsfiler)',
            candidate_long=long,previous_sha256=candidate_sha(old),
            review_note='Källjämförelse av DWARF, headerfiler och villkoren för statisk länkning.')
   validate(row)
   assert not structure_issues(row['original_long'],long)
   write_json(BATCH,[row])
   subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(BATCH)],check=True,cwd=ROOT)
  row=json.loads(BATCH.read_text())[0]
  qa=json.loads(BATCH.with_name(BATCH.stem+'-alla-granskningar.json').read_text())
  import hashlib
  q=qa['rows'][0]
  assert qa['batch_sha256']==hashlib.sha256(BATCH.read_bytes()).hexdigest()
  assert q['all_five_reports_current'] and not q['lint_errors']
  assert q['source_sha256']==row['source_sha256'] and q['candidate_sha256']==candidate_sha(row)
  if not args.apply:
   print('Prepared',BATCH.name);return
  if JOURNAL.exists():
   print('Existing attempt requires reconciliation');return
  dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
  client=dc.DDTSSClient('sv')
  assert client.is_logged_in('yeager')
  queue=client.get_package_statuses()['pending_review']
  matches=[r for r in queue if r['package']==NAME]
  if len(matches)>1:
   # DDTSS also lists the owner's own submission under "Reviewed by you".
   # Accept the duplicate only when both sections link to the same entry.
   time.sleep(10)
   _,body=client._request('https://ddtp.debian.org/ddtss/index.cgi/sv/')
   ids=set(re.findall(r'forreview/'+re.escape(NAME)+r'\?(\d+)',body))
   if len(ids)!=1 or len({r.get('note') for r in matches})!=1:
    print('Ambiguous review entries; no write');return
  if not matches or any(review_count(r.get('note'))!=0 for r in matches):
   print('Revision has entered review or is ambiguous; no write');return
  page=client.get_review_page(NAME)
  if (page['owner']!='yeager' or sha(page['short_orig'],page['long_orig'])!=row['source_sha256']
      or sha(page['short_trans'],page['long_trans'])!=row['previous_sha256']):
   print('Live revision changed; no write');return
  flag(NAME,'manual_hold','Superseded terminology and static linking wording',
       row['source_sha256'],row['previous_sha256'])
  base=dict(package=NAME,source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row))
  append(JOURNAL,dict(base,status='attempt_started',timestamp=time.time()))
  try:
   result=correct_one(client,'yeager',dict(row,translation_sha256=row['previous_sha256']),
       owner_edit=True,initial_only=True,expected_owner='yeager',expected_review_count=0)
   append(JOURNAL,dict(result,timestamp=time.time()))
   print(NAME,result['status'],flush=True)
  except Exception as exc:
   append(JOURNAL,dict(base,status='needs_check',error=str(exc)[:160],timestamp=time.time()))
   raise
if __name__=='__main__':main()
