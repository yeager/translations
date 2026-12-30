#!/usr/bin/env python3
"""Resolve specific model terminology objections after source comparison."""
import fcntl, hashlib, json, time
from pathlib import Path
from ddtp_queue_correct_worker import sha, candidate_sha, append
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_package_flags import flag
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT=Path(__file__).resolve().parent
NOTES={
 'libedataserverui4-1.0-0t64':
  'Evolution Data Server is explicitly singular in the source explanation. GTK4 UI utility library is preserved by verktygsbibliotek för GTK4-gränssnitt.',
 'xfce4-power-manager-data':
  'Architecture-independent files means arkitekturoberoende filer. Battery and mains profiles, DPMS and CPU frequency are retained. The source has a doubled final period.',
 'network-manager-applet':
  'Program i meddelandefältet describes the notification-area applet; nm-applet is identified as the GTK GUI that monitors devices and controls connections. Ethernet, Wi-Fi, WWAN, PPPoE and VPN are retained.'
}
def main():
 raw=(ROOT/'DDTP-owner-live-language-audit-185.json').read_bytes()
 qa=json.loads((ROOT/'DDTP-owner-live-language-audit-185-alla-granskningar.json').read_text())
 assert qa['batch_sha256']==hashlib.sha256(raw).hexdigest()
 checks={r['package']:r for r in qa['rows']}
 _,current=current_submitted_index(ROOT)
 rows={r['package']:r for r in json.loads(raw)}
 log=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
 with (ROOT/'.ddtp-terminology-resolution-186.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  for name,note in NOTES.items():
   r=rows[name]; q=checks[name]; live=current[name]
   source=r['source_sha256']; candidate=candidate_sha(r)
   assert sha(r['original_short'],r['original_long'])==source
   assert live['source_sha256']==source and candidate_sha(live)==candidate
   assert q['source_sha256']==source and q['candidate_sha256']==candidate
   assert q['all_five_reports_current'] and not q['lint_errors']
   assert not requires_scope_review(r['original_short'],r['original_long'])
   assert not RISK.search(r['original_short']+' '+r['original_long'])
   history=[json.loads(l) for l in log.read_text().splitlines()] if log.exists() else []
   if any(x.get('package')==name and x.get('source_sha256')==source
      and x.get('candidate_sha256')==candidate and x.get('method')=='assistant_manual_source_comparison'
      and x.get('status')=='equivalent' for x in history):continue
   append(log,dict(package=name,source_sha256=source,candidate_sha256=candidate,
       method='assistant_manual_source_comparison',account_session='malin',
       status='equivalent',note=note,timestamp=time.time()))
   flag(name,'source_comparison_resolved',note,source,candidate)
   print(name,'source comparison recorded',flush=True)
if __name__=='__main__':main()
