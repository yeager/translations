#!/usr/bin/env python3
"""Prepare a source-linked GMP development terminology correction."""
import hashlib
import json
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
OBS = ROOT / 'DDTP-advisory-next-public-observations-006.jsonl'

def main():
    raw = OBS.read_bytes()
    obs, = [r for r in map(json.loads, raw.splitlines()) if r['package'] == 'libgmp-dev']
    short, long = obs['expected_english']
    attempt, = [a for a in obs['attempts'] if a.get('description_id') == 78668]
    if (obs['description_id'] != 78668 or sha(short, long) != obs['source_sha256']
        or canon(attempt['english'][0]) != canon(short)
        or canon(attempt['english'][1]) != canon(long)):
        raise ValueError('Source mismatch')
    old_short, old_long = attempt['swedish']
    if 'huvudfiler' not in old_long:
        raise ValueError('Public Swedish changed')
    row = dict(package=obs['package'], description_id=78668,
        description_md5=obs['description_md5'], popcon_rank=obs['popcon_rank'],
        source_sha256=obs['source_sha256'], original_short=short, original_long=long,
        candidate_short='Utvecklingsverktyg för biblioteket för aritmetik med multipel precision',
        candidate_long=' Detta utvecklingspaket tillhandahåller headerfilerna och de symboliska\n länkarna som behövs för att kompilera och länka program som använder\n biblioteken i paketet libgmp10.\n .\n Både C- och C++-bindningar finns i paketet. Paketet libstdc++-dev krävs\n för att använda C++-bindningarna.\n .\n MPFR-biblioteket för flyttal med multipel precision ingick tidigare men\n har sedan dess flyttats till paketet libmpfr-dev.',
        public_observation_sha256=hashlib.sha256(raw).hexdigest(),
        public_html_sha256=attempt['html_sha256'],
        previous_public_sha256=sha(old_short, old_long),
        review_note='Header files are headerfiler, not huvudfiler. Multiprecision is arithmetic with multiple precision.',
        language_checked=True, second_pass_checked=False, independent_account_review=False,
        advisory_only=True, submitted=False, approved=False)
    verify_current_signed_source(row)
    with (ROOT / 'DDTP-public-correction-78668.json').open('x') as out:
        json.dump([row], out, ensure_ascii=False, indent=2)
        out.write('\n')

if __name__ == '__main__':
    main()
