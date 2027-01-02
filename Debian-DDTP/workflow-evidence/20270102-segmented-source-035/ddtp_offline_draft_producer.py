#!/usr/bin/env python3
"""Generate signed-source translation drafts without requiring DDTSS."""
import fcntl
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from ddtp_local_translate import REVISION, digest, retryable_translation_failure

ROOT = Path(__file__).resolve().parent
MODEL_PYTHON = Path.home() / '.local/share/ddtp-local-translate/bin/python'


def batch_number(draft):
    match = re.fullmatch(r'DDTP-debian-fallback-(\d{3})-utkast\.json', draft.name)
    return int(match.group(1)) if match else None


def pending(draft, reference):
    rows = json.loads(draft.read_text())
    number = batch_number(draft)
    retry_limits = number is not None and 81 <= number <= 87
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
        source = [row['original_short'], *row['original_paragraphs']]
        return bool(prior and not (retry_limits and retryable_translation_failure(prior, source)))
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
            number = batch_number(path)
            if number is None:
                continue
            ref = ROOT / f'DDTP-debian-fallback-{number:03d}-local-reference.jsonl'
            if pending(path, ref):
                draft, reference = path, ref
                break
        if draft is None:
            number = max((n for p in drafts if (n := batch_number(p)) is not None), default=0) + 1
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
        number = batch_number(draft)
        retry = ['--retry-token-limits'] if number is not None and 81 <= number <= 87 else []
        subprocess.run([str(MODEL_PYTHON), '-u', str(ROOT / 'ddtp_local_translate.py'),
                        '--input', str(draft), '--output', str(reference), '--limit', '500', *retry],
                       cwd=ROOT, env=env, check=True)


if __name__ == '__main__':
    main()
