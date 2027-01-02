#!/usr/bin/env python3
"""One read-only full/compact model benchmark on the isolated 8081 service."""
import json
import os
import time
import urllib.request
from pathlib import Path

os.environ['DDTP_MODEL_PRIORITY'] = 'background'
os.environ['DDTP_MODEL_URL'] = 'http://127.0.0.1:8081/v1/chat/completions'
os.environ['DDTP_MODEL_LOCK'] = str(Path(__file__).with_name('.ddtp-model-benchmark.lock'))

from ddtp_current_submitted_revisions import current_submitted_index
import ddtp_model_account_review as model


def wait_health(seconds=90):
    deadline = time.monotonic() + seconds
    while time.monotonic() < deadline:
        try:
            with urllib.request.urlopen('http://127.0.0.1:8081/health', timeout=2) as response:
                if response.status == 200:
                    return
        except (OSError, TimeoutError):
            pass
        time.sleep(2)
    raise TimeoutError('isolated model not healthy')


def main():
    wait_health()
    _, rows = current_submitted_index(Path(__file__).resolve().parent)
    pairs = model.segments(rows['whiptail'])[:1]
    original = model.request_json
    for compact in (False, True):
        os.environ['DDTP_MODEL_COMPACT_RESPONSE'] = '1' if compact else '0'
        responses = []
        def capture(request):
            reply = original(request, timeout=180)
            responses.append(reply)
            return reply
        model.request_json = capture
        started = time.monotonic()
        try:
            verdicts = model.compare_segments_request(pairs, 'yeager')
            result = dict(compact=compact, elapsed_seconds=round(time.monotonic()-started, 2),
                          usage=responses[0].get('usage', {}), verdicts=verdicts)
        except Exception as error:
            result = dict(compact=compact, elapsed_seconds=round(time.monotonic()-started, 2),
                          error=type(error).__name__+': '+str(error)[:160])
        print(json.dumps(result, ensure_ascii=False), flush=True)
        model.request_json = original


if __name__ == '__main__':
    main()
