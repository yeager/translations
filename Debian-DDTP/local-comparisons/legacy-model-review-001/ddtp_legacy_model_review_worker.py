#!/usr/bin/env python3
"""Run one bounded local model review step for the oldest prepared legacy batch."""
import re

from ddtp_legacy_model_review import ROOT, run


def next_batch(root=ROOT):
    for batch in sorted(root.glob('DDTP-legacy-independent-*.json')):
        match = re.fullmatch(r'DDTP-legacy-independent-(\d{3})\.json', batch.name)
        if not match:
            continue
        if not (root / f'malin-independent-legacy-{match[1]}.json').exists() and not (
                root / f'model-local-legacy-{match[1]}.json').exists() and (
                root / f'DDTP-legacy-independent-{match[1]}-alla-granskningar.json').exists():
            return batch
    return None


def main():
    import fcntl
    with (ROOT / '.ddtp-legacy-model-review.lock').open('a') as lock:
        try: fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError: return
        batch = next_batch()
        if batch:
            print(batch.name, 'checkpointed', run(batch, max_groups=2), flush=True)


if __name__ == '__main__': main()
