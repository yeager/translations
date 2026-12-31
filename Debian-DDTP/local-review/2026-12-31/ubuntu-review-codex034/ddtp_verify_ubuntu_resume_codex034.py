#!/usr/bin/env python3
"""Resume live read-only checks without bypassing shared transport backoff."""
import json
import time
from pathlib import Path
from ddtp_send_parallel import verify_description
from ddtp_queue_correct_worker import dc
from ddtp_autonomous_intake import write_json
import ddtp_network_backoff as network

ROOT = Path(__file__).resolve().parent

def wait_for_network():
    while state := network.waiting():
        time.sleep(max(1, min(30, state['retry_after'] - time.time())))

def main():
    for batch, output in (
        ('DDTP-ubuntu-proposals-codex034.json', 'DDTP-ubuntu-live-preflight-codex034.json'),
        ('DDTP-ubuntu-equivalent-codex034.json', 'DDTP-ubuntu-equivalent-live-preflight-codex034.json'),
    ):
        rows = json.loads((ROOT / batch).read_text())
        path = ROOT / output
        prior = json.loads(path.read_text()) if path.exists() else []
        results = {r['package']: r for r in prior}
        while True:
            wait_for_network()
            try:
                queue = {r['package'] for r in dc.DDTSSClient('sv').get_package_statuses()['pending_review']}
                break
            except Exception as exc:
                if not network.transport_error(exc):
                    raise
                network.record_failure()
        for r in rows:
            name = r['package']
            old = results.get(name, {})
            if (old.get('source_live_exact') and old.get('source_sha256') == r['source_sha256']
                    and old.get('candidate_sha256') == r['candidate_sha256']):
                continue
            while True:
                wait_for_network()
                try:
                    desc, published = verify_description(r, delay=10, with_publication=True)
                    result = dict(package=name, source_sha256=r['source_sha256'],
                        candidate_sha256=r['candidate_sha256'], checked_at=time.time(),
                        pending_review=name in queue, description_id=desc,
                        source_live_exact=True, public_swedish_available=published)
                    break
                except Exception as exc:
                    if network.transport_error(exc):
                        network.record_failure()
                        continue
                    result = dict(package=name, source_sha256=r['source_sha256'],
                        candidate_sha256=r['candidate_sha256'], checked_at=time.time(),
                        pending_review=name in queue, source_live_exact=False,
                        error=type(exc).__name__ + ': ' + str(exc)[:180])
                    break
            results[name] = result
            write_json(path, list(results.values()))
            print(name, result['source_live_exact'], flush=True)

if __name__ == '__main__':
    main()
