#!/usr/bin/env python3
"""Prepare a local correction bound to the exact observed public Cairo text."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon

ROOT = Path(__file__).resolve().parent

def main():
    name = 'libcairomm-1.0-1v5'
    raw = (ROOT / 'DDTP-advisory-next-public-observations-003.jsonl').read_bytes()
    obs, = [r for r in map(json.loads, raw.splitlines()) if r['package'] == name]
    local, = [r['item'] for r in json.loads(
        (ROOT / 'DDTP-offline-direct-review-148.json').read_text()) if r['package'] == name]
    short, long = obs['expected_english']
    if (obs['description_id'] != 23470 or sha(short, long) != obs['source_sha256']
        or sha(local['original_short'], local['original_long']) != obs['source_sha256']):
        raise ValueError('Source identity mismatch')
    attempt, = [a for a in obs['attempts'] if a.get('description_id') == 23470]
    if (canon(attempt['english'][0]) != canon(short)
        or canon(attempt['english'][1]) != canon(long)):
        raise ValueError('Public English mismatch')
    old_short, old_long = attempt['swedish']
    if 'målsystem' not in old_long:
        raise ValueError('Public translation changed')
    row = dict(local, description_id=23470, candidate_short=old_short.strip(),
        candidate_long=' cairomm tillhandahåller C++-bindningar till grafikbiblioteket Cairo, ett\n plattformsoberoende bibliotek för kantutjämnad vektorbaserad rendering till\n flera olika bakändar.\n .\n Detta paket innehåller de delade biblioteken.',
        public_observation_sha256=hashlib.sha256(raw).hexdigest(),
        public_html_sha256=attempt['html_sha256'],
        previous_public_sha256=sha(old_short, old_long),
        review_note='Cairo target backends are rendering backends, not target systems.',
        language_checked=True, second_pass_checked=False, independent_account_review=False,
        advisory_only=True, submitted=False, approved=False)
    with (ROOT / 'DDTP-public-correction-23470.json').open('x') as out:
        json.dump([row], out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
