#!/usr/bin/env python3
"""Compare the signed upower description with recorded local review evidence."""
import hashlib
import json
import sqlite3
import time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, descriptions, verify_indexes
from ddtp_verify_signed_publications import text_key

def main():
    verify_indexes()
    english = {}
    for md5, package, lines in descriptions(INDEX/'Translation-en.xz'):
        if package != 'upower' or not lines or not lines[0].startswith('Description-en: '):
            continue
        short, long = lines[0].split(': ',1)[1], '\n'.join(lines[1:])
        if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest() == md5:
            english[md5] = (short,long)
    signed = {}
    for md5, _, lines in descriptions(INDEX/'Translation-sv.bz2'):
        if md5 in english and lines and lines[0].startswith('Description-sv: '):
            signed[md5] = (lines[0].split(': ',1)[1], '\n'.join(lines[1:]))
    db = sqlite3.connect('file:.ddtp-live-review-audit.sqlite3?mode=ro', uri=True)
    local = []
    for revision, raw in db.execute("SELECT revision,data FROM audit WHERE package='upower'"):
        row = json.loads(raw)
        # Historical audit rows store literal backslash-n sequences.
        original = text_key(row['original_short'],row['original_long'].replace('\\n','\n'))
        target = text_key(row['candidate_short'],row['candidate_long'].replace('\\n','\n'))
        local.append(dict(revision=revision,
            source_matches=[m for m,v in english.items() if text_key(*v)==original],
            candidate_matches=[m for m,v in signed.items() if text_key(*v)==target]))
    db.close()
    report = dict(package='upower', checked_at=time.time(),
        release_sha256=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest(),
        scope='signed Forky main English and Swedish', english=english, swedish=signed,
        local_comparison=local, independent_approval='not established by signed index')
    Path('DDTP-upower-signed-audit.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    print('Signed English',len(english),'signed Swedish',len(signed),'local comparisons',local)

if __name__ == '__main__':
    main()
