#!/usr/bin/env python3
"""Prepare source-linked corrections from the ninth public observation batch."""
import hashlib
import json
import re
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
OBS = ROOT / 'DDTP-advisory-next-public-observations-009.jsonl'
ITEMS = {
    'libxrender-dev': (248270, 'C-huvudfiler', 'C-headerfiler',
                       'C header files are headerfiler.'),
    'libzxing4': (322141, 'förbättringar av både körtid och funktioner',
                  'förbättringar av körnings- och detekteringsprestandan',
                  'The source describes runtime and detection performance.'),
    'python3-mergedeep': (289632,
        'Detta bibliotek gör att du kan slå samman två eller flera dictionary-objekt i Python rekursivt utan att ändra ursprungsobjekten.',
        'Detta bibliotek kan slå samman ordböcker på djupet utan att ändra källordböckerna, eller slå samman data i en befintlig ordbok.',
        'Restored the alternative of merging into an existing dictionary.'),
    'bison': (87632, None, None, 'Parser generators produce syntaxanalysatorer.'),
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
        short_sv = old_short.strip()
        if name == 'bison':
            if 'tolkgenerator' not in short_sv or 'tolkgenerator' not in paragraphs[0]:
                raise ValueError('Unexpected Bison wording')
            short_sv = 'YACC-kompatibel generator för syntaxanalysatorer'
            paragraphs[0] = ('Bison är en allmän generator för syntaxanalysatorer som omvandlar en '
                'grammatikbeskrivning för en kontextfri LALR(1)-grammatik till ett C-program '
                'som analyserar enligt grammatiken. När du behärskar Bison kan du utveckla '
                'syntaxanalysatorer för en mängd språk, från dem som används i enkla '
                'skrivbordskalkylatorer till komplexa programmeringsspråk.')
        else:
            pattern = r'\s+'.join(re.escape(word) for word in old.split())
            changed = [re.subn(pattern, new, paragraph) for paragraph in paragraphs]
            if sum(count for _, count in changed) != 1:
                raise ValueError('Unexpected Swedish: ' + name)
            paragraphs = [paragraph for paragraph, _ in changed]
        target = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
             break_long_words=False, break_on_hyphens=False) for p in paragraphs)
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
