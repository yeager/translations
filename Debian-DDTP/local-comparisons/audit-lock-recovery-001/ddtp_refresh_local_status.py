#!/usr/bin/env python3
"""Refresh the local DDTP evidence snapshot without contacting DDTSS."""
import datetime
import json
import sqlite3
import subprocess
import time
from contextlib import closing
from pathlib import Path
from ddtp_autonomous_intake import write_json

ROOT=Path(__file__).resolve().parent

def lines(path):
    if not path.exists():return []
    return [json.loads(l) for l in path.read_text().splitlines() if l.strip()]

def read_audit_counts(path, attempts=4, timeout=15, delay=1):
    """Read one consistent snapshot, retrying transient SQLite lock contention."""
    for attempt in range(attempts):
        try:
            with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro',
                                         uri=True, timeout=timeout)) as db:
                db.execute('BEGIN')
                audit = dict(db.execute('SELECT status,COUNT(*) FROM audit GROUP BY status'))
                qa = db.execute('SELECT COUNT(*) FROM qa').fetchone()[0]
                db.rollback()
                return audit, qa
        except sqlite3.OperationalError as exc:
            if 'locked' not in str(exc).lower() or attempt + 1 == attempts:
                raise
            time.sleep(delay * (attempt + 1))

def audit_snapshot(root):
    """Keep the last known audit counts explicitly stale during lock contention."""
    now = datetime.datetime.now().astimezone().isoformat()
    try:
        audit, qa = read_audit_counts(root / '.ddtp-live-review-audit.sqlite3',
                                       attempts=2, timeout=0.25, delay=0.25)
        return audit, qa, dict(state='current', checked_at=now)
    except sqlite3.OperationalError as exc:
        if 'locked' not in str(exc).lower():
            raise
        try:
            previous = json.loads((root / 'DDTP-lokal-status.json').read_text())
        except (OSError, ValueError):
            previous = {}
        freshness = previous.get('audit_freshness', {})
        return (previous.get('audit_status'), previous.get('five_tool_qa_rows'),
                dict(state='stale_database_locked', checked_at=freshness.get(
                    'checked_at', previous.get('recorded_at')), attempted_at=now))

def main():
    audit, qa, audit_freshness = audit_snapshot(ROOT)
    corrections=lines(ROOT/'DDTP-live-queue-owner-corrections.jsonl')
    submissions=lines(ROOT/'DDTP-archive-yeager-submissions.jsonl')
    results=[json.loads(p.read_text()) for p in (ROOT/'.ddtp-live-review-malin/results').glob('*.json')]
    units=['ddtp-live-queue-audit','ddtp-live-queue-qa','ddtp-live-correction-review-intake',
           'ddtp-archive-autonomous','ddtp-fallback-review','ddtp-autonomous-intake','ddtp-dashboard']
    services={}
    for unit in units:
        p=subprocess.run(['systemctl','--user','show',unit+'.service','-p','ActiveState','-p','MainPID'],
                         capture_output=True,text=True,timeout=15,check=True)
        services[unit]=dict(line.split('=',1) for line in p.stdout.splitlines() if '=' in line)
    account_reviews={}
    for filename in ('DDTP-separate-malin-reviews.jsonl','DDTP-additional-reviews.jsonl'):
        for row in lines(ROOT/filename):
            account=row.get('account')
            key=(row.get('package'),row.get('source_sha256'),row.get('candidate_sha256'),account)
            account_reviews[key]=row
    separate_counts={account:sum(k[3]==account and r.get('status') in ('reviewed','published')
                                  for k,r in account_reviews.items())
                     for account in ('malin','axel','alma')}
    separately_published=[dict(package=r['package'],description_id=r['description_id'])
                          for r in account_reviews.values() if r.get('status')=='published'
                          and r.get('description_id')]
    status=dict(separate_account_reviews=separate_counts,
       separately_published=separately_published,recorded_at=datetime.datetime.now().astimezone().isoformat(),
       audit_status=audit,five_tool_qa_rows=qa,audit_freshness=audit_freshness,
       owner_corrections=sorted({r['package'] for r in corrections if r['status']=='saved'}),
       archive_submitted_verified=sorted({r['package'] for r in submissions if r['status']=='saved_verified'}),
       separately_reviewed=sum(r.get('status')=='reviewed' for r in results),
       publication_verified=sum(r.get('publication_status')=='verified' for r in results),
       review_packets=[str(p.relative_to(ROOT)) for p in sorted((ROOT/'.ddtp-live-review-malin').glob('*.html'))],
       queue=json.loads((ROOT/'.ddtp-live-review-audit-status.json').read_text()),
       coverage=json.loads((ROOT/'ddtp_archive_coverage.json').read_text()),services=services)
    write_json(ROOT/'DDTP-lokal-status.json',status)

if __name__=='__main__':main()
