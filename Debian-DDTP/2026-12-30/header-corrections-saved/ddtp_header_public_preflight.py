#!/usr/bin/env python3
"""Read-only public and queue preflight for header correction proposals."""
import fcntl
import json
import time
from pathlib import Path
from ddtp_current_submitted_revisions import current_submitted_index
from ddtp_queue_correct_worker import dc, candidate_sha
from ddtp_verify_public import public_description, difference_kind

ROOT = Path(__file__).resolve().parent
OUT = ROOT/'DDTP-header-public-preflight.jsonl'

def main():
    with (ROOT/'.ddtp-header-public-preflight.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        records, previous = current_submitted_index(ROOT)
        proposals = json.loads((ROOT/'DDTP-header-repair-proposals.json').read_text())
        provenance = {r['package']:r for r in json.loads(
            (ROOT/'DDTP-header-repair-provenance.json').read_text())}
        dc._XDG = Path.home()/'.config/ddtp-translate/accounts/yeager'
        client = dc.DDTSSClient('sv')
        if not client.is_logged_in('yeager'):
            raise RuntimeError('Verified Yeager session unavailable')
        statuses = client.get_package_statuses()
        pending = set(statuses['pending_translation']) | {
            row['package'] for row in statuses['pending_review']}
        for row in proposals:
            name = row['package']
            p = provenance[name]
            old = previous.get(name)
            record = records.get(name, {})
            result = dict(package=name, source_sha256=row['source_sha256'],
                proposed_candidate_sha256=candidate_sha(row), checked_at=time.time(),
                read_only=True, pending=name in pending, source_current_verified=False)
            try:
                if (not old or old['source_sha256'] != p['source_sha256']
                    or candidate_sha(old) != p['previous_candidate_sha256']
                    or candidate_sha(row) != p['proposed_candidate_sha256']):
                    result['status'] = 'local_revision_changed'
                else:
                    desc = record['description_id']
                    result['description_id'] = desc
                    _, short, long = public_description(name, desc)
                    if short is None:
                        result['status'] = 'not_public'
                    elif difference_kind(short,long,row['candidate_short'],row['candidate_long']) == 'match':
                        result['status'] = 'proposal_already_public'
                    elif difference_kind(short,long,old['candidate_short'],old['candidate_long']) == 'match':
                        result['status'] = 'previous_public_pending' if name in pending else 'previous_public'
                    else:
                        result['status'] = 'different_public_revision'
            except (OSError,ValueError,KeyError) as exc:
                result.update(status='read_error', error=str(exc)[:160])
            with OUT.open('a') as out:
                out.write(json.dumps(result,ensure_ascii=False)+'\n')
                out.flush()
            print(name,result['status'],flush=True)
            time.sleep(10)

if __name__ == '__main__':
    main()
