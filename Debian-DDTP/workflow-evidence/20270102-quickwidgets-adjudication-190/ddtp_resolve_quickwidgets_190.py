#!/usr/bin/env python3
"""Record source adjudication for the held Qt Quick Widgets revision."""
import hashlib
import json
import time
from pathlib import Path

from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_offline_review import connect
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_queue_review_corrected import canon
from ddtp_package_flags import blocked_revisions, flag
from ddtp_structure_gate import structure_issues
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

ROOT = Path(__file__).resolve().parent
NAME = 'libqt6quickwidgets6'
SOURCE = '1084b7afa9e50f4629f5c82811d9ead06a2b535da9d9dc6ef27bc1aaa902e4b6'
TARGET = 'e6da921d609973bba4ba7580b493e6205db82df8cd4c6344421bb0a23741e76f'
NOTE = ('The source names Qt Quick Widgets and QtDeclarative. The Swedish retains '
        'both names, the cross-platform C++ framework, and the standard GUI '
        'functionality supplied by widgets.')


def main():
    verify_indexes()
    db = connect()
    result = db.execute('SELECT item FROM jobs WHERE package=? AND source=? AND candidate=?',
                        (NAME, SOURCE, TARGET)).fetchone()
    if not result:
        raise ValueError('Held revision missing')
    row = json.loads(result[0])
    assert sha(row['original_short'], row['original_long']) == SOURCE
    assert candidate_sha(row) == TARGET
    assert not requires_scope_review(row['original_short'], row['original_long'])
    assert not RISK.search(row['original_short']+' '+row['original_long'])
    assert not structure_issues(row['original_long'], row['candidate_long'])
    assert 'Qt Quick Widgets' in row['candidate_short']
    assert 'Qt Quick Widgets' in row['candidate_long']
    assert 'QtDeclarative' in row['candidate_long']
    signed = []
    for path in (INDEX/'Translation-en.xz', INDEX/'Translation-contrib-en.xz'):
        for md5, package, lines in descriptions(path):
            if package != NAME or md5 != row['description_md5']:
                continue
            short = lines[0].removeprefix('Description-en: ').removeprefix('Description: ')
            long = '\n'.join(lines[1:])
            if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() != md5:
                continue
            if canon(short) == canon(row['original_short']) and canon(long) == canon(row['original_long']):
                signed.append(str(path.name))
    if not signed:
        raise ValueError('No matching signed source')
    evidence = dict(package=NAME, source_sha256=SOURCE, candidate_sha256=TARGET,
                    signed_indexes=signed, method='assistant_source_comparison',
                    note=NOTE, account_approval=False, checked_at=time.time())
    path = ROOT/'DDTP-quickwidgets-source-adjudication-190.json'
    if not path.exists():
        with path.open('x') as out:
            json.dump(evidence,out,ensure_ascii=False,indent=2)
            out.write('\n')
    if (NAME,SOURCE,TARGET) in blocked_revisions():
        flag(NAME,'source_comparison_resolved',NOTE,SOURCE,TARGET)
    print(NAME, 'source objection resolved; separate review still required')


if __name__ == '__main__':
    main()
