#!/usr/bin/env python3
"""Compare differing public Swedish variants locally; never change DDTSS."""
import fcntl
import hashlib
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

from ddtp_autonomous_intake import write_json
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_model_account_review import compare
from ddtp_queue_correct_worker import candidate_sha, sha
from ddtp_structure_gate import structure_issues
from ddtp_surface_language import issues as surface_issues

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'.ddtp-public-variant-qa'

def identity(source_hash,candidate_hash):
    return hashlib.sha256((source_hash+'\n'+candidate_hash).encode()).hexdigest()

def main():
    with (ROOT/'.ddtp-public-variant.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        OUT.mkdir(exist_ok=True)
        read=sqlite3.connect(f'file:{ROOT}/.ddtp-live-readback.sqlite3?mode=ro',uri=True)
        sem=sqlite3.connect(f'file:{ROOT}/.ddtp-live-semantic.sqlite3?mode=ro',uri=True)
        out=sqlite3.connect(ROOT/'.ddtp-public-variant.sqlite3')
        out.executescript('''CREATE TABLE IF NOT EXISTS reviews (
            identity TEXT PRIMARY KEY, package TEXT, checked REAL, status TEXT, evidence TEXT);
            CREATE TABLE IF NOT EXISTS failures (identity TEXT PRIMARY KEY,retry REAL);''')
        jobs=read.execute("SELECT revision,package,evidence FROM checks WHERE status='public_differs' ORDER BY checked DESC").fetchall()
        for revision,name,raw in jobs:
            e=json.loads(raw)
            if (time.time()-e['checked_at']>86400 or not e.get('public_short')
                or not e.get('public_long') or not e.get('description_id')):continue
            base=sem.execute('SELECT evidence FROM comparisons WHERE revision=? AND package=?',
                             (revision,name)).fetchone()
            if not base:continue
            original=json.loads(base[0])['snapshot']
            if sha(original['original_short'],original['original_long'])!=e['source_sha256']:continue
            row=dict(package=name,original_short=original['original_short'],original_long=original['original_long'],
                source_sha256=e['source_sha256'],candidate_short=e['public_short'],candidate_long=e['public_long'],
                description_id=e['description_id'],advisory_only=True)
            key=identity(row['source_sha256'],candidate_sha(row))
            if out.execute('SELECT 1 FROM reviews WHERE identity=?',(key,)).fetchone():continue
            retry=out.execute('SELECT retry FROM failures WHERE identity=?',(key,)).fetchone()
            if retry and retry[0]>time.time():continue
            if (requires_scope_review(row['original_short'],row['original_long'])
                or RISK.search(row['original_short']+' '+row['original_long'])
                or structure_issues(row['original_long'],row['candidate_long'])
                or surface_issues(row)):continue
            batch=OUT/(key+'.json')
            try:
                write_json(batch,[row])
                subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],
                               check=True,timeout=900,stdout=subprocess.DEVNULL)
                qa=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
                if (qa['batch_sha256']!=hashlib.sha256(batch.read_bytes()).hexdigest()
                    or not qa['rows'][0]['all_five_reports_current'] or qa['lint_errors']
                    or qa['rows'][0]['candidate_sha256']!=candidate_sha(row)):
                    raise ValueError('QA requires review')
                first=compare(row,'yeager');second=compare(row,'malin')
                status='equivalent' if all(x['verdict']=='equivalent' for x in first+second) else 'needs_check'
                evidence=dict(snapshot=row,readback=e,qa=qa['rows'][0],batch_sha256=qa['batch_sha256'],
                    source_sha256=row['source_sha256'],candidate_sha256=candidate_sha(row),
                    first=first,second=second,model='qwen3-local',status=status,ddtss_action=False)
                with out:
                    out.execute('INSERT OR REPLACE INTO reviews VALUES (?,?,?,?,?)',
                        (key,name,time.time(),status,json.dumps(evidence,ensure_ascii=False)))
                    out.execute('DELETE FROM failures WHERE identity=?',(key,))
                print(name,status,flush=True)
            except Exception as exc:
                with out:out.execute('INSERT OR REPLACE INTO failures VALUES (?,?)',(key,time.time()+3600))
                print(name,type(exc).__name__,'deferred',flush=True)
            break
        read.close();sem.close();out.close()

if __name__=='__main__':main()
