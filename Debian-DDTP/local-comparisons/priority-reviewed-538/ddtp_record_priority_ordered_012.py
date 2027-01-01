#!/usr/bin/env python3
"""Record inspected source comparisons for the pinned priority revisions."""
import argparse,json,time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index,review_quality_rows
from ddtp_queue_correct_worker import dc,sha,candidate_sha,append
from ddtp_queue_review_corrected import canon,count
from ddtp_ordered_model_worker import read,previous_review_times,LOG
from ddtp_account_language_pass import EVIDENCE
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_structure_gate import structure_issues
ROOT=Path(__file__).resolve().parent
NOTES={'libkf5auth-data': ('Compared KAuth framework and privileged actions.', 'Checked KDE Frameworks 5 and the included data files.'), 'libspectre1': ('Compared the PostScript rendering library and API.', 'Checked document handling and the shared library designation.'), 'libtcl8.6': ('Compared Tcl embedding and cross-platform interpreted scripting.', 'Checked the runtime library, auxiliary code and thread support.'), 'gnome-calculator': ('Compared the graphical calculator and financial, logical and scientific modes.', 'Checked multiple-precision arithmetic and accuracy.'), 'kinfocenter': ('Compared the system and desktop overview.', 'Checked the separate modules and their centralized presentation.'), 'plasma-workspace-data': ('Compared Plasma Desktop, Mobile and Bigscreen base functionality.', 'Checked shared KCM screens, applets, libraries and data files.'), 'zenity-common': ('Compared GTK+ dialogs from shell scripts and the gdialog origin.', 'Checked the compatibility wrapper and architecture-independent files.'), 'libspelling-common': ('Compared GTK 4 spellchecking and its GNOME implementation origins.', 'Checked architecture-independent files including translations.')}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('account',choices=['axel','alma']);ap.add_argument('package',choices=NOTES)
 a=ap.parse_args();n=a.package
 pins=json.loads((ROOT/'DDTP-priority-inspected-012.json').read_text())[n]
 _,rows=current_submitted_index(ROOT);r=review_quality_rows(ROOT,rows)[n]
 s=r['source_sha256'];c=candidate_sha(r)
 if (s!=pins['source'] or c!=pins['candidate'] or sha(r['original_short'],r['original_long'])!=s
     or requires_scope_review(r['original_short'],r['original_long'])
     or RISK.search(r['original_short']+' '+r['original_long'])
     or structure_issues(r['original_long'],r['candidate_long'])):raise ValueError('Revision or scope changed')
 previous=previous_review_times(read(ROOT/'DDTP-documented-malin-reviews.jsonl')+read(LOG),a.account)
 if (n,s,c) not in previous:raise ValueError('Previous review unconfirmed')
 dc._XDG=Path.home()/f'.config/ddtp-translate/accounts/{a.account}'
 client=dc.DDTSSClient('sv')
 if not client.is_logged_in(a.account):raise RuntimeError('Session unavailable')
 q=next((x for x in client.get_package_statuses()['pending_review'] if x['package']==n),None)
 if not q or q['reviewed_by_you'] or count(q['note'])!=(1 if a.account=='axel' else 2):raise ValueError('Queue state changed')
 p=client.get_review_page(n)
 if (p['owner']!='yeager' or any(canon(p[k])!=canon(r[v]) for k,v in
     [('short_orig','original_short'),('long_orig','original_long'),('short_trans','candidate_short'),('long_trans','candidate_long')])):raise ValueError('Live text changed')
 append(EVIDENCE,dict(account=a.account,package=n,source_sha256=s,candidate_sha256=c,
  method='assistant_separate_source_comparison',compared_at=time.time(),note=NOTES[n][0 if a.account=='axel' else 1]))
 print(a.account,n,'source comparison recorded',flush=True)
if __name__=='__main__':main()
