#!/usr/bin/env python3
"""Apply the explicitly documented assistant comparison using Malin's authorized account."""
import fcntl
import argparse
import json
import time
import ddtp_network_backoff as network
from pathlib import Path

from ddtp_queue_correct_worker import append, candidate_sha, dc, sha
from ddtp_queue_review_corrected import count, queue_item, review_one
from ddtp_write_gate import documented_assistant_review
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
LOG = ROOT/'DDTP-documented-malin-reviews.jsonl'


def main():
    if network.waiting():
        print('DDTSS transport cooldown; retry later', flush=True)
        return
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', choices=('450', '451', '452', '453', '455', '456', 'archive'), default='451')
    parser.add_argument('--package', default='libbaloowidgets-bin')
    args = parser.parse_args()
    if args.batch == 'archive':
        from ddtp_submitted_batch_index import submitted_batch_index
        records, rows = submitted_batch_index(ROOT)
        row = dict(rows[args.package], description_id=records[args.package]['description_id'])
    else:
        rows = json.loads((ROOT/f'DDTP-targeted-live-priority-{args.batch}.json').read_text())
        row = next(r for r in rows if r['package'] == args.package)
    source, candidate = row['source_sha256'], candidate_sha(row)
    if (sha(row['original_short'], row['original_long']) != source
            or requires_scope_review(row['original_short'], row['original_long'])
            or RISK.search(row['original_short']+' '+row['original_long'])):
        raise ValueError('Källunderlaget kräver granskning')
    with (ROOT/'.ddtp-documented-malin-review.lock').open('a') as lock:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        history = list(map(json.loads, LOG.read_text().splitlines())) if LOG.exists() else []
        key = dict(package=row['package'], account='malin', source_sha256=source,
                   candidate_sha256=candidate, review_method='assistant_source_check')
        prior = [r for r in history if all(r.get(k) == v for k, v in key.items())]
        preflight_only = (prior and all(r.get('status') == 'needs_check' and
                          r.get('error') == 'A documented manual assistant source comparison is required'
                          for r in prior))
        if prior and not preflight_only:
            raise ValueError('Tidigare försök måste stämmas av före nytt försök')
        dc._XDG = Path.home()/'.config/ddtp-translate/accounts/malin'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('malin'):
            raise RuntimeError('Malins session är inte tillgänglig')

        def verify_queue():
            item = queue_item(client, row['package'])
            if not item or item['reviewed_by_you'] or count(item['note']) != 0:
                raise ValueError('Revisionen väntar inte längre på första granskning')

        def before_post():
            verify_queue()
            append(LOG, dict(key, status='attempt_started', timestamp=time.time()))

        verify_queue()
        try:
            with documented_assistant_review(row['package'], 'malin', source, candidate):
                result = review_one(client, 'malin', row, row, expected_owner='yeager',
                    description_ids=[row['description_id']], before_post=before_post,
                    review_comment='Separat källjämförelse utförd av assistent på uppdrag.')
            append(LOG, dict(key, **result, timestamp=time.time()))
            print(row['package'], result['status'], flush=True)
        except Exception as exc:
            append(LOG, dict(key, status='needs_check', error=str(exc)[:250], timestamp=time.time()))
            raise


if __name__ == '__main__':
    main()
