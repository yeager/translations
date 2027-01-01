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
NOTES={'libkf5auth-data': 'Compared KAuth framework and privileged actions. Checked KDE Frameworks 5 and the included data files.', 'libspectre1': 'Compared the PostScript rendering library and API. Checked document handling and the shared library designation.', 'libtcl8.6': 'Compared Tcl embedding and cross-platform interpreted scripting. Checked the runtime library, auxiliary code and thread support.', 'gnome-calculator': 'Compared the graphical calculator and financial, logical and scientific modes. Checked multiple-precision arithmetic and accuracy.', 'kinfocenter': 'Compared the system and desktop overview. Checked the separate modules and their centralized presentation.', 'plasma-workspace-data': 'Compared Plasma Desktop, Mobile and Bigscreen base functionality. Checked shared KCM screens, applets, libraries and data files.', 'zenity-common': 'Compared GTK+ dialogs from shell scripts and the gdialog origin. Checked the compatibility wrapper and architecture-independent files.', 'libspelling-common': 'Compared GTK 4 spellchecking and its GNOME implementation origins. Checked architecture-independent files including translations.'}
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
