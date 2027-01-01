#!/usr/bin/env python3
"""Read ahead for a few ranked, reviewed drafts. Never writes to DDTSS."""
import fcntl
from itertools import islice
import json
import time
from pathlib import Path
from ddtp_archive_submit_worker import ready_batches,read_lines,ROOT,JOURNAL
from ddtp_revision_selection import replacements,obsolete,already_done
from ddtp_content_scope import requires_scope_review
from ddtp_account_language_pass import load_passes
from ddtp_submission_readiness import ready
from ddtp_popcon_rank import package_rank
from ddtp_send_parallel import verify_description
import ddtp_preflight_cache as cache

def candidates():
    latest={r['package']:r for r in read_lines(JOURNAL)}
    manifest=replacements()
    passes=load_passes()
    holds=json.loads((ROOT/'DDTP-source-holds.json').read_text())
    for batch in ready_batches(latest):
        for row in sorted(json.loads(batch.read_text()),key=lambda r:(package_rank(r),r['package'])):
            if (not ready(row,passes) or obsolete(row,batch.name,manifest) or already_done(row,latest,manifest)
                or requires_scope_review(row['original_short'],row['original_long'])
                or holds.get(row['package'],{}).get('source_sha256')==row['source_sha256']):
                continue
            yield row

def main():
    with (ROOT/'.ddtp-preflight-worker.lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        rows = []
        refreshed = 0
        while True:
            try:
                # Building the ranked queue loads the full review evidence.
                # Reuse a short snapshot between reads; the writer still
                # validates every live revision before any submission.
                if not rows or time.monotonic() - refreshed >= 120:
                    rows = list(islice(candidates(), 32))
                    refreshed = time.monotonic()
                work=next((r for r in rows if cache.get(r,allow_published=True) is None),None)
                if work is None:
                    time.sleep(30);continue
                desc,published=verify_description(work,delay=8,with_publication=True)
                cache.put(work,desc,published)
                print(work['package'],'preflight cached',flush=True)
            except Exception as exc:
                print('Preflight deferred',type(exc).__name__,flush=True)
                time.sleep(60)

if __name__=='__main__':main()
