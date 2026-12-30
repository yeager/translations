#!/usr/bin/env python3
"""Check exact saved signed-source corrections against the public DDTP pages."""
import argparse
import fcntl
import json
import time
from pathlib import Path

import ddtp_network_backoff as network
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_queue_review_corrected import public_exact

ROOT = Path(__file__).resolve().parent
LOG = ROOT / 'DDTP-signed-live-publication.jsonl'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--batch', help='Restrict checks to one correction batch')
    args = parser.parse_args()
    import re
    if args.batch and not re.fullmatch(r'DDTP-signed-qa-fixes-\d{3}\.json', args.batch):
        parser.error('Invalid batch')
    with (ROOT / '.ddtp-signed-live-publication.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        batches = [ROOT / args.batch] if args.batch else sorted(ROOT.glob('DDTP-signed-qa-fixes-???.json'))
        rows = {(r['package'], r['source_sha256'], candidate_sha(r)): r
                for batch in batches for r in json.loads(batch.read_text())
                if sha(r['original_short'], r['original_long']) == r['source_sha256']}
        verified = set()
        if LOG.exists():
            for line in LOG.read_text().splitlines():
                r = json.loads(line)
                if r.get('status') == 'public_exact':
                    verified.add((r.get('package'), r.get('source_sha256'),
                                  r.get('candidate_sha256'), r.get('description_id')))
        receipts = {}
        for line in (ROOT / 'DDTP-signed-force-submissions.jsonl').read_text().splitlines():
            r = json.loads(line)
            key = (r.get('package'), r.get('source_sha256'), r.get('candidate_sha256'))
            if r.get('status') == 'saved_verified' and r.get('description_id') and key in rows:
                receipts[key] = r
        for key, receipt in receipts.items():
            if (*key, receipt['description_id']) in verified:
                continue
            if network.waiting():
                return
            row = rows[key]
            try:
                match = public_exact(key[0], row['original_short'], row['original_long'],
                                     row['candidate_short'], row['candidate_long'],
                                     description_ids=[receipt['description_id']])
                result = 'public_exact' if match else 'not_public_exact'
            except (OSError, ValueError) as exc:
                result = 'check_error'
                if network.transport_error(exc):
                    network.record_failure()
            record = dict(package=key[0], source_sha256=key[1], candidate_sha256=key[2],
                          description_id=receipt['description_id'], status=result, timestamp=time.time())
            with LOG.open('a') as out:
                out.write(json.dumps(record) + '\n')
            print(key[0], result, flush=True)
            time.sleep(10)


if __name__ == '__main__':
    main()
