#!/usr/bin/env python3
"""Read-only isolated benchmark of grounded compact reviews."""
import hashlib
import json
import os
import time
from pathlib import Path

os.environ['DDTP_MODEL_PRIORITY'] = 'background'
os.environ['DDTP_MODEL_LOCK'] = str(Path(__file__).with_name('.ddtp-model-benchmark.lock'))

from ddtp_grounded_compact import compare
from ddtp_model_account_review import segments

ENDPOINT = 'http://127.0.0.1:8081/v1/chat/completions'
ROOT = Path(__file__).resolve().parent
SAMPLES = [(496, 'ruby-test-unit'), (494, 'php-psr-cache'),
           (495, 'libgmic1'), (491, 'audacity-data')]


def samples():
    for batch, package in SAMPLES:
        path = ROOT / f'DDTP-parent-reviewed-{batch}.json'
        row = next(r for r in json.loads(path.read_text()) if r['package'] == package)
        report = json.loads((ROOT / f'malin-independent-{batch}.json').read_text())
        ref = next(r for r in report['rows'] if r['package'] == package)
        assert ref['verdict'] == 'equivalent'
        assert report['batch_sha256'] == hashlib.sha256(path.read_bytes()).hexdigest()
        yield package, segments(row), 'equivalent', 'independently reviewed local batch'
    yield 'synthetic-omission', [('Supports audio recording and playback',
                                  'Stöder ljudinspelning')], 'incorrect', 'synthetic omission'
    yield 'synthetic-negation', [('Does not support image editing',
                                  'Stöder bildredigering')], 'incorrect', 'synthetic negation'


def main():
    for name, pairs, expected, provenance in samples():
        start = time.monotonic()
        result = dict(sample=name, expected=expected, provenance=provenance,
                      segments=len(pairs), endpoint='isolated local 8081')
        try:
            verdicts, usage = compare(pairs, ENDPOINT)
            result.update(verdicts=verdicts, usage=usage, accepted=True,
                          matches_reference=all(v['verdict'] == expected for v in verdicts))
        except (ValueError, KeyError, TypeError, OSError) as exc:
            result.update(accepted=False, error=type(exc).__name__+': '+str(exc)[:160],
                          matches_reference=False)
        result['elapsed_seconds'] = round(time.monotonic()-start, 2)
        print(json.dumps(result, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
