#!/usr/bin/env python3
"""Prepare a source-linked image annotation terminology correction."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_submit_public_correction_23470 import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
OBS = ROOT / 'DDTP-advisory-next-public-observations-005.jsonl'
OUTPUT = ROOT / 'DDTP-public-correction-277736.json'

def main():
    raw = OBS.read_bytes()
    obs, = [r for r in map(json.loads, raw.splitlines())
            if r['package'] == 'libkimageannotator-common']
    short, long = obs['expected_english']
    attempt, = [a for a in obs['attempts'] if a.get('description_id') == 277736]
    if (obs['description_id'] != 277736 or sha(short, long) != obs['source_sha256']
        or canon(attempt['english'][0]) != canon(short)
        or canon(attempt['english'][1]) != canon(long)):
        raise ValueError('Source mismatch')
    old_short, old_long = attempt['swedish']
    if old_long.count('kommentera bilder') != 1:
        raise ValueError('Public Swedish changed')
    row = dict(package=obs['package'], description_id=277736,
        description_md5=obs['description_md5'], popcon_rank=obs['popcon_rank'],
        source_sha256=obs['source_sha256'], original_short=short, original_long=long,
        candidate_short=old_short.strip().capitalize(),
        candidate_long=' Biblioteket kImageAnnotator tillhandahåller verktyg för att annotera bilder.\n Det används av projektet ksnip.\n .\n Detta paket tillhandahåller de arkitekturoberoende filer som biblioteket\n använder, inklusive översättningsfilerna.',
        public_observation_sha256=hashlib.sha256(raw).hexdigest(),
        public_html_sha256=attempt['html_sha256'],
        previous_public_sha256=sha(old_short, old_long),
        review_note='Bildannotering includes graphical annotations, not just comments.',
        language_checked=True, second_pass_checked=False, independent_account_review=False,
        advisory_only=True, submitted=False, approved=False)
    verify_current_signed_source(row)
    with OUTPUT.open('x') as out:
        json.dump([row], out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
