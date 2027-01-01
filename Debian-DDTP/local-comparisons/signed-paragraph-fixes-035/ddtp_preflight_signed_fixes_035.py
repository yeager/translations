#!/usr/bin/env python3
"""Read-only live comparison for signed fix proposals."""
import json
import time
from pathlib import Path
from ddtp_queue_correct_worker import dc, candidate_sha, sha
from ddtp_queue_review_corrected import canon
from ddtp_autonomous_intake import write_json

ROOT = Path(__file__).resolve().parent

def main():
    rows = json.loads((ROOT/'DDTP-signed-qa-fixes-035.json').read_text())
    dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
    client = dc.DDTSSClient('sv')
    if not client.is_logged_in('yeager'):
        raise RuntimeError('Verified Yeager session unavailable')
    statuses = client.get_package_statuses()
    pending = {r['package'] for r in statuses['pending_review']}
    result = []
    for row in rows:
        time.sleep(10)
        name = row['package']
        item = dict(package=name,source_sha256=row['source_sha256'],
                    signed_previous_sha256=row['signed_previous_sha256'],
                    proposed_sha256=candidate_sha(row),read_only=True,checked_at=time.time())
        if name in pending:
            page = client.get_review_page(name)
            item.update(owner=page['owner'],
                source_matches=(canon(page['short_orig']) == canon(row['original_short'])
                    and canon(page['long_orig']) == canon(row['original_long'])),
                live_source_sha256=sha(page['short_orig'],page['long_orig']),
                live_candidate_sha256=sha(page['short_trans'],page['long_trans']))
            item['state'] = ('pending_proposed' if item['live_candidate_sha256']==candidate_sha(row)
                else 'pending_signed' if item['live_candidate_sha256']==row['signed_previous_sha256']
                else 'pending_different')
        else:
            item['state'] = 'not_in_review_queue'
        result.append(item)
        write_json(ROOT/'DDTP-signed-fixes-035-live-preflight.json',result)
        print(name,item['state'],item.get('owner'),item.get('source_matches'),flush=True)

if __name__ == '__main__':
    main()
