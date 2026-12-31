#!/usr/bin/env python3
"""Preserve semantically checked live Swedish text without claiming signed publication."""
import hashlib
import json
import sqlite3
import subprocess
import sys
import time
from pathlib import Path
from ddtp_offline_live_lookup import ROOT
SPOOL = ROOT/".ddtp-offline-review"
from ddtp_queue_correct_worker import sha, candidate_sha
from ddtp_send_parallel import validate

# These IDs and their complete live Swedish texts were compared with the English.
REVIEWED = {'ruby-webrick': '285813', 'libgarcon-gtk3-1-0': '251733', 'python3-debianbts': '234220', 'gnome-themes-extra-data': '293554', 'kde-config-screenlocker': '280734', 'python3-cycler': '234709'}


def main():
    observations = {}
    for line in (SPOOL/'live-swedish-observations.jsonl').read_text().splitlines():
        row=json.loads(line)
        if row.get('package') in REVIEWED and str(row.get('description_id')) == REVIEWED[row['package']]:
            observations[row['package']]=row
    db=sqlite3.connect(SPOOL/'queue.sqlite3')
    selected=[]
    for name in REVIEWED:
        obs=observations[name]
        if obs['status'] != 'live_other_translation':
            raise ValueError('Unexpected observation')
        row=db.execute("SELECT item,rank,release,evidence FROM jobs WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
                       (name,obs['source_sha256'],obs['candidate_sha256'])).fetchone()
        if not row:
            continue
        raw,rank,release,evidence=row
        item=json.loads(raw)
        if (sha(item['original_short'],item['original_long']) != obs['source_sha256']
                or candidate_sha(item) != obs['candidate_sha256']):
            raise ValueError('Revision changed')
        long='\n'.join(line[1:] if line.startswith('  ') else line for line in obs['live_long'].splitlines())
        item.update(candidate_short=obs['live_short'],candidate_long=long,
                    language_checked=True,second_pass_checked=False,advisory_only=True,
                    description_id=int(obs['description_id']),live_source_checked=True,
                    provenance='Public DDTP Swedish description; source-compared locally',
                    local_source_comparison_note='Compared existing live Swedish with the complete English source.')
        validate(item)
        selected.append((name,obs,item,rank,release,evidence))
    if not selected:
        return
    items=[r[2] for r in selected]
    token=hashlib.sha256(json.dumps(items,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
    batch=SPOOL/('batch-'+token+'.json')
    if not batch.exists():
        batch.write_text(json.dumps(items,ensure_ascii=False,indent=2)+'\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(batch)],cwd=ROOT,check=True)
    report=json.loads(batch.with_name(batch.stem+'-alla-granskningar.json').read_text())
    checks={r['package']:r for r in report['rows']}
    with db:
        for name,obs,item,rank,release,evidence in selected:
            new=candidate_sha(item); q=checks[name]
            if not q['all_five_reports_current'] or q['lint_errors'] or q['candidate_sha256']!=new:
                raise ValueError('QA failed')
            changed=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status='needs_check'",
                               (name,obs['source_sha256'],obs['candidate_sha256'])).rowcount
            if changed!=1:
                raise ValueError('Queue changed')
            note=dict(status='live_source_compared',source_sha256=obs['source_sha256'],
                      candidate_sha256=new,description_id=obs['description_id'],
                      observed_at=obs['observed_at'],checked_at=time.time(),
                      independent_account_review=False,batch=batch.name,
                      publication='live observed; signed archive unverified')
            db.execute("INSERT OR REPLACE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,'needs_check',?)",
                       (name,obs['source_sha256'],new,rank,release,json.dumps(item,ensure_ascii=False),json.dumps(note)))
    db.close()
    print('Compared live translations',len(selected),batch.name)


if __name__=='__main__':
    main()
