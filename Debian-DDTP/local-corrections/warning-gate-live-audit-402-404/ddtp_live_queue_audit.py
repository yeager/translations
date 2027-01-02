#!/usr/bin/env python3
"""Paced, read-only audit of current public Swedish DDTSS review revisions."""
import csv
import hashlib
import json
import sqlite3
import sys
import time
from pathlib import Path

from ddtp_advisory_triage import triage
from ddtp_autonomous_intake import write_json
from ddtp_send_parallel import digest

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'ddtp-translate-kallkod/src'))
from ddtp_translate.ddtss_client import DDTSSClient

INTERVAL = 10
RECHECK = 86400

def ranks():
    path = ROOT / '.ddtp-current-popcon.tsv'
    with path.open() as handle:
        return {r['paket']: int(r['popcon_rank']) for r in csv.DictReader(handle, delimiter='\t')}

def entry_from_page(page, rank):
    return dict(package=page['package'], popcon_rank=rank, owner=page['owner'],
                original_short=page['short_orig'], original_long=page['long_orig'],
                candidate_short=page['short_trans'], candidate_long=page['long_trans'],
                source_sha256=digest(page['short_orig'], page['long_orig']))

def save_audit(db, name, checked, revision, status, data):
    """Commit the audit and failure cleanup together, or roll both back."""
    with db:
        db.execute('INSERT OR REPLACE INTO audit VALUES (?,?,?,?,?)',
                   (name, checked, revision, status, data))
        db.execute('DELETE FROM failures WHERE package=?', (name,))

def pending_packages(queue, checked, retry, now):
    """Finish the live queue before revisiting old observations.

    ``queue`` is already sorted by Popcon rank. A full pass takes longer than
    RECHECK for a large queue, so sorting all expired entries together would
    repeatedly select popular packages and starve packages never inspected.
    """
    unseen = [n for n in queue if n not in checked and retry.get(n, 0) <= now]
    expired = [n for n in queue if n in checked and now - checked[n] >= RECHECK
               and retry.get(n, 0) <= now]
    return unseen + expired

def main():
    db = sqlite3.connect(ROOT / '.ddtp-live-review-audit.sqlite3')
    db.execute('CREATE TABLE IF NOT EXISTS audit (package TEXT PRIMARY KEY, checked REAL, revision TEXT, status TEXT, data TEXT)')
    db.execute('CREATE TABLE IF NOT EXISTS failures (package TEXT PRIMARY KEY, retry REAL)')
    client = DDTSSClient('sv')
    last_request = 0.0
    queue = []
    refresh = 0.0
    while True:
        try:
            if time.time() >= refresh:
                time.sleep(max(0, last_request + INTERVAL - time.time()))
                try:
                    statuses = client.get_package_statuses()['pending_review']
                finally:
                    last_request = time.time()
                priority = ranks()
                queue = sorted({r['package'] for r in statuses},
                               key=lambda n: (priority.get(n, 2**31), n))
                refresh = time.time() + 1800
            now = time.time()
            checked = {p: t for p, t in db.execute('SELECT package, checked FROM audit')}
            retry = dict(db.execute('SELECT package, retry FROM failures'))
            pending = pending_packages(queue, checked, retry, now)
            stats = dict(queue=len(queue), audited_current=sum(n in checked and now-checked[n]<RECHECK for n in queue),
                         timestamp=now, phase='reading' if pending else 'waiting')
            write_json(ROOT / '.ddtp-live-review-audit-status.json', stats)
            if not pending:
                time.sleep(60)
                continue
            name = pending[0]
            time.sleep(max(0, last_request + INTERVAL - time.time()))
            try:
                page = client.get_review_page(name)
                entry = entry_from_page(page, priority.get(name, 2**31))
                if not all(entry[k].strip() for k in ('original_short','original_long','candidate_short','candidate_long')):
                    raise ValueError('incomplete form')
                issues = triage(entry)['issues']
                if '<trans>' in entry['candidate_long'] or '<trans>' in entry['candidate_short']:
                    issues.append({'kind':'untranslated'})
                revision = hashlib.sha256(json.dumps(entry, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
                status = 'needs_check' if issues else 'language_review'
                data = json.dumps(dict(entry, issues=issues), ensure_ascii=False)
                save_audit(db, name, time.time(), revision, status, data)
                print(name, status, flush=True)
            except Exception as exc:
                db.rollback()
                with db:
                    db.execute('INSERT OR REPLACE INTO failures VALUES (?,?)', (name, time.time()+3600))
                print(name, type(exc).__name__, flush=True)
                time.sleep(30)
            finally:
                last_request = time.time()
        except Exception as exc:
            db.rollback()
            print('queue error', type(exc).__name__, flush=True)
            time.sleep(300)

if __name__ == '__main__':
    main()
