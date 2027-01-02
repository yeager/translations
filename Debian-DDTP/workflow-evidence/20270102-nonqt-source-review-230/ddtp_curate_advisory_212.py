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
    'totem-common': 'Datafiler för mediaspelaren Totem',
    'libtotem0': 'Huvudbibliotek för mediaspelaren Totem',
    'libkf5guiaddons-data': 'Tillägg till QtGui – datafiler',
    'libxml-namespacesupport-perl': 'Perl-modul med stöd för enkla generiska namnutrymmen',
    'gstreamer1.0-gtk3': 'GStreamer-insticksmodul för GTK+ 3',
    'libdee-1.0-4': 'Modell för synkronisering av flera instanser via D-Bus – delat bibliotek',
    'libfile-sharedir-perl': 'Modul för att hitta andra filer än kodfiler vid körning',
    'python3-cycler': 'Sammansättningsbar iterator för namngivna argument (Python 3)',
}
NOTES = {}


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
            'libkf5guiaddons-data': [('Qt-komponenter för färger, typsnitt och text',
                                     'Qt-komponenter för färger, teckensnitt och text')],
            'libxml-namespacesupport-perl': [('en karta från prefix till namnutrymmets URI',
                                             'en tabell som kopplar prefix till namnutrymmets URI')],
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
    path = ROOT/'DDTP-advisory-source-review-212.json'
    with path.open('x') as out:
        json.dump(output,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)
    print(len(output),'local drafts prepared; no submission or approval')


if __name__ == '__main__':
    main()
