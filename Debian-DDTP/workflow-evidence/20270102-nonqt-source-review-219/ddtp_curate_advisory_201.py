#!/usr/bin/env python3
"""Prepare source-checked local drafts without submitting or approving them."""
import hashlib
import json
import subprocess
import sys
import textwrap
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_review import connect
from ddtp_queue_review_corrected import canon
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues

ROOT = Path(__file__).resolve().parent
TITLES = {
    'xserver-xorg-video-amdgpu': 'X.Org X-server – AMDGPU-skärmdrivrutin',
    'dolphin': 'Filhanterare',
    'light-locker': 'Enkelt program för att låsa skärmen i lightDM',
    'ruby-ruby2-keywords': 'Bibliotek för källkodskompatibilitet mellan ruby2.7 och ruby3',
    'python3-typing-extensions': 'Typsystemets tillägg för Python (Python 3)',
    'libkf5config-data': 'Ramverk för konfigurationsinställningar för Qt',
    'libencode-locale-perl': 'Verktyg för att bestämma lokalinställningarnas teckenkodning',
    'libtbb12': 'Bibliotek för parallellism i C++ – körningsfiler',
}
NOTES = {
    'libencode-locale-perl':
        'The English uses Encode::encode for bytes to Unicode and decode for the reverse. The translation preserves those calls; the upstream discrepancy needs clarification.',
}


def main():
    verify_indexes()
    signed = {}
    for path in (INDEX/'Translation-en.xz', INDEX/'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(path):
            if package not in TITLES:
                continue
            short = lines[0].removeprefix('Description-en: ').removeprefix('Description: ')
            long = '\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5:
                signed[(package,md5)] = (short,long)
    db = connect()
    output = []
    for name,title in TITLES.items():
        rows = db.execute("SELECT source,candidate,item FROM jobs WHERE package=? AND status='manual_required'",
                          (name,)).fetchall()
        if len(rows) != 1:
            raise ValueError('Expected one held draft: '+name)
        source,previous,raw = rows[0]
        item = json.loads(raw)
        assert sha(item['original_short'],item['original_long']) == source
        assert candidate_sha(item) == previous
        original = signed.get((name,item['description_md5']))
        if (not original or canon(original[0]) != canon(item['original_short'])
                or canon(original[1]) != canon(item['original_long'])):
            raise ValueError('Signed source mismatch: '+name)
        long = item['candidate_long']
        import re
        replacements = {
            'light-locker': [('light-locker är en enkel skärmlåsare', 'light-locker är ett enkelt program för att låsa skärmen')],
            'libencode-locale-perl': [('POSIX-lokalsystemet', 'POSIX-systemet för lokalinställningar'),
                ('de språkkrav som användaren begär', 'de språkkonventioner som användaren har valt'),
                ('byte-strängar', 'bytesträngar'), ('locale-jargongen', 'terminologin för lokalinställningar')],
            'libkf5config-data': [('Centraliserad definition. Definiera', 'Centraliserad definition. Definiera')],
        }
        for old,new in replacements.get(name, []):
            pattern = r'\s+'.join(re.escape(word) for word in old.split())
            long,count = re.subn(pattern,new,long)
            if count != 1: raise ValueError('Unexpected wording: '+name)
        lines = []
        for line in long.splitlines():
            if len(line) <= 79:
                lines.append(line)
                continue
            indent = ' ' * (len(line) - len(line.lstrip()))
            lines.extend(textwrap.wrap(line, width=79, subsequent_indent=indent,
                                       break_long_words=False, break_on_hyphens=False))
        long = '\n'.join(lines)
        row = dict(item,candidate_short=title,candidate_long=long,language_checked=True,
                   second_pass_checked=False,advisory_only=True,submitted=False,approved=False,
                   review_note=NOTES.get(name,'Compared the complete signed English and Swedish text.'))
        validate(row)
        if structure_issues(row['original_long'],long) or issues(row):
            raise ValueError('Language or structure gate: '+name+' '+str(issues(row)))
        output.append(row)
    path = ROOT/'DDTP-advisory-source-review-201.json'
    with path.open('x') as out:
        json.dump(output,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)
    print(len(output),'local drafts prepared; no submission or approval')


if __name__ == '__main__':
    main()
