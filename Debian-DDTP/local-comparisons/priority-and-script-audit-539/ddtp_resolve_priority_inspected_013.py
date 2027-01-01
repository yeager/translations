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
NOTES={'gir1.2-gnomedesktop-3.0': 'Compared GnomeDesktop introspection data and GTK 3. Checked the header files and static library reference in the source.', 'python3-argcomplete': 'Compared bash/zsh and argparse requirements. Checked dynamic argument and option completion, subparsers and Python 3.', 'python3-setproctitle': 'Compared process titles as displayed by ps and top. Checked forked child titles, example applications and Python 3.', 'libpkcs11-helper1t64': 'Compared multiple PKCS#11 providers and token certificates. Checked card events, session expiry and the limits of card content management.', 'netavark': 'Compared the Rust network stack and OCI container applications. Checked the source wording, which omits the first application name.', 'plasma-desktop-data': 'Compared Plasma Desktop tools, widgets and visual effects. Checked scalable graphics, KDE Plasma membership and shell data files.', 'libslirp0': 'Compared the user-mode networking library and TCP/IP emulation. Checked its use by virtual machines, containers and tools.', 'python3-numpy-dev': 'Compared NumPy arrays, broadcasting and language integration. Checked numerical capabilities and Python 3 development headers.', 'python3-zope.interface': 'Compared Python object interfaces and API contracts. Checked the Design by Contract methodology and Python 3 designation.'}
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
  if (sha(r['original_short'],r['original_long'])!=source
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
   if (name,source,candidate) in blocked: flag(name,'source_comparison_resolved','Assistant checked the complete exact source and Swedish text. '+note,source,candidate)
   print(name,'source comparison recorded',flush=True)
if __name__=='__main__':main()
