#!/usr/bin/env python3
"""Generate signed-source translation drafts without requiring DDTSS."""
import fcntl
import json
import os
import subprocess
import sys
from pathlib import Path
from ddtp_local_translate import REVISION, digest

ROOT = Path(__file__).resolve().parent
MODEL_PYTHON = Path.home() / '.local/share/ddtp-local-translate/bin/python'


def pending(draft, reference):
    rows = json.loads(draft.read_text())
    retry_limits = 81 <= int(draft.name.split('-')[3]) <= 87
    latest = {}
    if reference.exists():
        with reference.open() as stream:
            for line in stream:
                try:
                    row = json.loads(line)
                    latest[(row['package'], row['input_sha256'], row['model_revision'])] = row
                except (ValueError, KeyError):
                    continue
    def finished(row):
        key = (row['package'], digest([row['original_short'], *row['original_paragraphs']]), REVISION)
        prior = latest.get(key)
        return bool(prior and not (retry_limits and prior.get('status') == 'needs_check'
                                  and prior.get('reason') == 'input exceeds 384 tokens'))
    return any(not finished(row) for row in rows)


def main():
    with (ROOT / '.ddtp-offline-producer.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('Producer already running', flush=True)
            return
        drafts = sorted(ROOT.glob('DDTP-debian-fallback-*-utkast.json'))
        draft = reference = None
        for path in drafts:
            number = path.name.split('-')[3]
            ref = ROOT / f'DDTP-debian-fallback-{number}-local-reference.jsonl'
            if pending(path, ref):
                draft, reference = path, ref
                break
        if draft is None:
            number = max((int(p.name.split('-')[3]) for p in drafts), default=0) + 1
            if number > 999:
                raise RuntimeError('Fallback batch namespace exhausted')
            draft = ROOT / f'DDTP-debian-fallback-{number:03d}-utkast.json'
            reference = ROOT / f'DDTP-debian-fallback-{number:03d}-local-reference.jsonl'
            subprocess.run([sys.executable, str(ROOT / 'ddtp_build_debian_fallback.py'),
                            '--output', str(draft), '--limit', '500'], cwd=ROOT, check=True)
            if not json.loads(draft.read_text()):
                # An empty output is not a batch. Keep the next run from
                # consuming another batch number for the same index.
                draft.unlink()
                print('No further eligible signed sources in current index', flush=True)
                return
        print('Local draft batch', draft.name, flush=True)
        env = dict(os.environ, HF_HUB_OFFLINE='1', TRANSFORMERS_OFFLINE='1',
                   TOKENIZERS_PARALLELISM='false')
        retry = ['--retry-token-limits'] if 81 <= int(draft.name.split('-')[3]) <= 87 else []
        subprocess.run([str(MODEL_PYTHON), '-u', str(ROOT / 'ddtp_local_translate.py'),
                        '--input', str(draft), '--output', str(reference), '--limit', '500', *retry],
                       cwd=ROOT, env=env, check=True)


if __name__ == '__main__':
    main()
