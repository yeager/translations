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
    'system-config-printer-common': 'Bakände och översättningsfiler för system-config-printer',
    'libsort-naturally-perl': 'Naturlig sortering – sortera lexikografiskt utom numeriska delar',
    'ibus-gtk3': 'Intelligent Input Bus – GTK 3-stöd',
    'libkf6pty-data': 'Abstraktion för pseudoterminaler (PTY)',
    'kde-style-breeze-data': 'Grafisk stil för Qt och KDE Software – datafiler',
    'qml6-module-org-kde-kirigamiaddons-formcard': 'Formcard-modul för QML',
    'libkleo-data': 'KDE PIM:s kryptografiska bibliotek – datafiler',
    'libkpim6mimetreeparser6': 'KDE PIM-bibliotek för tolkning av MIME-träd',
}
NOTES = {
    'qml6-module-org-kde-kirigamiaddons-formcard':
        'The English synopsis names formcard, while the body also names treeview. Both are retained as supplied.',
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
        if name == 'system-config-printer-common':
            long = long.replace('CUPS\n webbverktyg', 'CUPS webbverktyg')
            long = long.replace('CUPS webbverktyg för administration', 'CUPS webbaserade administrationsverktyg')
        elif name == 'libsort-naturally-perl':
            long = long.replace('övriga ordtecken', 'övriga tecken i ord')
        elif name == 'libkf6pty-data':
            long = long.replace('registrera utmp', 'registrera i utmp')
        elif name == 'libkpim6mimetreeparser6':
            long = long.replace('tolk för MIME-trädet', 'tolk för MIME-trädet')
        long = '\n .\n'.join(textwrap.fill(' '.join(p.split()),79,initial_indent=' ',
                    subsequent_indent=' ',break_long_words=False,break_on_hyphens=False)
                    for p in __import__('re').split(r'\n[ \t]*\.[ \t]*\n',long.strip()))
        row = dict(item,candidate_short=title,candidate_long=long,language_checked=True,
                   second_pass_checked=False,advisory_only=True,submitted=False,approved=False,
                   review_note=NOTES.get(name,'Compared the complete signed English and Swedish text.'))
        validate(row)
        if structure_issues(row['original_long'],long) or issues(row):
            raise ValueError('Language or structure gate: '+name+' '+str(issues(row)))
        output.append(row)
    path = ROOT/'DDTP-advisory-source-review-199.json'
    with path.open('x') as out:
        json.dump(output,out,ensure_ascii=False,indent=2);out.write('\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],
                   cwd=ROOT,check=True,timeout=900)
    print(len(output),'local drafts prepared; no submission or approval')


if __name__ == '__main__':
    main()
