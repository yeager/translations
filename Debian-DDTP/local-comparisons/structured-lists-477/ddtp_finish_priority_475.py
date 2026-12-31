#!/usr/bin/env python3
"""Finish the reviewed and hash-pinned live revisions in account order."""
import json,subprocess,sys,time
from pathlib import Path
from ddtp_queue_correct_worker import dc,candidate_sha,append
from ddtp_queue_review_corrected import canon
from ddtp_account_language_pass import EVIDENCE,load_passes,account_pass
from ddtp_ordered_model_worker import previous_review_times, read, LOG
ROOT=Path(__file__).resolve().parent
PINNED={'libdevmapper1.02.1': ('ff3872332b56ec55c67820c2f18c9a7f57e32bdd21d9af5760c7fe2dedda7ef7', '409e79bf938163d9ceea8dfa6c30ee021ddd10b154ac17ec6c6259254c0ffd94', 'Device Mapper, kärnutrymme, användarutrymme och ioctl beskrivs korrekt.'), 'sysvinit-utils': ('20163272fbf1bd2514c0a56997118cfe6c06bdae8fb7e6518116034c3c633ddd', 'ac79fa7bfb24dde774ef179870ebe373e18a53b598520a459c6174b551e7f2a8', 'System V-verktygen och de tre programnamnen är korrekt återgivna.'), 'python3-minimal': ('fd5db4546fddcf1054b1e864e48e905cfde66a92ee8c3b46361cc927eeab0eb6', 'f6df75d8f58965b9c716fe54f3ac5e408b8d8a25a3f5d7fb8f90d0cf622c0196', 'Tolken, modulerna och användningen vid uppstart motsvarar källtexten.'), 'sgml-base': ('69836f8f6ee8acdbc093c06e93dfd82fd33e00dc168b4af43937f5cb648cf7f2', 'd3c056709380bccf7b9cd732ec70c48c132e1af2d10244a82866fbc4123cc93f', 'SGML-katalogerna, policyutkastet och verktyget update-catalog är korrekt beskrivna.')}
ACCOUNT_NOTES={'libdevmapper1.02.1': {'malin': 'Device Mapper, kärnutrymme, användarutrymme och ioctl beskrivs korrekt.', 'axel': 'LVM, programvaru-RAID och gränssnittet för virtuella blockenheter återges korrekt.', 'alma': 'Texten beskriver drivrutinen och det delade bibliotekets konsekventa gränssnitt.'}, 'sysvinit-utils': {'malin': 'System V-verktygen och de tre programnamnen är korrekt återgivna.', 'axel': 'init-d-script, fstab-decode och killall5 är oförändrade, liksom lsb-base.', 'alma': 'Biblioteksskripten som läses in av init-skript beskrivs korrekt.'}, 'python3-minimal': {'malin': 'Tolken, modulerna och användningen vid uppstart motsvarar källtexten.', 'axel': 'Sökvägen till README.Debian och standardversionen python3 är bevarade.', 'alma': 'Den svenska texten återger den minimala delmängden och modulernas användning.'}, 'sgml-base': {'malin': 'SGML-katalogerna, policyutkastet och verktyget update-catalog är korrekt beskrivna.', 'axel': 'Alla sökvägar och katalogelement samt update-catalog(8) är bevarade.', 'alma': 'Stöd för katalogfiler och underhåll av rotkatalogfilen framgår av svenskan.'}}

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
 rows=json.loads((ROOT/'DDTP-priority-review-475.json').read_text())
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
       method='assistant_separate_source_comparison',compared_at=time.time(),note=ACCOUNT_NOTES[n][account]))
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
