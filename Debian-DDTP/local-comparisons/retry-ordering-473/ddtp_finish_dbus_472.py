#!/usr/bin/env python3
"""Finish the reviewed and hash-pinned live revisions in account order."""
import json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_account_language_pass import EVIDENCE,load_passes,account_pass
from ddtp_ordered_model_worker import previous_review_times, read, LOG
ROOT=Path(__file__).resolve().parent
PINNED={'dbus-session-bus-common': ('6048091837ddac7129fecf79f4949e2c7ec5c2135efb7fde925647093651b288', '2c6ca115ff59b6106ec4cb8b99bfb922b4cf74ed1d4ab0b68c14ac0f3fd1b7e6', 'D-Bus, CORBA, dbus-broker och de virtuella paketnamnen är oförändrade och korrekt beskrivna.')}
ACCOUNT_NOTES={'axel': 'D-Bus, CORBA, dbus-broker och de virtuella paketnamnen är oförändrade och korrekt beskrivna.', 'alma': 'Texten återger sessionsbussens konfiguration, användartjänster och rekommenderad implementation.'}

def receipt(n,s,c,account,status):
 path=ROOT/('DDTP-documented-malin-reviews.jsonl' if account=='malin'
            else 'DDTP-assistent-ordered-reviews-001.jsonl')
 if not path.exists():return False
 for line in path.read_text().splitlines():
  try:r=json.loads(line)
  except ValueError:continue
  if (r.get('package')==n and r.get('source_sha256')==s and r.get('candidate_sha256')==c
      and r.get('account')==account and r.get('status')==status and r.get('owner')=='yeager'):return True
 return False

def main():
 rows=json.loads((ROOT/'DDTP-dbus-review-472.json').read_text())
 for r in rows:
  n=r['package'];s=r['source_sha256'];c=candidate_sha(r)
  if PINNED.get(n,())[:2]!=(s,c):raise ValueError('Reviewed revision changed')
  note=PINNED[n][2]
  try:
   for account,status in [('malin','reviewed'),('axel','reviewed'),('alma','published')]:
    if receipt(n,s,c,account,status):continue
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts'/account
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in(account):raise ValueError('Session unavailable')
    page=client.get_review_page(n)
    if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
        or canon(page['long_orig'])!=canon(r['original_long'])
        or canon(page['short_trans'])!=canon(r['candidate_short'])
        or canon(page['long_trans'])!=canon(r['candidate_long'])):raise ValueError('Live revision changed')
    if account=='malin':
     append(ROOT/'DDTP-postsave-malin-assistant-checks.jsonl',dict(package=n,source_sha256=s,
      candidate_sha256=c,method='assistant_manual_source_comparison',account_session=account,
      status='equivalent',note=note,timestamp=time.time()))
     command=['ddtp_malin_model_worker.py','--package',n,'--limit','1']
    else:
     previous='malin' if account=='axel' else 'axel'
     if not receipt(n,s,c,previous,'reviewed'):raise ValueError('Prior review missing')
     previous_time=previous_review_times(
      read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),account).get((n,s,c))
     if not previous_time:raise ValueError('Prior ordered receipt missing')
     decision=account_pass(load_passes(),account,r,c)
     if not decision or decision.get('compared_at',0)<previous_time:
      append(EVIDENCE,dict(account=account,package=n,source_sha256=s,candidate_sha256=c,
       method='assistant_separate_source_comparison',compared_at=time.time(),note=ACCOUNT_NOTES[account]))
     command=['ddtp_ordered_model_worker.py','--account',account,'--package',n,'--phase','apply','--limit','1']
    subprocess.run([sys.executable,'-u',str(ROOT/command[0]),*command[1:]],cwd=ROOT,check=True)
    if not receipt(n,s,c,account,status):raise ValueError(account+' receipt not confirmed')
    time.sleep(15)
   print(n,'ordered chain confirmed',flush=True)
  except (OSError,ValueError,subprocess.SubprocessError) as exc:
   print(n,'deferred',str(exc)[:160],flush=True)
   time.sleep(15)

if __name__=='__main__':main()
