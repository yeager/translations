#!/usr/bin/env python3
"""Read-only live comparison input for additional flagged descriptions."""
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc,sha,candidate_sha
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_autonomous_intake import write_json
root=Path(__file__).resolve().parent
_,old=current_submitted_index(root)
dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
c=dc.DDTSSClient('sv')
assert c.is_logged_in('yeager')
pending={x['package'] for x in c.get_package_statuses()['pending_review']}
out=[]
for name in ['libarray-utils-perl','libgtest-dev','matekbd-keyboard-display','libtext-markdown-perl']:
 if name not in old or name not in pending: continue
 time.sleep(10)
 p=c.get_review_page(name); r=old[name]
 out.append(dict(package=name,checked_at=time.time(),owner=p['owner'],source_short=p['short_orig'],source_long=p['long_orig'],source_sha256=sha(p['short_orig'],p['long_orig']),live_short=p['short_trans'],live_long=p['long_trans'],previous_candidate_sha256=candidate_sha(r),previous_matches=sha(p['short_trans'],p['long_trans'])==candidate_sha(r),source_matches=sha(p['short_orig'],p['long_orig'])==r['source_sha256']))
 write_json(root/'DDTP-language-preflight-006.json',out)
 print(name,p['owner'],out[-1]['source_matches'],out[-1]['previous_matches'],flush=True)
