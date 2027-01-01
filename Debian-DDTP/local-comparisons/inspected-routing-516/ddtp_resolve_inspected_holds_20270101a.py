#!/usr/bin/env python3
"""Resolve specific false-positive holds after assistant source comparison."""
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,candidate_sha,sha,append
from ddtp_queue_review_corrected import canon,count
from ddtp_malin_model_worker import package_review_lock,CHECKS
from ddtp_package_flags import flag,blocked_revisions
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
NOTES={'libtbb12': 'The Swedish preserves task-based parallelism, platform and threading abstraction, processor requirements and runtime files.', 'libxfce4windowing-0-0': 'The Swedish retains the Wayland utility library and system-independent windowing concepts, including screens, windows and workspaces.', 'vlc-bin': 'The Swedish retains the VideoLAN player, all listed media formats, discs, podcasts and streams, and the VLC executables.', 'libdbusmenu-qt5-2': 'The Swedish preserves the Qt implementation, menu import and export over D-Bus, and the libdbusmenu-qt2 shared library.', 'libyajl2': 'The Swedish retains the small fast JSON parser, incremental stream parsing and higher-level data representation.', 'libgpod4t64': 'The Swedish preserves the iPod content API, listing, modifying and saving files and playlists, and the shared library.', 'libsdl2-2.0-0': 'The Swedish retains the SDL 2 compatibility API over SDL 3, input and output access, replacement library and advice for new code.'}
def main():
 _,rows=current_submitted_index(ROOT)
 rows=review_quality_rows(ROOT,rows)
 blocked=blocked_revisions()
 dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in('malin'):raise RuntimeError('Malin session unavailable')
 queue={q['package']:q for q in client.get_package_statuses()['pending_review']}
 for name,note in NOTES.items():
  r=rows.get(name);q=queue.get(name)
  if not r or not q or q['reviewed_by_you'] or count(q['note'])!=0:continue
  source=r['source_sha256'];candidate=candidate_sha(r)
  if ((name,source,candidate) not in blocked or sha(r['original_short'],r['original_long'])!=source
      or requires_scope_review(r['original_short'],r['original_long'])
      or RISK.search(r['original_short']+' '+r['original_long'])
      or structure_issues(r['original_long'],r['candidate_long'])):continue
  with package_review_lock(name,wait=True) as acquired:
   if not acquired:continue
   time.sleep(10)
   page=client.get_review_page(name)
   if (page['owner']!='yeager' or canon(page['short_orig'])!=canon(r['original_short'])
       or canon(page['long_orig'])!=canon(r['original_long'])
       or canon(page['short_trans'])!=canon(r['candidate_short'])
       or canon(page['long_trans'])!=canon(r['candidate_long'])):continue
   append(CHECKS,dict(package=name,source_sha256=source,candidate_sha256=candidate,
       method='assistant_manual_source_comparison',account_session='malin',status='equivalent',
       note=note,timestamp=time.time()))
   flag(name,'source_comparison_resolved','Assistant checked the complete exact source and Swedish text. '+note,source,candidate)
   print(name,'source comparison recorded',flush=True)
if __name__=='__main__':main()
