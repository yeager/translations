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
NOTES={'gir1.2-gnomedesktop-3.0': ('Compared GnomeDesktop introspection data and GTK 3.', 'Checked the header files and static library reference in the source.'), 'python3-argcomplete': ('Compared bash/zsh and argparse requirements.', 'Checked dynamic argument and option completion, subparsers and Python 3.'), 'python3-setproctitle': ('Compared process titles as displayed by ps and top.', 'Checked forked child titles, example applications and Python 3.'), 'libpkcs11-helper1t64': ('Compared multiple PKCS#11 providers and token certificates.', 'Checked card events, session expiry and the limits of card content management.'), 'netavark': ('Compared the Rust network stack and OCI container applications.', 'Checked the source wording, which omits the first application name.'), 'plasma-desktop-data': ('Compared Plasma Desktop tools, widgets and visual effects.', 'Checked scalable graphics, KDE Plasma membership and shell data files.'), 'libslirp0': ('Compared the user-mode networking library and TCP/IP emulation.', 'Checked its use by virtual machines, containers and tools.'), 'python3-numpy-dev': ('Compared NumPy arrays, broadcasting and language integration.', 'Checked numerical capabilities and Python 3 development headers.'), 'python3-zope.interface': ('Compared Python object interfaces and API contracts.', 'Checked the Design by Contract methodology and Python 3 designation.')}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument('account',choices=['axel','alma']);ap.add_argument('package',choices=NOTES)
 a=ap.parse_args();n=a.package
 pins=json.loads((ROOT/'DDTP-priority-inspected-013.json').read_text())[n]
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
