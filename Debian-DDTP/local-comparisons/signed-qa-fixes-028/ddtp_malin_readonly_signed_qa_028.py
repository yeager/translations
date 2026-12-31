#!/usr/bin/env python3
"""Compare saved corrections separately in the Malin session without voting."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha, append
from ddtp_queue_review_corrected import canon, queue_item, count
from ddtp_model_account_review import compare, MODEL
from ddtp_malin_model_worker import package_review_lock
from ddtp_write_gate import documented_model_comparison_valid

ROOT=Path(__file__).resolve().parent
LOG=ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'

def main():
    rows=json.loads((ROOT/'DDTP-signed-qa-fixes-028.json').read_text())
    writes=[json.loads(line) for line in (ROOT/'DDTP-signed-force-submissions.jsonl').read_text().splitlines()]
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/malin'
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in('malin'):
        raise RuntimeError('Malin session unavailable')
    for row in rows:
        name,source,candidate=row['package'],row['source_sha256'],candidate_sha(row)
        assert sha(row['original_short'],row['original_long'])==source
        receipts=[r for r in writes if (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
                  ==(name,source,candidate) and r.get('status')=='saved_verified']
        if not receipts:continue
        with package_review_lock(name,wait=True) as acquired:
            if not acquired:continue
            history=[json.loads(line) for line in LOG.read_text().splitlines()] if LOG.exists() else []
            matches=[r for r in history if (r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
                     ==(name,source,candidate) and r.get('timestamp',0)>=max(x['timestamp'] for x in receipts)]
            if documented_model_comparison_valid(matches,'malin',row):
                print(name,'comparison already recorded',flush=True);continue
            queue=queue_item(client,name)
            if not queue or queue['reviewed_by_you'] or count(queue.get('note'))!=0:
                print(name,'queue changed; deferred',flush=True);continue
            page=client.get_review_page(name)
            fields=(('short_orig','original_short'),('long_orig','original_long'),
                    ('short_trans','candidate_short'),('long_trans','candidate_long'))
            if page['owner']!='yeager' or any(canon(page[a])!=canon(row[b]) for a,b in fields):
                print(name,'revision changed; deferred',flush=True);continue
            parts=compare(row,'malin')
            status='passed' if all(p['verdict']=='equivalent' for p in parts) else 'needs_check'
            append(LOG,dict(package=name,account='malin',account_session='malin',
                source_sha256=source,candidate_sha256=candidate,method='local_model_source_comparison',
                model=MODEL,status=status,segments=parts,timestamp=time.time(),
                note='Separat källjämförelse med lokal språkmodell i Malin-sessionen. Ingen röst avgiven.'))
            print(name,status,flush=True)
        time.sleep(15)

if __name__=='__main__':main()
