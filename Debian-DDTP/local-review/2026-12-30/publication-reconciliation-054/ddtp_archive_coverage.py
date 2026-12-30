#!/usr/bin/env python3
"""Measure published Swedish coverage in the signed Forky archive snapshot."""
import datetime
import email.utils
import fcntl
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path
from ddtp_build_debian_fallback import INDEX, ROOT, descriptions, verify_indexes

HISTORY=ROOT/'DDTP-signed-coverage-history.jsonl'

def record_snapshot(data,release_sha256):
    """Keep one observation per signed Release, even when polled repeatedly."""
    with HISTORY.open('a+',encoding='utf-8') as f:
        fcntl.flock(f,fcntl.LOCK_EX)
        f.seek(0)
        previous=[json.loads(line) for line in f if line.strip()]
        if any(r.get('release_sha256')==release_sha256 for r in previous):
            return
        f.seek(0,2)
        f.write(json.dumps(dict(data,release_sha256=release_sha256),ensure_ascii=False)+'\n')
        f.flush()
        os.fsync(f.fileno())

def main():
    verify_indexes()
    en={md5 for file in ('Translation-en.xz','Translation-contrib-en.xz')
        for md5,_,_ in descriptions(INDEX/file)}
    sv={md5 for md5,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
    release=(INDEX/'InRelease').read_text()
    date=re.search(r'^Date: (.+)$',release,re.M)
    snapshot=email.utils.parsedate_to_datetime(date[1]).timestamp() if date else None
    data=dict(suite='forky',scope='main + contrib',unit='unika beskrivningar',
              total=len(en),published=len(en & sv),remaining=len(en-sv),
              percent=round(100*len(en & sv)/max(1,len(en)),2),
              release_timestamp=snapshot,checked_at=datetime.datetime.now(datetime.timezone.utc).timestamp())
    out=ROOT/'ddtp_archive_coverage.json'
    tmp=out.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    tmp.replace(out)
    record_snapshot(data,hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest())
    from ddtp_publication_lag import write_summary
    try:
        write_summary(ROOT, en, sv, snapshot)
    except (OSError, ValueError, KeyError) as exc:
        print('Publication lag summary unavailable:', type(exc).__name__)
    subprocess.run([sys.executable, str(ROOT / 'ddtp_verify_signed_publications.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'ddtp_verify_source_checked_signed.py')], check=True)
    subprocess.run([sys.executable, str(ROOT / 'ddtp_verified_completion.py')], check=True)
    if (ROOT/'DDTP-assistant-chain-audit.json').exists():
        subprocess.run([sys.executable, str(ROOT / 'ddtp_chain_publication_reconciliation.py')], check=True)
    print(f"{data['published']}/{data['total']} ({data['percent']}%)")

if __name__=='__main__':main()
