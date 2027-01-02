#!/usr/bin/env python3
"""Prepare exact-source technical terminology corrections from observation 010."""
import hashlib
import json
import re
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
OBS = ROOT / 'DDTP-advisory-next-public-observations-010.jsonl'
ITEMS = {
    'krb5-multidev': (242537, 'bibliotek och huvudfiler', 'bibliotek och headerfiler',
                     'Development headers are headerfiler.'),
    'qml6-module-org-kde-ki18n': (321385, 'ett Gettext-omslag för Qt-baserad kod',
        'ett gränssnitt runt Gettext för Qt-baserad kod', 'Clarified the Gettext wrapper.'),
    'libopenblas0-pthread': (308114, 'ingår alla kärnor i biblioteket',
        'ingår alla beräkningskärnor i biblioteket', 'Distinguished computational kernels from CPU cores.'),
}

def main():
    raw = OBS.read_bytes()
    observations = {r['package']: r for r in map(json.loads, raw.splitlines())}
    for name, (desc_id, old, new, note) in ITEMS.items():
        obs = observations[name]
        short, long = obs['expected_english']
        attempt, = [a for a in obs['attempts'] if a.get('description_id') == desc_id]
        if (obs['description_id'] != desc_id or sha(short, long) != obs['source_sha256']
            or canon(attempt['english'][0]) != canon(short)
            or canon(attempt['english'][1]) != canon(long)):
            raise ValueError('Source mismatch: ' + name)
        old_short, old_long = attempt['swedish']
        paragraphs = [' '.join(p.split()) for p in re.split(r'\n[ \t]*\.[ \t]*\n', old_long.strip())]
        pattern = r'\s+'.join(re.escape(word) for word in old.split())
        changed = [re.subn(pattern, new, paragraph) for paragraph in paragraphs]
        if sum(count for _, count in changed) != 1:
            raise ValueError('Unexpected public Swedish: ' + name)
        target = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
             break_long_words=False, break_on_hyphens=False) for p, _ in changed)
        short_sv = old_short.strip()
        row = dict(package=name, description_id=desc_id, description_md5=obs['description_md5'],
            popcon_rank=obs['popcon_rank'], source_sha256=obs['source_sha256'],
            original_short=short, original_long=long, candidate_short=short_sv[:1].upper()+short_sv[1:],
            candidate_long=target, public_observation_sha256=hashlib.sha256(raw).hexdigest(),
            public_html_sha256=attempt['html_sha256'], previous_public_sha256=sha(old_short, old_long),
            review_note=note, language_checked=True, second_pass_checked=False,
            independent_account_review=False, advisory_only=True, submitted=False, approved=False)
        verify_current_signed_source(row)
        with (ROOT / f'DDTP-public-correction-{desc_id}.json').open('x') as out:
            json.dump([row], out, ensure_ascii=False, indent=2)
            out.write('\n')

if __name__ == '__main__':
    main()
