#!/usr/bin/env python3
"""Run the five local QA tools on snapshots of the public review queue."""
import hashlib
import json
import sqlite3
import time
from pathlib import Path
from ddtp_alla_granskningar import review
from ddtp_autonomous_intake import write_json
from ddtp_export_live_audit_packets import export

ROOT = Path(__file__).resolve().parent
OUT = ROOT / '.ddtp-live-review-qa'

def pending_rows(db):
    """Prioritize the highest-popularity snapshots when QA has a backlog."""
    return db.execute("""SELECT a.package,a.revision,a.data,a.checked FROM audit a
        LEFT JOIN qa q ON q.revision=a.revision WHERE q.revision IS NULL
        ORDER BY COALESCE(CAST(CASE WHEN json_valid(a.data)
            THEN json_extract(a.data,'$.popcon_rank') END AS INTEGER),2147483647),
                 a.checked,a.package LIMIT 100""").fetchall()


def main():
    OUT.mkdir(exist_ok=True)
    db = sqlite3.connect(ROOT / '.ddtp-live-review-audit.sqlite3', timeout=30)
    db.execute('CREATE TABLE IF NOT EXISTS qa (revision TEXT PRIMARY KEY, package TEXT, checked REAL, report TEXT)')
    db.commit()
    while True:
        try:
            rows = pending_rows(db)
            if not rows or (len(rows)<50 and time.time()-rows[0][3]<600):
                time.sleep(60)
                continue
            entries = []
            for name, revision, data, checked in rows:
                entry = json.loads(data)
                entry['advisory_only'] = True
                entries.append(entry)
            key = hashlib.sha256(''.join(r[1] for r in rows).encode()).hexdigest()
            batch = OUT / (key+'.json')
            write_json(batch, entries)
            report = review(batch)
            write_json(OUT / (key+'.report.json'), report)
            export(OUT / (key+'.report.json'))
            with db:
                db.executemany('INSERT OR REPLACE INTO qa VALUES (?,?,?,?)',
                    [(rev,name,time.time(),str(OUT/(key+'.report.json'))) for name,rev,_,_ in rows])
            print('QA',len(rows),key,flush=True)
        except Exception as exc:
            print('QA error',type(exc).__name__,str(exc)[-1200:],flush=True)
            time.sleep(60)

if __name__ == '__main__':
    main()
