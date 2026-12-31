#!/usr/bin/env python3
"""Reconcile the reviewed GTK 4 description with the signed Swedish archive."""
import hashlib
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, ROOT, descriptions, verify_indexes
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate
from ddtp_verify_signed_publications import text_key

PACKAGE = 'libgtk-4-1'
SOURCE = '0fa653f564c1c00ea22c98a64ec1e55c6a01970a973b36e9f8e84ef43f083c5a'
MD5 = '02e4be37fe9843eb98242e33800e4fb6'


def main():
    verify_indexes()
    en = [(p, lines) for md5,p,lines in descriptions(INDEX/'Translation-en.xz')
          if md5 == MD5 and p == PACKAGE and lines and lines[0].startswith('Description-en: ')]
    sv = [lines for md5,_,lines in descriptions(INDEX/'Translation-sv.bz2')
          if md5 == MD5 and lines and lines[0].startswith('Description-sv: ')]
    if not en or not sv:
        raise ValueError('Signed source or translation missing')
    short = sv[0][0].split(': ',1)[1]
    long = '\n'.join(line[1:] if line.startswith('  ') else line for line in sv[0][1:])
    if any(text_key(short,long) != text_key(v[0].split(': ',1)[1], '\n'.join(v[1:])) for v in sv):
        raise ValueError('Conflicting signed translations')
    db = sqlite3.connect(ROOT/'.ddtp-offline-review/queue.sqlite3')
    row = db.execute("SELECT candidate,item,rank,release FROM jobs WHERE package=? AND source=? AND status='needs_check' ORDER BY rank LIMIT 1",
                     (PACKAGE,SOURCE)).fetchone()
    if not row:
        print('No pending matching revision')
        return
    old, raw, rank, release = row
    item = json.loads(raw)
    if (sha(item['original_short'],item['original_long']) != SOURCE
            or candidate_sha(item) != old or item['description_md5'] != MD5
            or text_key(item['original_short'],item['original_long']) !=
               text_key(en[0][1][0].split(': ',1)[1], '\n'.join(en[0][1][1:]))):
        raise ValueError('Source revision mismatch')
    item.update(candidate_short=short,candidate_long=long,language_checked=True,
                second_pass_checked=False,advisory_only=True,
                local_source_comparison_note='Compared signed GTK description against English; existing Swedish covers the source.',
                provenance='signed Debian Swedish archive')
    validate(item)
    batch_hash=hashlib.sha256(json.dumps([item],sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
    batch=ROOT/'.ddtp-offline-review'/('batch-'+batch_hash+'.json')
    if not batch.exists():
        batch.write_text(json.dumps([item],ensure_ascii=False,indent=2)+'\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],cwd=ROOT,check=True)
    report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    new=candidate_sha(item)
    q=report['rows'][0]
    if (not q['all_five_reports_current'] or q['lint_errors'] or
            q['candidate_sha256'] != new or q['source_sha256'] != SOURCE):
        raise ValueError('QA failed')
    evidence=dict(status='signed_exact',source_sha256=SOURCE,candidate_sha256=new,
                  checked_at=time.time(),description_md5=MD5,
                  independent_account_review=False,batch=batch.name)
    with db:
        changed=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
                           (PACKAGE,SOURCE,old)).rowcount
        if changed != 1:
            raise ValueError('Queue changed during reconciliation')
        db.execute("INSERT OR REPLACE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'already_published',?)",
                   (PACKAGE,SOURCE,new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(evidence)))
    db.close()
    print('Signed exact match recorded',PACKAGE,batch.name)


if __name__ == '__main__':
    main()
