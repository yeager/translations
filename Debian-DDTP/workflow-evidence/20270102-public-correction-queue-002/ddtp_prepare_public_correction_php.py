#!/usr/bin/env python3
"""Prepare exact-source PHP descriptions with the general-purpose meaning restored."""
import hashlib
import json
import re
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
ITEMS = [('php-gd', 334040, 'DDTP-advisory-next-public-observations-006.jsonl'),
         ('php', 334030, 'DDTP-advisory-next-public-observations-008.jsonl'),
         ('php-mysql', 334048, 'DDTP-advisory-next-public-observations-008.jsonl')]

def main():
    for name, desc_id, filename in ITEMS:
        raw = (ROOT / filename).read_bytes()
        obs, = [r for r in map(json.loads, raw.splitlines()) if r['package'] == name]
        short, long = obs['expected_english']
        attempt, = [a for a in obs['attempts'] if a.get('description_id') == desc_id]
        if (obs['description_id'] != desc_id or sha(short, long) != obs['source_sha256']
            or canon(attempt['english'][0]) != canon(short)
            or canon(attempt['english'][1]) != canon(long)):
            raise ValueError('Source mismatch: ' + name)
        old_short, old_long = attempt['swedish']
        target, count = re.subn(r'ett vanligt(?:,| och)?\s+allmänt använt skriptspråk med öppen källkod',
            'ett allmänt använt skriptspråk för allmän användning med öppen källkod', old_long)
        if count != 1:
            raise ValueError('Unexpected public Swedish: ' + name)
        paragraphs = re.split(r'\n[ \t]*\.[ \t]*\n', target.strip())
        target = '\n .\n'.join(textwrap.fill(' '.join(p.split()), 79, initial_indent=' ',
             subsequent_indent=' ', break_long_words=False, break_on_hyphens=False) for p in paragraphs)
        short_sv = old_short.strip()
        row = dict(package=name, description_id=desc_id, description_md5=obs['description_md5'],
            popcon_rank=obs['popcon_rank'], source_sha256=obs['source_sha256'],
            original_short=short, original_long=long,
            candidate_short=short_sv[:1].upper()+short_sv[1:], candidate_long=target,
            public_observation_sha256=hashlib.sha256(raw).hexdigest(),
            public_html_sha256=attempt['html_sha256'], previous_public_sha256=sha(old_short, old_long),
            review_note='Restored general-purpose separately from widely-used.',
            language_checked=True, second_pass_checked=False, independent_account_review=False,
            advisory_only=True, submitted=False, approved=False)
        verify_current_signed_source(row)
        with (ROOT / f'DDTP-public-correction-{desc_id}.json').open('x') as out:
            json.dump([row], out, ensure_ascii=False, indent=2)
            out.write('\n')

if __name__ == '__main__':
    main()
