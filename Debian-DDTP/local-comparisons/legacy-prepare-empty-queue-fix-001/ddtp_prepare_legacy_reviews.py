#!/usr/bin/env python3
"""Prepare one locally reviewed legacy batch at a time. Never submit to DDTSS."""
import fcntl
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from ddtp_legacy_review_batch import ROOT, export, digest


def main():
    with (ROOT / '.ddtp-legacy-prepare.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return
        receipts = {}
        log = ROOT / 'DDTP-legacy-autobind-receipts.jsonl'
        if log.exists():
            for line in log.read_text().splitlines():
                try:
                    record = json.loads(line)
                    receipts[record['batch']] = record
                except (ValueError, KeyError, TypeError):
                    continue
        batches = sorted(p for p in ROOT.glob('DDTP-legacy-independent-*.json')
                         if re.fullmatch(r'DDTP-legacy-independent-\d{3}\.json', p.name))
        # Finish QA for an interrupted preparation before considering another batch.
        for batch in batches:
            qa = batch.with_name(batch.stem + '-alla-granskningar.json')
            manifest = batch.with_suffix('.manifest.json')
            if not manifest.exists():
                raise RuntimeError('Incomplete batch manifest: ' + batch.name)
            if not qa.exists():
                subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'), str(batch)],
                               cwd=ROOT, check=True)
                return
            receipt = receipts.get(batch.name)
            reviews = [ROOT / (prefix + batch.stem[-3:] + '.json') for prefix in
                       ('malin-independent-legacy-', 'model-local-legacy-')]
            if (not receipt or not any(p.is_file() and receipt.get('identity') ==
                    [digest(x) for x in (batch, qa, manifest, p)] for p in reviews)):
                return  # Keep the independent review queue bounded.
        number = max((int(p.stem[-3:]) for p in batches), default=0) + 1
        if number > 999:
            raise RuntimeError('Batch numbering exhausted')
        with tempfile.TemporaryDirectory(prefix='.ddtp-legacy-', dir=ROOT) as temp:
            batch = Path(temp) / f'DDTP-legacy-independent-{number:03d}.json'
            try:
                export(batch, 50)
            except ValueError as exc:
                if str(exc) != 'No eligible legacy comparisons':
                    raise
                print('No eligible legacy comparisons; waiting for new local drafts', flush=True)
                return
            batch.with_suffix('.manifest.json').replace(ROOT / batch.with_suffix('.manifest.json').name)
            batch.replace(ROOT / batch.name)
        print('Prepared', number, flush=True)
        subprocess.run([sys.executable, str(ROOT / 'ddtp_alla_granskningar.py'),
                        str(ROOT / f'DDTP-legacy-independent-{number:03d}.json')], cwd=ROOT, check=True)


if __name__ == '__main__':
    main()
