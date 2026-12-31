#!/usr/bin/env python3
"""Finish the reviewed and hash-pinned live revisions in account order."""
import json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_account_language_pass import EVIDENCE,load_passes,account_pass
from ddtp_ordered_model_worker import previous_review_times, read, LOG
ROOT=Path(__file__).resolve().parent
PINNED={'libuv1t64': ('efee2ebe7ac1e51c841aef7cae97830200e4b6ce7e4d796a312e397c74051363', '2ceb00a879aaec044ee6a5df518a544d25fe0465c15fe98a4fea2218f2e24a5a', 'Händelseloopar, socklar, tidtagare, DNS, trådar, rör, arbetsköer och dynamiska bibliotek motsvarar källtexten.'), 'libtwolame0': ('74e824509bec7791cf431de22a0551b1d18387fe79fedebc77de3e18c5af3264', '1c480a535f868534a530c21c6c6ee1c8af90d3fdceeaaab5ba30c5a1dac715de', 'Kodaren, ursprunget, MP3-begränsningen, ersättningen för lager 3 och det delade biblioteket bevaras.'), 'libfwupd3': ('01be537272e5bbe0b88d6c3f437f24d837c2447619174524ad35252e8f83526e', '48fc92fbd1f6c051f2db42ba0af316ffbc0bffd1b2a2f2417350e5d714548c1c', 'Demonens funktion, grafiskt gränssnitt, kommandoradsverktyg, D-Bus, tekniker och referens bevaras.'), 'im-config': ('80625d1e97e28205db39aa8e80521618ae7ff3489b739e5c0adf7bd4c19ea122', '93b021741cdc0bf6ac8768e41eac968510be5d83b36795f2b9bd7735beb4eea6', 'X11, Wayland, CJK, IBus, XIM, GTK, Qt och Clutter samt kommandot motsvarar källtexten.'), 'libkf6filemetadata-data': ('a66296b7e68ae65c9016ff6803baf5271a356076161ab57542ef40cc06294a57', '19b201e09066223e23978ace15919a88d2f3d567eb1656c786588aa37f3b7ef0', 'Bibliotekets uppgift och kopplingen till KDE återges.'), 'libkscreenlocker6': ('52713ff154a166b1e4d54b6b9038b2cf483103bcce305dc137327399a20993df', 'd536091024171727c00920e4efb73b56cb4908ea62035b90c18eb3b83d5a745e', 'KDE-modulen, PAM, lösenordskontrollen, plattformarna och referensen återges.'), 'cmake': ('a2a79de8bb454e3a779f7c6db67d5177bdad59d746e44e3f9d337665a8487e91', '7bd11a35afd667a57d16bbce6437aa173dd7a207397146d3ecc6c06ce51c2321', 'Plattformsoberoende konfiguration, byggfiler, arbetsytor och generering motsvarar källtexten.')}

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
 rows=json.loads((ROOT/'DDTP-targeted-live-priority-462.json').read_text())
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
       method='assistant_separate_source_comparison',compared_at=time.time(),note=note))
     command=['ddtp_ordered_model_worker.py','--account',account,'--package',n,'--phase','apply','--limit','1']
    subprocess.run([sys.executable,'-u',str(ROOT/command[0]),*command[1:]],cwd=ROOT,check=True)
    if not receipt(n,s,c,account,status):raise ValueError(account+' receipt not confirmed')
    time.sleep(15)
   print(n,'ordered chain confirmed',flush=True)
  except dc.DDTSSError as exc:
   from ddtp_package_flags import flag
   if 'no longer available for review' in str(exc):
    flag(n,'publication_check','DDTSS review page no longer available',s,c)
   print(n,'deferred DDTSS',str(exc)[:160],flush=True)
   time.sleep(15)
  except (OSError,ValueError,subprocess.SubprocessError) as exc:
   print(n,'deferred',str(exc)[:160],flush=True)
   time.sleep(15)

if __name__=='__main__':main()
