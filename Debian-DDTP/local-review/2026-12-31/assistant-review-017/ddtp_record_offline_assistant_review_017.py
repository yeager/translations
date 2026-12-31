#!/usr/bin/env python3
"""Record targeted assistant source comparisons for exact local revisions."""
import json
import time
from pathlib import Path
from ddtp_offline_review import connect, sha, candidate_sha

NOTES = {
 'libsystemd0': 'Compared the full source and Swedish draft. The APIs, journal, service manager and D-Bus are all preserved.',
 'libmount1': 'Compared the full source and Swedish draft. Device mounting and both mount and umount helpers are preserved.',
 'libaudit-common': 'Compared the full source and Swedish draft. The configuration filename, libaudit dependency and associated manual page are preserved.',
}

def main():
 db = connect()
 count = 0
 for name, note in NOTES.items():
  with db:
   row = db.execute("SELECT source,candidate,item,evidence FROM jobs WHERE package=? AND status='model_pending' ORDER BY rank LIMIT 1", (name,)).fetchone()
   if not row:
    continue
   source, candidate, raw, evidence = row
   item = json.loads(raw)
   if sha(item['original_short'], item['original_long']) != source or candidate_sha(item) != candidate:
    raise ValueError('Revision mismatch: '+name)
   report_path = Path(json.loads(evidence)['qa_report'])
   report = json.loads(report_path.read_text())
   import hashlib
   batch = report_path.with_name(report_path.name.replace('-alla-granskningar.json','.json'))
   if hashlib.sha256(batch.read_bytes()).hexdigest() != report['batch_sha256']:
    raise ValueError('QA batch changed')
   q = next(q for q in report['rows'] if q['package'] == name)
   if not (q['all_five_reports_current'] and not q['lint_errors'] and q['source_sha256']==source and q['candidate_sha256']==candidate):
    raise ValueError('QA mismatch: '+name)
   entry = dict(package=name, source_sha256=source, candidate_sha256=candidate,
                item=item, status='local_assistant_compared', manual_note=note,
                compared_at=time.time(), independent_account_review=False)
   count += db.execute("UPDATE jobs SET status='assistant_compared',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
                       (json.dumps(entry, ensure_ascii=False), name, source, candidate)).rowcount
 print('Recorded local source comparisons', count)
 db.close()

if __name__ == '__main__':
 main()
