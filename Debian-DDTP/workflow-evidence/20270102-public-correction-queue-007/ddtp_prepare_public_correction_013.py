#!/usr/bin/env python3
"""Prepare exact-source technical terminology corrections from observation 011."""
import hashlib
import json
import re
import textwrap
from pathlib import Path
from ddtp_queue_correct_worker import sha
from ddtp_queue_review_corrected import canon
from ddtp_public_correction_source import verify_current_signed_source

ROOT = Path(__file__).resolve().parent
OBS = ROOT / 'DDTP-advisory-next-public-observations-013-snapshot-0247ebf4c44a.jsonl'
ITEMS = {
    'gnome-shell-extension-prefs': (331439, 'verktyg för GNOME Shell-tillägg – övergångspaket', 'grafiskt verktyg för att aktivera och inaktivera GNOME Shell-tillägg – övergångspaket',
                                     'Restore the enable/disable function in the synopsis.'),
    'qml6-module-org-kde-milou': (280784, 'det är mer inriktat på sökning', 'Milou är mer inriktad på sökning',
                                  'Check agreement with Milou.'),
    'tigervnc-standalone-server': (288312, 'Servern skapar en bildskärm', 'Servern skapar en virtuell skärmbild',
                                  'Clarify the virtual display and correct the VNC synopsis.'),
}

def main():
    for name, (desc_id, old, new, note) in ITEMS.items():
        raw = OBS.read_bytes()
        observations = {r['package']: r for r in map(json.loads, raw.splitlines())}
        if (ROOT / f'DDTP-public-correction-{desc_id}.json').exists():
            continue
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
        short_sv = old_short.strip()
        if name == 'tigervnc-standalone-server':
            if 'virtuella nätverksdatorer' not in short_sv:
                raise ValueError('Unexpected public short Swedish: ' + name)
            short_sv = short_sv.replace('server för virtuella nätverksdatorer', 'VNC-server')
        if name == 'gnome-shell-extension-prefs':
            if short_sv.count(old) != 1:
                raise ValueError('Unexpected public short Swedish: ' + name)
            short_sv = short_sv.replace(old, new)
        matches = 1 if name == 'gnome-shell-extension-prefs' else sum(count for _, count in changed)
        if matches != 1:
            raise ValueError('Unexpected public Swedish: ' + name)
        target = '\n .\n'.join(textwrap.fill(p, 79, initial_indent=' ', subsequent_indent=' ',
             break_long_words=False, break_on_hyphens=False) for p, _ in changed)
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
