#!/usr/bin/env python3
"""Read pending corrections for four signed QA findings without changing DDTSS."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha
from ddtp_queue_review_corrected import canon
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent
BATCHES=('DDTP-signed-qa-fixes-023.json','DDTP-signed-qa-fixes-025.json')

def main():
    rows={r['package']:r for f in BATCHES for r in json.loads((ROOT/f).read_text())}
    dc._XDG=Path.home()/'.config/ddtp-translate/accounts/yeager'
    client=dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise RuntimeError('Verified Yeager session unavailable')
    pending={r['package']:r for r in client.get_package_statuses()['pending_review']}
    results=[]
    for name,row in rows.items():
        time.sleep(10)
        result=dict(package=name,source_sha256=row['source_sha256'],
            proposed_sha256=candidate_sha(row),signed_previous_sha256=row['signed_previous_sha256'],
            checked_at=time.time(),read_only=True)
        if name not in pending:
            result['state']='not_pending_review'
        else:
            page=client.get_review_page(name)
            source_ok=(canon(page['short_orig'])==canon(row['original_short'])
                and canon(page['long_orig'])==canon(row['original_long']))
            proposed=(canon(page['short_trans'])==canon(row['candidate_short'])
                and canon(page['long_trans'])==canon(row['candidate_long']))
            result.update(owner=page['owner'],source_matches=source_ok,
                live_short=page['short_trans'],live_long=page['long_trans'],
                state='source_changed' if not source_ok else
                      'proposed_pending' if proposed else 'different_pending',
                review_note=pending[name].get('note'))
        results.append(result)
        write_json(ROOT/'DDTP-signed-qa-pending-read-026.json',results)
        print(name,result['state'],flush=True)

if __name__=='__main__':main()
