#!/usr/bin/env python3
"""Local DDTP work dashboard and durable SQLite job queue.

Only loopback is served. `sync` imports local batches without changing jobs
that workers have already claimed or completed. No DDTP network writes occur.
"""
import argparse
import hashlib
import json
import re
import secrets
import sqlite3
import threading
import time
import subprocess
from functools import lru_cache
import urllib.request
from ddtp_review_gate import review_allowed
from collections import Counter
from datetime import datetime
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse, parse_qs

ROOT = Path(__file__).resolve().parent
DB = ROOT / 'ddtp_dashboard.sqlite3'
LIVE_QUEUE = ROOT / 'ddtss_live_queue_status.json'


def refresh_live_queue():
    with urllib.request.urlopen('https://ddtp.debian.org/ddtss/index.cgi/sv',timeout=30) as reply:
        body=reply.read().decode('utf-8',errors='replace')
    match=re.search(r'Pending review\s*\(([\d, ]+)\)',body)
    if not match:raise ValueError('DDTSS review count not found')
    data={'pending_review':int(match.group(1).replace(',','').replace(' ','')),
          'checked_at':time.time(),'source':'https://ddtp.debian.org/ddtss/index.cgi/sv'}
    tmp=LIVE_QUEUE.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False)+'\n',encoding='utf-8')
    tmp.replace(LIVE_QUEUE)
    return data


def connect(path=DB):
    db = sqlite3.connect(path, timeout=30, isolation_level=None)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA journal_mode=WAL')
    db.execute('PRAGMA busy_timeout=30000')
    db.executescript('''
    CREATE TABLE IF NOT EXISTS jobs (
      id INTEGER PRIMARY KEY, source TEXT NOT NULL, package TEXT NOT NULL,
      stage TEXT NOT NULL, state TEXT NOT NULL, payload TEXT NOT NULL,
      priority INTEGER NOT NULL DEFAULT 2147483647,
      source_version TEXT NOT NULL DEFAULT '',
      worker TEXT, lease_token TEXT, lease_until REAL,
      result TEXT, created_at REAL NOT NULL, updated_at REAL NOT NULL,
      UNIQUE(source, package, stage)
    );
    CREATE INDEX IF NOT EXISTS jobs_claim ON jobs(stage,state,lease_until,id);
    ''')
    if 'priority' not in {row[1] for row in db.execute('PRAGMA table_info(jobs)')}:
        db.execute('ALTER TABLE jobs ADD COLUMN priority INTEGER NOT NULL DEFAULT 2147483647')
    if 'source_version' not in {row[1] for row in db.execute('PRAGMA table_info(jobs)')}:
        db.execute("ALTER TABLE jobs ADD COLUMN source_version TEXT NOT NULL DEFAULT ''")
    return db


def sync(path=DB):
    db=connect(path)
    now=time.time()
    sources=[]
    saved=set()
    for progress in ROOT.glob('DDTP-batch-*.submit-progress.jsonl'):
        for line in progress.read_text(encoding='utf-8').splitlines():
            try: item=json.loads(line)
            except json.JSONDecodeError: continue
            if item.get('status')=='saved':
                saved.add((item.get('package'),item.get('description_id'),item.get('source_sha256')))
    ready_entries=[]
    ready_keys=set()
    for ready_file in sorted(ROOT.glob('DDTP-batch-*-ready.json')):
        if not re.fullmatch(r'DDTP-batch-\d{3}-ready\.json',ready_file.name):
            continue
        data=json.loads(ready_file.read_text(encoding='utf-8'))
        if not isinstance(data,list):continue
        for item in data:
            if not isinstance(item,dict) or not item.get('package'):continue
            key=(item['package'],item.get('description_id'),item.get('source_sha256'))
            if key in ready_keys:continue
            ready_keys.add(key)
            ready_entries.append((ready_file,item))
    ready_packages={item['package'] for _,item in ready_entries}
    for file in sorted(ROOT.glob('DDTP-batch-*.json')):
        if not re.fullmatch(r'DDTP-batch-\d{3}\.json', file.name):
            continue
        data=json.loads(file.read_text(encoding='utf-8'))
        if not isinstance(data,list):
            continue
        for item in data:
            if not isinstance(item,dict) or not item.get('package'):
                continue
            if item.get('approved') or item.get('submitted'):
                continue
            if item['package'] in ready_packages:
                continue
            # Historic batches without a verified live source remain drafts.
            sources.append((file.name,item['package'],'submit','needs_check',item))
    for draft in sorted(ROOT.glob('DDTP-popcon-batch-*-utkast.json')):
        for item in json.loads(draft.read_text(encoding='utf-8')):
            if item.get('approved') or item.get('submitted'):
                continue
            if item['package'] in ready_packages:
                continue
            sources.append((draft.name,item['package'],'submit','needs_check',item))
    for ready_file,item in ready_entries:
        if item.get('approved') or item.get('submitted'):
            continue
        required={'description_id','description_md5','original_short','original_long',
                  'source_sha256','candidate_short','candidate_long'}
        complete_schema=required.issubset(item) and all(item.get(key) for key in required)
        state=('queued' if complete_schema and review_allowed(item, 'malin', ready_file.name)
               else 'needs_check')
        sources.append((ready_file.name,item['package'],'submit',state,item))
    inventory=ROOT/'ddtss_full_queue_inventory.jsonl'
    if inventory.exists():
        for line in inventory.read_text(encoding='utf-8').splitlines():
            if not line.strip():
                continue
            try:
                item=json.loads(line)
            except json.JSONDecodeError:
                # The inventory writer may still be appending its last line.
                continue
            if not isinstance(item,dict) or not item.get('package'):
                continue
            sources.append((inventory.name,item['package'],'review','needs_check',item))
    with db:
        if ready_packages:
            placeholders=','.join('?' for _ in ready_packages)
            db.execute(f'''DELETE FROM jobs WHERE package IN ({placeholders})
              AND source NOT GLOB 'DDTP-batch-???-ready.json'
              AND stage='submit' AND state IN ('queued','needs_check')''',
              (*ready_packages,))
        for source,package,stage,state,payload in sources:
            priority=int(payload.get('popcon_rank') or 2147483647)
            if stage=='submit' and (package,payload.get('description_id'),payload.get('source_sha256')) in saved:
                state='done'
            db.execute('''INSERT INTO jobs(source,package,stage,state,payload,priority,created_at,updated_at)
            VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(source,package,stage) DO NOTHING''',
            (source,package,stage,state,json.dumps(payload,ensure_ascii=False),priority,now,now))
            if state=='done':
                db.execute('''UPDATE jobs SET state='done',payload=?,result=?,worker=NULL,
                  lease_token=NULL,lease_until=NULL,updated_at=?
                  WHERE source=? AND package=? AND stage=? AND state!='leased' ''',
                  (json.dumps(payload,ensure_ascii=False),json.dumps({'journal':'saved'}),now,source,package,stage))
                continue
            # A newly language-checked draft can become claimable; never reset
            # an active claim, completion, or manual decision.
            if state=='queued':
                db.execute('''UPDATE jobs SET state='queued',payload=?,priority=?,updated_at=?
                  WHERE source=? AND package=? AND stage=? AND
                  (state='queued' OR (state='needs_check' AND
                   (result IS NULL OR result LIKE '%current separate language pass missing%'))) ''',
                  (json.dumps(payload,ensure_ascii=False),priority,now,source,package,stage))
            else:
                db.execute('''UPDATE jobs SET state='needs_check',payload=?,priority=?,updated_at=?
                  WHERE source=? AND package=? AND stage=? AND state='queued' ''',
                  (json.dumps(payload,ensure_ascii=False),priority,now,source,package,stage))
        review_journals={}
        for alias in ('malin','axel','alma'):
            records={}
            for file in ROOT.glob(f'DDTP-batch-*.{alias}.reviews.json'):
                try:
                    for name,identity in json.loads(file.read_text(encoding='utf-8')).items():
                        records.setdefault(name,set()).add(identity)
                except (json.JSONDecodeError,OSError): continue
            review_journals[alias]=records
        public_checks={}
        for row in db.execute("SELECT * FROM jobs WHERE stage='submit' AND state='done'").fetchall():
            try: result=json.loads(row['result'] or '{}')
            except json.JSONDecodeError: continue
            if result.get('status',result.get('journal'))!='saved':
                continue
            item=json.loads(row['payload'])
            if result.get('source_sha256',item.get('source_sha256'))!=item.get('source_sha256'):
                continue
            name=item['package']
            identity=hashlib.sha256((item['source_sha256']+'\n'+item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
            if row['source'] not in public_checks:
                public_journal=ROOT/(Path(row['source']).stem+'.public-verification.jsonl')
                checks={}
                for line in (public_journal.read_text(encoding='utf-8').splitlines()
                             if public_journal.exists() else []):
                    try:
                        check=json.loads(line)
                    except ValueError:
                        continue
                    if check.get('status')=='verified':
                        checks[(check.get('package'),check.get('description_id'),
                                check.get('source_sha256'),check.get('candidate_sha256'))]='published_verified'
                alternatives=ROOT/(Path(row['source']).stem+'.public-alternatives.jsonl')
                for line in (alternatives.read_text(encoding='utf-8').splitlines()
                             if alternatives.exists() else []):
                    try:
                        check=json.loads(line)
                    except ValueError:
                        continue
                    if check.get('status')=='published_alternative' and check.get('review_note'):
                        checks.setdefault((check.get('package'),check.get('description_id'),
                            check.get('source_sha256'),check.get('candidate_sha256')),'published_alternative')
                public_checks[row['source']]=checks
            candidate=hashlib.sha256((item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
            published=public_checks[row['source']].get((name,item.get('description_id'),item.get('source_sha256'),candidate))
            if published:
                db.execute("""UPDATE jobs SET state='done',result=?,worker=NULL,
                    lease_token=NULL,lease_until=NULL,updated_at=?
                    WHERE source=? AND package=? AND stage LIKE 'review_%'
                    AND state IN ('queued','needs_check')""",
                    (json.dumps({'status':published}),now,row['source'],name))
                continue
            previous_done=True
            for alias,flag in (('malin','second_pass_checked'),('axel','third_pass_checked'),('alma','fourth_pass_checked')):
                reviewed=identity in review_journals[alias].get(name,set())
                if not reviewed and (not previous_done or not review_allowed(item, alias, row['source'])):
                    break
                stage='review_'+alias
                state='done' if reviewed else 'queued'
                db.execute('''INSERT INTO jobs(source,package,stage,state,payload,priority,created_at,updated_at)
                    VALUES(?,?,?,?,?,?,?,?) ON CONFLICT(source,package,stage) DO NOTHING''',
                    (row['source'],name,stage,state,row['payload'],row['priority'],now,now))
                if not reviewed:
                    # Only revive jobs held for a missing quality gate. Other
                    # review failures still require an explicit decision.
                    db.execute('''UPDATE jobs SET state='queued',result=NULL,updated_at=?
                        WHERE source=? AND package=? AND stage=? AND state='needs_check'
                        AND result LIKE '%missing current quality gate%' ''',
                        (now,row['source'],name,stage))
                if reviewed:
                    db.execute('''UPDATE jobs SET state='done',result=?,worker=NULL,
                        lease_token=NULL,lease_until=NULL,updated_at=?
                        WHERE source=? AND package=? AND stage=? AND state!='leased' ''',
                        (json.dumps({'review_identity':identity,'reviewer':alias}),now,row['source'],name,stage))
                previous_done=reviewed
    reconcile_published_queue(db, ROOT, now)
    # Signed alternatives are held for reconciliation, never counted as approvals.
    try:
        from ddtp_dashboard_signed_holds import hold_signed_alternates
        hold_signed_alternates(db, now)
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(f'Signed queue reconciliation deferred: {exc}', flush=True)
    total=db.execute('SELECT count(*) FROM jobs').fetchone()[0]
    db.close()
    return total


def reconcile_published_queue(db, root, now):
    """Hold obsolete queue revisions when the saved revision has a publication receipt."""
    alternates = {}
    alternate_path = root / 'DDTP-public-alternate-reconciliation.jsonl'
    if alternate_path.exists():
        for line in alternate_path.read_text(encoding='utf-8').splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            key = tuple(row.get(k) for k in ('package', 'description_id', 'source_sha256'))
            if (row.get('status') == 'public_alternate_reviewed' and all(key)
                    and row.get('earlier_candidate_sha256') and row.get('latest_candidate_sha256')):
                alternates[key] = row
    saved = set()
    published = set()
    for filename, target in (
        ('DDTP-archive-yeager-submissions.jsonl', saved),
        ('DDTP-separate-malin-reviews.jsonl', published),
        ('DDTP-additional-reviews.jsonl', published),
    ):
        path = root / filename
        if not path.exists():
            continue
        for line in path.read_text(encoding='utf-8').splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if target is saved and row.get('status') != 'saved_verified':
                continue
            if target is published and row.get('status') != 'published':
                continue
            key = tuple(row.get(k) for k in ('package', 'description_id', 'source_sha256', 'candidate_sha256'))
            if all(key):
                target.add(key)
    confirmed = {}
    for key in saved & published:
        confirmed[key[:3]] = key[3]
    for row in db.execute("SELECT id,payload FROM jobs WHERE stage LIKE 'review_%' AND state IN ('queued','needs_check')").fetchall():
        item = json.loads(row['payload'])
        key = (item.get('package'), item.get('description_id'), item.get('source_sha256'))
        candidate = hashlib.sha256((item.get('candidate_short', '')+'\n'+item.get('candidate_long', '')).encode()).hexdigest()
        alternate = alternates.get(key)
        if alternate and candidate in (alternate['earlier_candidate_sha256'], alternate['latest_candidate_sha256']):
            state = 'done'
            result = {'status': 'public_alternate_reviewed',
                      'published_candidate_sha256': alternate['earlier_candidate_sha256'],
                      'queued_candidate_sha256': candidate}
        elif key in confirmed:
            state = 'done' if candidate == confirmed[key] else 'needs_check'
            result = {'status': 'published_receipt' if state == 'done' else 'superseded_revision',
                      'published_candidate_sha256': confirmed[key]}
        else:
            continue
        db.execute('UPDATE jobs SET state=?,result=?,worker=NULL,lease_token=NULL,lease_until=NULL,updated_at=? WHERE id=?',
                   (state, json.dumps(result), now, row['id']))


def expire_leases(db, now):
    """Quarantine expired work because a remote write may already have succeeded."""
    rows=db.execute("SELECT id,worker,lease_until FROM jobs WHERE state='leased' AND lease_until<?",
                    (now,)).fetchall()
    for row in rows:
        result={'reason':'expired_lease_requires_reconciliation','previous_worker':row['worker'],
                'expired_at':row['lease_until']}
        db.execute("""UPDATE jobs SET state='needs_check',result=?,worker=NULL,
          lease_token=NULL,lease_until=NULL,updated_at=? WHERE id=? AND state='leased'""",
          (json.dumps(result),now,row['id']))
    return len(rows)


def claim(stage,worker,lease_seconds=120,path=DB):
    if not stage or not worker or not isinstance(lease_seconds,(int,float)) or not 1<=lease_seconds<=3600:
        raise ValueError('stage, worker and lease_seconds (1–3600) are required')
    db=connect(path)
    now=time.time()
    token=secrets.token_urlsafe(24)
    try:
        db.execute('BEGIN IMMEDIATE')
        expire_leases(db,now)
        row=db.execute('''SELECT * FROM jobs WHERE stage=? AND state='queued'
          ORDER BY priority,id LIMIT 1''',(stage,)).fetchone()
        if row is None:
            db.execute('COMMIT')
            return None
        db.execute('''UPDATE jobs SET state='leased',worker=?,lease_token=?,
          lease_until=?,updated_at=? WHERE id=?''',
          (worker,token,now+lease_seconds,now,row['id']))
        db.execute('COMMIT')
        return {'id':row['id'],'stage':row['stage'],'package':row['package'],'source':row['source'],
                'payload':json.loads(row['payload']),'lease_token':token,
                'lease_until':now+lease_seconds}
    except BaseException:
        db.execute('ROLLBACK')
        raise
    finally:
        db.close()


def complete(job_id,token,state,result=None,path=DB):
    if state not in {'done','needs_check','failed','queued'}:
        raise ValueError('state must be done, needs_check, failed or queued')
    db=connect(path)
    now=time.time()
    try:
        db.execute('BEGIN IMMEDIATE')
        row=db.execute('SELECT * FROM jobs WHERE id=?',(job_id,)).fetchone()
        if not row or row['state']!='leased' or row['lease_token']!=token or row['lease_until']<now:
            raise PermissionError('Missing, expired or incorrect lease')
        db.execute('''UPDATE jobs SET state=?,result=?,worker=NULL,lease_token=NULL,
          lease_until=NULL,updated_at=? WHERE id=?''',
          (state,json.dumps(result,ensure_ascii=False),now,job_id))
        db.execute('COMMIT')
        return {'id':job_id,'state':state}
    except BaseException:
        db.execute('ROLLBACK')
        raise
    finally:
        db.close()


def status(path=DB):
    db=connect(path)
    rows=db.execute('SELECT stage,state,count(*) n FROM jobs GROUP BY stage,state').fetchall()
    db.close()
    by_stage={}
    for row in rows:
        by_stage.setdefault(row['stage'],{})[row['state']]=row['n']
    return {'total':sum(row['n'] for row in rows),'by_stage':by_stage}


def backtranslation_stats():
    path=ROOT/'DDTP-backtranslation-qa.jsonl'
    latest={}
    if path.exists():
        for line in path.read_text().splitlines():
            try:r=json.loads(line)
            except ValueError:continue
            latest[(r.get('package'),r.get('input_sha256'),r.get('model_revision'))]=r
    return {'backtranslation_checked':sum(r.get('status')=='advisory' for r in latest.values()),
            'backtranslation_flagged':sum(bool(r.get('low_overlap')) or r.get('status')=='needs_check'
                                          for r in latest.values())}

def archive_backtranslation_stats():
    """Advisory archive checks and explicitly recorded source comparisons."""
    latest={}
    path=ROOT/'DDTP-archive-backtranslation-qa.jsonl'
    if path.exists():
        for line in path.read_text().splitlines():
            try:r=json.loads(line)
            except ValueError:continue
            latest[(r.get('package'),r.get('input_sha256'),r.get('model_revision'))]=r
    try:
        notes=json.loads((ROOT/'DDTP-archive-backtranslation-triage.json').read_text())
    except (OSError,ValueError):
        notes=[]
    comparisons={(r.get('package'),r.get('source_sha256'),r.get('candidate_sha256'))
                 for r in notes if r.get('status')=='source_compared_no_change'}
    return {'archive_backtranslation_checked':sum(r.get('status')=='advisory' for r in latest.values()),
            'archive_backtranslation_flagged':sum(bool(r.get('low_overlap')) or r.get('status')=='needs_check'
                                                  for r in latest.values()),
            'archive_source_comparisons':len(comparisons)}

def package_flag_stats():
    path=ROOT/'DDTP-package-needs-check.jsonl'
    packages=set()
    if path.exists():
        for line in path.read_text().splitlines():
            try:packages.add(json.loads(line)['package'])
            except (ValueError,KeyError,TypeError):continue
    return {'flagged_package_history':len(packages)}

def package_flags(limit=100):
    path=ROOT/'DDTP-package-needs-check.jsonl'
    latest={}
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                row=json.loads(line)
                latest[(row['package'],row.get('stage'))]=row
            except (ValueError,KeyError,TypeError):continue
    return sorted(latest.values(),key=lambda r:r.get('timestamp',0),reverse=True)[:limit]


def five_tool_stats():
    current=set();lint_errors=0;warnings=0;warning_entries=set();latest=None
    for batch in ROOT.glob('DDTP-batch-*-ready.json'):
        if not re.fullmatch(r'DDTP-batch-\d{3}-ready\.json',batch.name):continue
        manifest=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not manifest.exists():continue
        raw=batch.read_bytes()
        try:report=json.loads(manifest.read_text(encoding='utf-8'));entries=json.loads(raw)
        except (json.JSONDecodeError,OSError):continue
        if report.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():continue
        latest=max(latest or 0,manifest.stat().st_mtime)
        by_key={(x.get('package'),x.get('description_id'),x.get('source_sha256')):x for x in entries}
        for row in report.get('rows',[]):
            key=(row.get('package'),row.get('description_id'),row.get('source_sha256'))
            item=by_key.get(key)
            if item is None:continue
            candidate=hashlib.sha256((item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
            if row.get('candidate_sha256')!=candidate:continue
            if row.get('all_five_reports_current') and all(row.get('tools_current',{}).get(tool) for tool in
                ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology')):
                current.add(key)
            lint_errors+=len(row.get('lint_errors',[]))
            count=len(row.get('lint_warnings',[]))
            warnings+=count
            if count:warning_entries.add(key)
    for batch in ROOT.glob('DDTP-fullko-qa-*-tool-input.json'):
        manifest=batch.with_name(batch.stem+'-alla-granskningar.json')
        if not manifest.exists():continue
        raw=batch.read_bytes()
        try:report=json.loads(manifest.read_text(encoding='utf-8'));entries=json.loads(raw)
        except (json.JSONDecodeError,OSError):continue
        if report.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():continue
        latest=max(latest or 0,manifest.stat().st_mtime)
        by_name={x.get('package'):x for x in entries}
        for row in report.get('rows',[]):
            item=by_name.get(row.get('package'))
            if not item or row.get('source_sha256')!=item.get('source_sha256'):continue
            candidate=hashlib.sha256((item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
            if row.get('candidate_sha256')!=candidate:continue
            key=('qa',row['package'],row['source_sha256'],candidate)
            if row.get('all_five_reports_current') and all(row.get('tools_current',{}).get(tool) for tool in
                ('svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology')):
                current.add(key)
            lint_errors+=len(row.get('lint_errors',[]))
            count=len(row.get('lint_warnings',[]))
            warnings+=count
            if count:warning_entries.add(key)
    return {'five_tool_current':len(current),'lint_errors':lint_errors,
            'warnings_triage':warnings,'warning_entries':len(warning_entries),
            'five_tool_updated':latest}


def review_queue_stats():
    live={}
    if LIVE_QUEUE.exists():
        try:live=json.loads(LIVE_QUEUE.read_text(encoding='utf-8'))
        except (json.JSONDecodeError,OSError):pass
    inventory=ROOT/'ddtss_full_queue_inventory.jsonl'
    inventory_revisions={}
    if inventory.exists():
        for line in inventory.read_text(encoding='utf-8').splitlines():
            try:row=json.loads(line)
            except json.JSONDecodeError:continue
            inventory_revisions[row['package']]=hashlib.sha256((row['source_short']+'\n'+row['source_long']+'\n'+row['swedish_short']+'\n'+row['swedish_long']).encode()).hexdigest()
    qa=ROOT/'ddtss_queue_qa.jsonl';passed=set()
    if qa.exists():
        for line in qa.read_text(encoding='utf-8').splitlines():
            try:row=json.loads(line)
            except json.JSONDecodeError:continue
            if row.get('quality_status')=='pass' and row.get('revision_sha256')==inventory_revisions.get(row.get('package')):
                passed.add(row['package'])
    tool_input=ROOT/'DDTP-fullko-qa-001-tool-input.json'
    manifest=ROOT/'DDTP-fullko-qa-001-tool-input-alla-granskningar.json'
    five_review=set()
    if tool_input.exists() and manifest.exists():
        raw=tool_input.read_bytes()
        try:report=json.loads(manifest.read_text(encoding='utf-8'))
        except json.JSONDecodeError:report={}
        if report.get('batch_sha256')==hashlib.sha256(raw).hexdigest():
            for row in report.get('rows',[]):
                if row.get('all_five_reports_current'):
                    five_review.add((row.get('package'),row.get('source_sha256'),row.get('candidate_sha256')))
    return {'ddtss_pending_review':live.get('pending_review'),
            'ddtss_checked_at':live.get('checked_at'),
            'ddtss_source':live.get('source'),
            'review_qa_passed':len(passed),
            'review_five_tool_proposals':len(five_review)}


def qa_active_workers():
    """Show live QA processes that are outside the dashboard job database."""
    found=[]
    for proc in Path('/proc').iterdir():
        if not proc.name.isdigit():continue
        try:args=(proc/'cmdline').read_bytes().decode('utf-8','replace').split('\0')
        except (OSError,PermissionError):continue
        script=next((Path(arg).name for arg in args if Path(arg).name in
                     ('ddtp_queue_correct_worker.py','ddtp_queue_review_corrected.py',
                      'ddtp_queue_review_existing.py')),None)
        if not script or '--account' not in args:continue
        try:account=args[args.index('--account')+1]
        except IndexError:continue
        if account not in ('yeager','malin','axel','alma'):continue
        match=next((re.search(r'DDTP-fullko-qa-(\d+)',arg) for arg in args
                    if 'DDTP-fullko-qa-' in arg),None)
        label='QA '+match.group(1) if match else 'QA-kön'
        stage='correction' if script=='ddtp_queue_correct_worker.py' else 'review_'+account
        found.append({'package':label,'stage':stage,'worker':account,
                      'priority':2147483647,'lease_until':None,'pid':int(proc.name)})
    return found


def ubuntu_match_stats():
    """Count advisory checks separately from approved and published revisions."""
    counts={'ubuntu_match_advisory':0,'ubuntu_match_lint_errors':0,
            'ubuntu_draft_qa':0,'ubuntu_draft_lint_errors':0,
            'ubuntu_live_review':0,'ubuntu_live_published':0}
    for journal in ROOT.glob('DDTP-popcon-*-live-preflight.jsonl'):
        for line in journal.read_text(encoding='utf-8').splitlines():
            try:status=json.loads(line).get('status')
            except json.JSONDecodeError:continue
            counts['ubuntu_live_review']+=status=='language_review'
            counts['ubuntu_live_published']+=status=='published'
    for batch in (*ROOT.glob('DDTP-ubuntu-current-match-*-tool-input.json'),
                  *ROOT.glob('DDTP-ubuntu-draft-*-tool-input.json')):
        report=batch.with_name(batch.stem+'-alla-granskningar.json')
        try:
            data=json.loads(report.read_text())
            if data.get('batch_sha256')!=hashlib.sha256(batch.read_bytes()).hexdigest():
                continue
            key='ubuntu_draft_qa' if batch.name.startswith('DDTP-ubuntu-draft-') else 'ubuntu_match_advisory'
            counts[key]+=data['all_five_reports_current']
            error_key='ubuntu_draft_lint_errors' if key=='ubuntu_draft_qa' else 'ubuntu_match_lint_errors'
            counts[error_key]+=data['lint_errors']
        except (OSError,ValueError,KeyError):
            continue
    return counts


@lru_cache(maxsize=256)
def _archive_journal(path, modified, size):
    records = {}
    for line in Path(path).read_text().splitlines():
        try:
            row = json.loads(line)
            records[row['package']] = row.get('status')
        except (ValueError, KeyError):
            continue
    return records


def archive_pipeline_stats():
    """Local preflight progress, kept separate from published coverage."""
    records = {}
    for path in sorted(ROOT.glob('DDTP-ubuntu-archive-live-*.jsonl')):
        try:
            stat = path.stat()
            records.update(_archive_journal(str(path), stat.st_mtime_ns, stat.st_size))
        except OSError:
            continue
    running = False
    try:
        result = subprocess.run(
            ['systemctl', '--user', 'is-active', 'ddtp-ubuntu-archive-live-002.service',
             'ddtp-archive-autonomous.service'],
            capture_output=True, text=True, timeout=2)
        running = 'active' in result.stdout.splitlines()
    except (OSError, subprocess.TimeoutExpired):
        pass
    return {
        'archive_live_matched': sum(v == 'language_review' for v in records.values()),
        'archive_live_published': sum(v == 'published' for v in records.values()),
        'archive_live_needs_check': sum(v == 'needs_check' for v in records.values()),
        'archive_pipeline_active': running,
    }


@lru_cache(maxsize=1)
def _background_jobs_at(bucket):
    units = {
        'ddtp-ubuntu-archive-live-002.service': 'Ubuntu · livekontroll',
        'ddtp-draft-pipeline.service': 'Ubuntu · utkast',
        'ddtp-fallback-pipeline.service': 'Debian · utkast',
        'ddtp-archive-autonomous.service': 'Arkivkö · autonom samordning',
        'ddtp-autonomous-intake.service': 'Granskningsintag · övervakning',
        'ddtp-fallback-review.service': 'Debian · granskningspaket',
        'ddtp-archive-submit-worker.service': 'Yeager · insändning',
        'ddtp-separate-malin-review.service': 'Malin · separat granskning',
        'ddtp-additional-review-axel.service': 'Axel · separat granskning',
        'ddtp-additional-review-alma.service': 'Alma · separat granskning',
        'ddtp-record-reviewed-028-030.service': 'Granskningsbevis · avstämning',
        'ddtp-recover-next-batches.service': 'Arkiv · återvunna batcher',
        'ddtp-workbench-semantic.service': 'Språkkontroll · lokal modell',
        'ddtp-backtranslation-qa.service': 'Återöversättning · lokal QA',
        'ddtp-archive-publication-check.service': 'Arkiv · publiceringskontroll',
        'ddtp-attested-live-review.service': 'Personintyg · insänd granskning',
        'ddtp-live-queue-qa.service': 'DDTSS · lokal QA',
        'ddtp-live-queue-audit.service': 'DDTSS · kökontroll',
        'ddtp-postsave-malin-compare.service': 'Malin · lokal efterkontroll',

    }
    jobs = []
    for unit, label in units.items():
        try:
            result = subprocess.run(
                ['systemctl', '--user', 'show', unit, '-p', 'ActiveState', '-p', 'MainPID'],
                capture_output=True, text=True, timeout=2, check=False)
            fields = dict(line.split('=', 1) for line in result.stdout.splitlines() if '=' in line)
            if fields.get('ActiveState') in ('active','activating') and int(fields.get('MainPID', '0')) > 0:
                job = {'unit': unit, 'label': label, 'pid': int(fields['MainPID'])}
                pending = [job['pid']]
                for _ in range(4):
                    children = []
                    for pid in pending:
                        try:
                            args = Path(f'/proc/{pid}/cmdline').read_bytes().decode().split('\0')
                            if any(a.endswith('ddtp_popcon_preflight.py') for a in args) and '--journal' in args:
                                journal = (ROOT / args[args.index('--journal') + 1]).resolve()
                                if journal.parent == ROOT and journal.exists():
                                    with journal.open('rb') as f:
                                        f.seek(max(0, journal.stat().st_size - 8192))
                                        lines = f.read().splitlines()
                                    for line in reversed(lines):
                                        try:
                                            last = json.loads(line)
                                            job.update(last_package=last.get('package'),
                                                       last_status=last.get('status'),
                                                       last_at=journal.stat().st_mtime)
                                            break
                                        except ValueError:
                                            continue
                            childfile = Path(f'/proc/{pid}/task/{pid}/children')
                            children.extend(map(int, childfile.read_text().split()))
                        except (OSError, ValueError, IndexError, UnicodeError):
                            continue
                    pending = children
                jobs.append(job)
        except (OSError, ValueError, subprocess.TimeoutExpired):
            continue
    return jobs


def background_jobs():
    return _background_jobs_at(int(time.time() // 10))


@lru_cache(maxsize=256)
def _recovered_qa_rows(path,mtime,size):
    data=json.loads(path.read_text())
    return tuple((r['package'],r.get('candidate_sha256')) for r in data.get('rows',[])
                 if r.get('all_five_reports_current') and not r.get('lint_errors'))

@lru_cache(maxsize=32)
def _structure_audit_keys(root, audit_mtime, batch_mtimes):
    audit = json.loads((root / 'DDTP-structure-audit.json').read_text())
    batches = {}
    keys = set()
    from ddtp_queue_correct_worker import candidate_sha
    for item in audit:
        batch = item['batch']
        if batch not in batches:
            batches[batch] = {r['package']: r for r in json.loads((root / batch).read_text())}
        row = batches[batch].get(item['package'])
        if row and row['source_sha256'] == item['source_sha256']:
            keys.add((item['package'], candidate_sha(row)))
    return keys


def _structure_and_replacement_keys():
    audit = ROOT / 'DDTP-structure-audit.json'
    manifest = ROOT / 'DDTP-archive-replacements.json'
    flagged, obsolete = set(), set()
    try:
        entries = json.loads(audit.read_text())
        names = sorted({item['batch'] for item in entries})
        mtimes = tuple((name, (ROOT / name).stat().st_mtime_ns) for name in names)
        flagged = _structure_audit_keys(ROOT, audit.stat().st_mtime_ns, mtimes)
    except (OSError, ValueError, KeyError):
        pass
    try:
        for package, entry in json.loads(manifest.read_text()).items():
            obsolete.add((package, entry['old_candidate_sha256']))
    except (OSError, ValueError, KeyError):
        pass
    return flagged, obsolete


def recovered_batch_stats(archive_status):
    keys=set()
    for path in ROOT.glob('DDTP-archive-yeager-reviewed-*-alla-granskningar.json'):
        match=re.fullmatch(r'DDTP-archive-yeager-reviewed-(\d{3,6})-alla-granskningar\.json',path.name)
        if not match or int(match.group(1))<37:continue
        try:
            stat=path.stat()
            keys.update(_recovered_qa_rows(path,stat.st_mtime_ns,stat.st_size))
        except (OSError,ValueError,KeyError):continue
    flagged, obsolete = _structure_and_replacement_keys()
    keys -= obsolete
    counts=Counter()
    for package,candidate in keys:
        row=archive_status.get(package,{})
        status=row.get('status')
        if status=='saved_verified' and row.get('candidate_sha256')==candidate:counts['saved']+=1
        elif (package,candidate) in flagged:counts['structure_check']+=1
        elif status in ('source_needs_check','needs_check_existing','structure_needs_check','scope_needs_check'):counts['needs_check']+=1
        elif status=='already_published':counts['public_present']+=1
        else:counts['waiting']+=1
    return dict(recovered_qa_ready=len(keys),recovered_saved=counts['saved'],
                recovered_waiting_live=counts['waiting'],recovered_needs_check=counts['needs_check'],
                recovered_public_present=counts['public_present'],
                recovered_structure_check=counts['structure_check'])


def autonomous_review_stats():
    state = ROOT / '.ddtp-autonomous-review'
    counts = {}
    for filename, key in [('submitted.jsonl', 'autonomous_saved'),
                          ('public-verification.jsonl', 'autonomous_verified')]:
        latest = {}
        path = state / filename
        if path.exists():
            for line in path.read_text().splitlines():
                try:
                    row = json.loads(line)
                    latest[(row['package'], row.get('candidate_sha256'))] = row.get('status')
                except (ValueError, KeyError):
                    continue
        counts[key] = sum(v == ('saved' if key == 'autonomous_saved' else 'verified')
                          for v in latest.values())
    try:
        runtime = json.loads((state / 'runtime.json').read_text())
    except (OSError, ValueError):
        runtime = {}
    counts['autonomous_phase'] = runtime.get('phase')
    counts['autonomous_heartbeat'] = runtime.get('timestamp')
    completed_packets = set()
    for path in (state / 'ready').glob('*.json'):
        try:
            completed_packets.add(Path(json.loads(path.read_text())['second_packet']).stem)
        except (OSError, ValueError, KeyError):
            continue
    counts['autonomous_awaiting_malin_packets'] = sum(
        p.stem not in completed_packets for p in (state / 'packets').glob('*.provenance'))
    return counts


def qa_activity():
    """Recent saved corrections and reviews, including work outside SQLite."""
    priorities={}
    for manifest in ROOT.glob('DDTP-fullko-qa-*.json'):
        if '-tool-input' in manifest.name or '-utkast' in manifest.name:continue
        try:items=json.loads(manifest.read_text(encoding='utf-8'))
        except (ValueError,OSError):continue
        if not isinstance(items,list):continue
        for item in items:
            if isinstance(item,dict) and item.get('package'):
                priorities[item['package']]=item.get('popcon_rank') or 2147483647
    result=[]
    journals=(*ROOT.glob('DDTP-fullko-qa-*.corrections.jsonl'),
              *ROOT.glob('DDTP-fullko-qa-*.*.corrected-reviews.jsonl'),
              *ROOT.glob('DDTP-fullko-qa-*.*.existing-reviews.jsonl'))
    for journal in journals:
        account_match=re.search(r'\.(yeager|malin|axel|alma)\.(?:corrected|existing)-reviews\.jsonl$',journal.name)
        account=account_match.group(1) if account_match else 'axel'
        stage='correction' if journal.name.endswith('.corrections.jsonl') else 'review_'+account
        for line in journal.read_text(encoding='utf-8').splitlines():
            try:record=json.loads(line)
            except json.JSONDecodeError:continue
            package=record.get('package');stamp=record.get('timestamp')
            if not package or not isinstance(stamp,(int,float)):continue
            result.append({'id':None,'package':package,'stage':stage,
                           'state':record.get('status') if record.get('status') in
                           ('published','needs_check') else 'done',
                           'priority':priorities.get(package,2147483647),
                           'worker':record.get('account',account),'updated_at':stamp,
                           'result':{'status':record.get('status')}})
    return result


def correction_issues():
    total=0
    for journal in ROOT.glob('DDTP-fullko-qa-*.corrections.jsonl'):
        for line in journal.read_text(encoding='utf-8').splitlines():
            try:record=json.loads(line)
            except json.JSONDecodeError:continue
            total+=record.get('status')=='needs_check'
    return total


@lru_cache(maxsize=1)
def _archive_completion_count(signatures):
    from ddtp_completion_audit import audit, records, three_account_audit
    paths = [ROOT / name for name, _, _ in signatures]
    if not all(path.exists() for path in paths):
        return None
    result = audit(records(paths[0]), records(paths[1]), records(paths[2]),
                   json.loads(paths[3].read_text()))
    accounts = three_account_audit(result, records(paths[0]), records(paths[2]), records(paths[4]))
    return (result['complete_exact'], result['published_chain_exact'], result['compared_exact'],
            result['saved_verified'], result['reviewed_exact'], accounts['three_account_complete_exact'],
            accounts['three_account_missing_evidence'])


def archive_completion_counts():
    names = ('DDTP-archive-yeager-submissions.jsonl',
             'DDTP-separate-malin-reviews.jsonl',
             'DDTP-archive-publication-checks.jsonl',
             'DDTP-separate-language-reviews.json',
             'DDTP-additional-reviews.jsonl')
    signatures = []
    for name in names:
        try:
            stat = (ROOT / name).stat()
            signatures.append((name, stat.st_mtime_ns, stat.st_size))
        except OSError:
            return None
    try:
        return _archive_completion_count(tuple(signatures))
    except (OSError, ValueError, KeyError):
        return None


@lru_cache(maxsize=1)
def _attested_counts(signatures):
    from ddtp_completion_audit import attested_review_counts, records
    return attested_review_counts(records(ROOT/'DDTP-attested-live-reviews.jsonl'),
                                  records(ROOT/'DDTP-archive-publication-checks.jsonl'))


def attested_counts():
    paths = [ROOT/'DDTP-attested-live-reviews.jsonl', ROOT/'DDTP-archive-publication-checks.jsonl']
    signatures = tuple((p.name, p.stat().st_mtime_ns, p.stat().st_size) if p.exists()
                       else (p.name, 0, 0) for p in paths)
    try:
        return _attested_counts(signatures)
    except (OSError, ValueError, KeyError):
        return {'self_attested_malin_reviews': None, 'self_attested_malin_public': None,
                'self_attested_three_public': None}


@lru_cache(maxsize=2)
def _postsave_malin_stats(modified, size):
    latest = {}
    path = ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
                latest[(row['package'], row['source_sha256'], row['candidate_sha256'])] = row.get('status')
            except (ValueError, KeyError):
                continue
    counts = Counter(latest.values())
    return {'postsave_malin_equivalent': counts['equivalent'],
            'postsave_malin_needs_check': counts['needs_check'],
            'postsave_malin_unavailable': counts['review_unavailable']}


def postsave_malin_stats():
    path = ROOT/'DDTP-postsave-malin-assistant-checks.jsonl'
    try:
        stat = path.stat()
        return _postsave_malin_stats(stat.st_mtime_ns, stat.st_size)
    except FileNotFoundError:
        return _postsave_malin_stats(0, 0)


@lru_cache(maxsize=2)
def _targeted_revision_public_stats(modified, size):
    path = ROOT/'DDTP-targeted-revision-public-checks.jsonl'
    latest = {}
    if path.exists():
        for line in path.read_text().splitlines():
            try:
                row = json.loads(line)
                latest[(row['package'], row['description_id'], row['candidate_sha256'])] = row['status']
            except (ValueError, KeyError):
                continue
    counts = Counter(latest.values())
    return {'targeted_revision_public_verified': counts['verified'],
            'targeted_revision_public_alternatives': counts['compared_alternative'],
            'targeted_revision_public_pending': counts['pending'] + counts['mismatch']}


def targeted_revision_public_stats():
    try:
        stat = (ROOT/'DDTP-targeted-revision-public-checks.jsonl').stat()
        return _targeted_revision_public_stats(stat.st_mtime_ns, stat.st_size)
    except FileNotFoundError:
        return _targeted_revision_public_stats(0, 0)


def review_packets():
    """List local review pages and exact-revision prerequisite counts."""
    from ddtp_apply_attested_live_review import reviewable
    from ddtp_batch_ids import available_batches
    from ddtp_autonomous_intake import read_packet
    from ddtp_completion_audit import records
    from ddtp_package_flags import blocked_revisions
    history = records(ROOT/'DDTP-attested-live-reviews.jsonl')
    blocked = blocked_revisions()
    result = []
    for batch in available_batches(ROOT):
        try:
            packet = read_packet(ROOT/f'DDTP-live-manual-review-{batch}.json')
        except (OSError, ValueError, KeyError):
            continue
        for account in ('malin', 'axel', 'alma'):
            ready = sum(reviewable(history,row,account,blocked) for row in packet['rows'])
            result.append(dict(batch=batch, account=account, ready=ready, total=len(packet['rows'])))
    return result


def reviewable_names(batch, account):
    from ddtp_apply_attested_live_review import reviewable
    from ddtp_autonomous_intake import read_packet
    from ddtp_completion_audit import records
    from ddtp_package_flags import blocked_revisions
    packet=read_packet(ROOT/f'DDTP-live-manual-review-{batch}.json')
    history=records(ROOT/'DDTP-attested-live-reviews.jsonl')
    blocked=blocked_revisions()
    return [r['package'] for r in packet['rows'] if reviewable(history,r,account,blocked)]


def targeted_public_stats():
    from ddtp_correction_metrics import targeted_counts, unchanged_live_counts
    def read_rows(name):
        try:return [json.loads(line) for line in (ROOT/name).read_text().splitlines() if line.strip()]
        except (OSError,ValueError):return []
    alternates=read_rows('DDTP-public-alternate-reconciliation.jsonl')
    return {
        'public_alternate_reviewed':len({(r['package'],r.get('earlier_candidate_sha256'))
            for r in alternates if r.get('status')=='public_alternate_reviewed'}),
        **targeted_counts(), **unchanged_live_counts()
    }

def stats(path=DB):
    db=connect(path)
    rows=[dict(row) for row in db.execute('SELECT stage,state,count(*) n FROM jobs GROUP BY stage,state')]
    done_rows=[dict(row) for row in db.execute("SELECT stage,payload,result FROM jobs WHERE state='done' AND stage IN ('submit','review_malin','review_axel','review_alma')")]
    active=[dict(row) for row in db.execute('''SELECT package,stage,worker,priority,lease_until,
        updated_at FROM jobs WHERE state='leased' AND lease_until>? ORDER BY lease_until LIMIT 20''',(time.time(),))]
    latest=db.execute('SELECT max(updated_at) FROM jobs').fetchone()[0]
    db.close()
    inventory=ROOT/'ddtss_full_queue_inventory.jsonl'
    inventoried=0
    inventory_updated=inventory.stat().st_mtime if inventory.exists() else None
    if inventory.exists():
        inventoried=sum(1 for line in inventory.read_text(encoding='utf-8').splitlines() if line.strip())
    draft_items=[item for draft in ROOT.glob('DDTP-popcon-batch-*-utkast.json')
                 for item in json.loads(draft.read_text(encoding='utf-8'))]
    ready_items={}
    for ready in ROOT.glob('DDTP-batch-*-ready.json'):
        if not re.fullmatch(r'DDTP-batch-\d{3}-ready\.json',ready.name):continue
        for item in json.loads(ready.read_text(encoding='utf-8')):
            key=(item.get('package'),item.get('description_id'),item.get('source_sha256'))
            ready_items[key]=item
    published={};verified_at={};verification_updated=None
    for verification in ROOT.glob('DDTP-batch-*-ready.public-verification.jsonl'):
        if not re.fullmatch(r'DDTP-batch-\d{3}-ready\.public-verification\.jsonl',verification.name):continue
        verification_updated=max(verification_updated or 0,verification.stat().st_mtime)
        for line in verification.read_text(encoding='utf-8').splitlines():
            try:record=json.loads(line)
            except json.JSONDecodeError:continue
            key=(record.get('package'),record.get('description_id'),record.get('source_sha256'))
            published[key]=record
            if record.get('status')=='verified' and record.get('timestamp_utc'):
                try:stamp=datetime.fromisoformat(record['timestamp_utc']).timestamp()
                except (ValueError,TypeError):continue
                verified_at[key]=min(stamp,verified_at.get(key,stamp))
    batch_public_keys=set()
    for key,item in ready_items.items():
        check=published.get(key,{})
        candidate=hashlib.sha256((item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
        if check.get('status')=='verified' and check.get('candidate_sha256')==candidate:
            batch_public_keys.add((key[0],key[1]))
    alternative_keys=set()
    for journal in ROOT.glob('DDTP-batch-*-ready.public-alternatives.jsonl'):
        for line in journal.read_text(encoding='utf-8').splitlines():
            try: check=json.loads(line)
            except json.JSONDecodeError: continue
            key=(check.get('package'),check.get('description_id'),check.get('source_sha256'))
            item=ready_items.get(key)
            if not item or check.get('status')!='published_alternative' or not check.get('review_note'):
                continue
            candidate=hashlib.sha256((item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest()
            if check.get('candidate_sha256')==candidate:
                alternative_keys.add((key[0],key[1]))
    published_count=len(batch_public_keys)
    queue_public={}
    for journal in (*ROOT.glob('DDTP-fullko-qa-*.corrected-reviews.jsonl'),
                    *ROOT.glob('DDTP-fullko-qa-*.existing-reviews.jsonl')):
        for line in journal.read_text(encoding='utf-8').splitlines():
            try: record=json.loads(line)
            except json.JSONDecodeError: continue
            if record.get('status')!='published' or not record.get('description_id'):continue
            key=(record.get('package'),record['description_id'])
            queue_public[key]=record
    # Corrected queue revisions are outside the ready-batch inventory.
    # Count only exact, independently fetched public revisions still present
    # in the corresponding correction manifest.
    for journal in ROOT.glob('DDTP-fullko-qa-*-approved.public-verification.jsonl'):
        manifest=journal.with_name(journal.name.replace('.public-verification.jsonl','.json'))
        try:
            current={item['package']:(item['source_sha256'],hashlib.sha256(
                (item['candidate_short']+'\n'+item['candidate_long']).encode()).hexdigest())
                for item in json.loads(manifest.read_text())}
            verification_updated=max(verification_updated or 0,journal.stat().st_mtime)
            latest_checks={}
            for line in journal.read_text().splitlines():
                try:record=json.loads(line)
                except json.JSONDecodeError:continue
                name=record.get('package')
                if current.get(name)!=(record.get('source_sha256'),record.get('candidate_sha256')):
                    continue
                latest_checks[name]=record
            for name,record in latest_checks.items():
                if record.get('status')!='verified' or not record.get('description_id'):
                    continue
                record['timestamp']=record.get('first_verified_at',record.get('timestamp',0))
                key=(name,record['description_id'])
                previous=queue_public.get(key)
                if not previous or record.get('timestamp',0)<previous.get('timestamp',0):
                    queue_public[key]=record
        except (OSError,ValueError,KeyError):
            continue
    # Separate account reviews and exact public checks live outside the job DB.
    separate_evidence={}
    try:
        separate_evidence={(r['package'],r['source_sha256'],r['candidate_sha256']):r
            for r in json.loads((ROOT/'DDTP-separate-language-reviews.json').read_text())}
    except (OSError,ValueError,KeyError):
        pass
    separate_reviews={account:set() for account in ('malin','axel','alma')}
    separate_latest={}
    for path in (ROOT/'DDTP-separate-malin-reviews.jsonl',ROOT/'DDTP-additional-reviews.jsonl'):
        if not path.exists():continue
        for line in path.read_text().splitlines():
            try:record=json.loads(line)
            except ValueError:continue
            key=(record.get('package'),record.get('source_sha256'),record.get('candidate_sha256'))
            account=record.get('account')
            if key not in separate_evidence or account not in separate_reviews:continue
            separate_latest[(key,account)]=record
    for (key,account),record in separate_latest.items():
        if record.get('status') in ('reviewed','published'):
            separate_reviews[account].add(key[0])
        if record.get('status')=='published' and record.get('description_id'):
            queue_public[(key[0],record['description_id'])]=record
    from ddtp_assistant_review_metrics import receipts as assistant_receipts
    assistant_reviews,assistant_public=assistant_receipts(ROOT)
    for (name,desc_id),record in assistant_public.items():
        queue_public[(name,desc_id)]=record
    for account,items in assistant_reviews.items():
        separate_reviews[account].update(key[0] for key in items)
    from ddtp_archive_public_stats import archive_public
    archive_exact,archive_alternatives=archive_public(ROOT)
    publication_times=dict(archive_exact)
    for (package,desc_id,source_hash),stamp in verified_at.items():
        if ((package,desc_id) in batch_public_keys and
            published.get((package,desc_id,source_hash),{}).get('status')=='verified'):
            key=(package,desc_id)
            publication_times[key]=min(stamp,publication_times.get(key,stamp))
    for key,record in queue_public.items():
        stamp=record.get('timestamp')
        if isinstance(stamp,(int,float)):
            publication_times[key]=min(stamp,publication_times.get(key,stamp))
    now=time.time()
    published_last_hour=sum(now-3600<=stamp<=now for stamp in publication_times.values())
    published_last_day=sum(now-86400<=stamp<=now for stamp in publication_times.values())
    published_last_week=sum(now-604800<=stamp<=now for stamp in publication_times.values())
    queue_24h=sum(1 for record in queue_public.values()
                      if record.get('timestamp',0)>=time.time()-86400)
    done={stage:set() for stage in ('submit','review_malin','review_axel','review_alma')}
    for row in done_rows:
        if json.loads(row['result'] or '{}').get('status') in ('published_verified','published_alternative'):
            continue
        item=json.loads(row['payload'])
        done[row['stage']].add((item.get('package'),item.get('description_id'),item.get('source_sha256')))
    by_stage={}
    for row in rows:by_stage.setdefault(row['stage'],{})[row['state']]=row['n']
    def count(stage,state):return by_stage.get(stage,{}).get(state,0)
    review_live=review_queue_stats()
    pending_review=review_live.get('ddtss_pending_review')
    if not isinstance(pending_review,int):
        pending_review=count('review','needs_check')
    needs_qa=pending_review+count('submit','needs_check')
    failures=sum(row['n'] for row in rows if row['state']=='failed')
    correction_checks=correction_issues()
    try:
        archive_coverage=json.loads((ROOT/'ddtp_archive_coverage.json').read_text())
    except (OSError,ValueError):
        archive_coverage={}
    try:
        publication_lag=json.loads((ROOT/'DDTP-publication-lag.json').read_text())
    except (OSError,ValueError):
        publication_lag={}
    try:
        signed_exact=json.loads((ROOT/'DDTP-signed-exact-publication-summary.json').read_text())
    except (OSError,ValueError):
        signed_exact={}
    try:
        verified_completion=json.loads((ROOT/'DDTP-verified-completion.json').read_text())
    except (OSError,ValueError):
        verified_completion={}
    try:
        ordered_audit=json.loads((ROOT/'DDTP-assistant-chain-audit.json').read_text())
    except (OSError,ValueError):
        ordered_audit={}
    try:
        signed_qa=json.loads((ROOT/'DDTP-signed-qa-status.json').read_text())
    except (OSError,ValueError):
        signed_qa={}
    try:
        signed_semantic=json.loads((ROOT/'DDTP-signed-semantic-status.json').read_text())
        if signed_semantic.get('release_sha256') != signed_qa.get('release_sha256'):
            signed_semantic={}
    except (OSError,ValueError):
        signed_semantic={}
    try:
        site_stats=json.loads((ROOT/'DDTP-public-site-stats.json').read_text())
    except (OSError,ValueError):
        site_stats={}
    try:
        live_audit = json.loads((ROOT / '.ddtp-live-review-audit-status.json').read_text())
    except (OSError, ValueError):
        live_audit = {}
    archive_submitted = set()
    archive_status = {}
    try:
        for line in (ROOT / 'DDTP-archive-yeager-submissions.jsonl').read_text().splitlines():
            item = json.loads(line)
            archive_status[item['package']]=item
            if item.get('status') == 'saved_verified':
                archive_submitted.add((item['package'], item.get('candidate_sha256')))
    except (OSError, ValueError, KeyError):
        pass
    direct_saved=set()
    try:
        archived_names={name for name,_ in archive_submitted}
        for path in ROOT.glob('DDTP-priority-direct-submissions*.jsonl'):
            for line in path.read_text().splitlines():
                item=json.loads(line)
                if item.get('status')=='saved_verified' and item['package'] not in archived_names:
                    direct_saved.add(item['package'])
    except (OSError, ValueError, KeyError):
        pass
    live_corrections = {}
    for path in (ROOT / '.ddtp-live-review-malin' / 'results').glob('*.json'):
        try:
            item = json.loads(path.read_text())
            live_corrections['reviewed'] = live_corrections.get('reviewed', 0) + (item.get('status') == 'reviewed')
            live_corrections['published'] = live_corrections.get('published', 0) + (item.get('publication_status') == 'verified')
        except (OSError, ValueError):
            continue
    archive_counts = archive_completion_counts() or (None, None, None, None, None, None, None)
    try:
        memory_review = json.loads((ROOT/'DDTP-memory-review-queue-status.json').read_text())
    except (OSError, ValueError):
        memory_review = {}
    from ddtp_verify_observed_live import current_verified_names
    observed_live_complete = len(current_verified_names())
    from ddtp_worker_heartbeat import active_heartbeats
    try:
        chain_reconciliation=json.loads((ROOT/'DDTP-chain-publication-reconciliation.json').read_text())
        if chain_reconciliation.get('release_sha256') != signed_exact.get('release_sha256'):
            chain_reconciliation={}
    except (OSError,ValueError):
        chain_reconciliation={}
    return {'chain_publication_reconciliation':chain_reconciliation,
            'signed_semantic_equivalent':signed_semantic.get('equivalent'),
            'signed_semantic_needs_check':signed_semantic.get('needs_check'),
            'signed_semantic_remaining':signed_semantic.get('eligible_remaining'),
            **attested_counts(), **postsave_malin_stats(), **targeted_revision_public_stats(),
            'assistant_malin_reviews':len(assistant_reviews['malin']),
            'assistant_axel_reviews':len(assistant_reviews['axel']),
            'assistant_alma_reviews':len(assistant_reviews['alma']),
            'assistant_three_public':len(assistant_public),
            'ordered_account_chains':ordered_audit.get('ordered_account_chains'),
            'ordered_public_exact':ordered_audit.get('public_exact_after_chain'),
            'priority_direct_saved':len(direct_saved), 'memory_review_candidates':memory_review.get('unreviewed_candidates'),
            'memory_review_structure_flags':memory_review.get('candidates_with_structure_flags'),
            **targeted_public_stats(),'archive_saved_verified':archive_counts[3], 'archive_reviewed_exact':archive_counts[4],
            'observed_live_three_account_complete':observed_live_complete, 'archive_three_account_complete':archive_counts[5], 'archive_three_account_missing':archive_counts[6],
            'archive_complete_exact':archive_counts[0], 'archive_published_chain':archive_counts[1], 'archive_compared_exact':archive_counts[2], 'archive_yeager_saved': len(archive_submitted), 'live_correction_review': live_corrections, 'live_queue_audit': live_audit, 'as_of':time.time(),'latest_update':latest,'total_jobs':sum(row['n'] for row in rows),
            'archive_coverage':archive_coverage,
            'publication_lag':publication_lag,
            'signed_exact_publication':signed_exact,
            'verified_completion':{k:v for k,v in verified_completion.items() if k != 'complete'},
            'signed_qa':signed_qa,
            'ddtp_site_stats':site_stats,
            'deadline_target':__import__('ddtp_deadline').current(archive_coverage),
            **recovered_batch_stats(archive_status),
            **five_tool_stats(),
            **backtranslation_stats(),
            **archive_backtranslation_stats(),
            **package_flag_stats(),
            **ubuntu_match_stats(),
            **archive_pipeline_stats(),
            'background_jobs':background_jobs(),
            **autonomous_review_stats(),
            **review_live,
            'submitted':len(done['submit']),
            'reviewed_malin':len({key[0] for key in done['review_malin']} | separate_reviews['malin']),
            'reviewed_axel':len({key[0] for key in done['review_axel']} | separate_reviews['axel']),
            'reviewed_alma':len({key[0] for key in done['review_alma']} | separate_reviews['alma']),
            'published':len(batch_public_keys | set(queue_public) | alternative_keys |
                            set(archive_exact) | set(archive_alternatives)),
            'archive_public_exact':len(archive_exact),
            'archive_public_reviewed_alternatives':len(archive_alternatives),
            'published_alternatives':len(alternative_keys - batch_public_keys - set(queue_public)),
            'published_batches':published_count,'published_queue':len(queue_public),
            'published_queue_24h':queue_24h,
            'published_last_hour':published_last_hour,
            'published_last_day':published_last_day,
            'published_last_week':published_last_week,
            'verification_updated':verification_updated,
            'snapshot_size':3811,'inventoried':inventoried,
            'inventory_remaining':max(0,3811-inventoried),'inventory_updated':inventory_updated,
            'language_checked':sum(bool(item.get('language_checked')) for item in draft_items),
            'ready':sum(1 for item in ready_items.values() if item.get('language_checked') and item.get('second_pass_checked') and item.get('live_source_checked')),
            'blocked':needs_qa+failures+correction_checks,'correction_checks':correction_checks,
            'needs_qa_review':pending_review,'needs_qa_submit':count('submit','needs_check'),
            'queued':sum(row['n'] for row in rows if row['state']=='queued'),
            'active':active+active_heartbeats()+qa_active_workers(),'by_stage':by_stage}


def activity_from_journals(root, now):
    """Use recorded outcomes, never SQLite synchronization timestamps."""
    paths = {root/'DDTP-archive-yeager-submissions.jsonl',
             root/'DDTP-assistant-source-checks.jsonl',
             root/'DDTP-separate-malin-reviews.jsonl',
             root/'DDTP-additional-reviews.jsonl'}
    for pattern in ('DDTP-assistent-*-reviews-*.jsonl',
                    'DDTP-lokal-språkrättning-*.submission.jsonl',
                    'DDTP-fullko-qa-*.corrections.jsonl',
                    'DDTP-fullko-qa-*.*.corrected-reviews.jsonl',
                    'DDTP-fullko-qa-*.*.existing-reviews.jsonl'):
        paths.update(root.glob(pattern))
    events = {}
    for path in paths:
        if not path.exists():
            continue
        match = re.search(r'\.(yeager|malin|axel|alma)\.(?:corrected|existing)-reviews\.jsonl$', path.name)
        for line in path.read_text(encoding='utf-8').splitlines():
            try: record = json.loads(line)
            except json.JSONDecodeError: continue
            package, stamp = record.get('package'), record.get('timestamp')
            if (not package or not isinstance(stamp, (int, float)) or not 0 < stamp <= now
                or record.get('verified_existing_review') or record.get('reconciled_existing_revision')):
                continue
            status = record.get('status')
            if status in ('saved', 'saved_verified'):
                stage = 'correction' if path.name.endswith('.corrections.jsonl') else 'submit'
                account = record.get('account') or 'yeager'
            elif status in ('reviewed', 'published'):
                before, after = record.get('review_count_before'), record.get('review_count_after')
                if not ((isinstance(before, int) and isinstance(after, int) and after > before)
                        or (status == 'published' and record.get('description_id'))):
                    continue
                account = record.get('account') or (match.group(1) if match else None)
                if account not in ('yeager', 'malin', 'axel', 'alma'):
                    continue
                stage = 'review_' + account
            else:
                continue
            key = (package, stage)
            if key not in events or stamp > events[key]['updated_at']:
                events[key] = dict(id=None, package=package, stage=stage, worker=account,
                                   state='published' if status == 'published' else 'done',
                                   updated_at=stamp, result={'status': status})
    return sorted(events.values(), key=lambda row: (row['updated_at'], row['package']), reverse=True)


@lru_cache(maxsize=1)
def _activity_journal_cache(bucket):
    return activity_from_journals(ROOT, time.time())


def activity(limit=30, path=DB):
    cap = max(1, min(int(limit), 100))
    return {'events': _activity_journal_cache(int(time.time() // 15))[:cap]}


def jobs(stage=None,state=None,limit=100,path=DB):
    db=connect(path)
    conditions=[];params=[]
    if stage:conditions.append('stage=?');params.append(stage)
    if state:conditions.append('state=?');params.append(state)
    sql='SELECT id,source,package,stage,state,priority,worker,lease_until,updated_at FROM jobs'
    if conditions:sql+=' WHERE '+' AND '.join(conditions)
    sql+=' ORDER BY priority,id LIMIT ?';params.append(max(1,min(int(limit),500)))
    rows=[dict(row) for row in db.execute(sql,params)]
    db.close()
    return rows


@lru_cache(maxsize=1)
def _history_events(bucket):
    """Recorded worker outcomes and independently verified archive checks."""
    from ddtp_speed_metrics import UNITS, SUFFIX
    from ddtp_archive_public_stats import archive_public
    since=time.time()-32*86400
    events=[]
    unavailable=[]
    for stage,unit in UNITS.items():
        try:
            proc=subprocess.run(['journalctl','--user','-u',unit,'--since',
                '32 days ago','-o','json','--no-pager'],capture_output=True,
                text=True,check=True,timeout=30)
            for line in proc.stdout.splitlines():
                try:
                    row=json.loads(line)
                    msg=row.get('MESSAGE','')
                    if not isinstance(msg,str) or not msg.endswith(SUFFIX[stage]):continue
                    stamp=int(row['__REALTIME_TIMESTAMP'])/1_000_000
                    if stamp>=since:events.append((stamp,stage,msg.split()[0]))
                except (ValueError,KeyError,IndexError):continue
        except (OSError,subprocess.SubprocessError):
            unavailable.append(stage)
    exact,_=archive_public(ROOT)
    events.extend((stamp,'verified',str(key)) for key,stamp in exact.items()
                  if stamp>=since)
    # Current review workers are transient systemd units. Their durable receipts
    # also cover runs which no longer have a loaded unit.
    from ddtp_verified_completion import receipts, ACCOUNTS
    for row in receipts(ROOT):
        account=row.get('account')
        stamp=row.get('timestamp')
        before,after=row.get('review_count_before'),row.get('review_count_after')
        valid=not row.get('verified_existing_review') and (
            (row.get('status')=='reviewed' and isinstance(before,int)
             and isinstance(after,int) and after>before)
            or (row.get('status')=='published' and bool(row.get('description_id'))))
        if (account in ACCOUNTS and valid and row.get('package')
            and isinstance(stamp,(int,float)) and stamp>=since):
            events.append((stamp,account,row['package']))
    journals=[ROOT/'DDTP-archive-yeager-submissions.jsonl',
              *ROOT.glob('DDTP-lokal-språkrättning-[0-9][0-9][0-9].submission.jsonl')]
    for path in journals:
        if not path.exists():continue
        for line in path.read_text().splitlines():
            try:row=json.loads(line)
            except ValueError:continue
            stamp=row.get('timestamp')
            if (row.get('status') in ('saved','saved_verified')
                and not row.get('reconciled_existing_revision') and row.get('package')
                and isinstance(stamp,(int,float)) and stamp>=since):
                events.append((stamp,'submit',row['package']))
    return tuple(events),tuple(unavailable)


def history(period, now=None):
    now=time.time() if now is None else now
    step,number={'24h':(3600,24),'7d':(21600,28),'30d':(86400,30)}[period]
    end=int(now//step)*step
    start=end-(number-1)*step
    events,unavailable=_history_events(int(time.time()//120))
    stages=('submit','malin','axel','alma','verified')
    buckets=[{'at':start+i*step,**dict.fromkeys(stages,0)} for i in range(number)]
    seen=set()
    for stamp,stage,key in sorted(events):
        if not start<=stamp<=now:continue
        identity=(stage,key)
        if identity in seen:continue
        seen.add(identity)
        index=int((stamp-start)//step)
        if 0<=index<number:buckets[index][stage]+=1
    return {'range':period,'step_seconds':step,'buckets':buckets,
            'unavailable':unavailable,'as_of':now,
            'note':'Unika paket per steg i perioden. Publicering avser verifierade arkivkontroller.'}


class Handler(BaseHTTPRequestHandler):
    db_path=DB
    stats_lock = threading.Lock()
    stats_snapshot = None
    stats_snapshot_at = 0

    def cached_stats(self):
        cls = type(self)
        with cls.stats_lock:
            if cls.stats_snapshot is None or time.monotonic() - cls.stats_snapshot_at >= 30:
                cls.stats_snapshot = stats(self.db_path)
                cls.stats_snapshot_at = time.monotonic()
            return cls.stats_snapshot
    def reply(self,code,object):
        body=json.dumps(object,ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type','application/json; charset=utf-8')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers();self.wfile.write(body)
    def read_json(self):
        size=int(self.headers.get('Content-Length','0'))
        if size>2_000_000:raise ValueError('Request too large')
        return json.loads(self.rfile.read(size) or b'{}')
    def do_GET(self):
        url=urlparse(self.path)
        if url.path=='/api/review-packets':
            return self.reply(200,{'packets':review_packets()})
        match=re.fullmatch(r'/review/((?:[a-z]|b[0-9]{6}))/(malin|axel|alma)',url.path)
        if match:
            from ddtp_batch_ids import available_batches
            batch,account=match.groups()
            if batch not in available_batches(ROOT):
                return self.reply(404,{'error':'Okänd omgång'})
            suffix='' if account=='malin' else '-'+account
            path=ROOT/f'DDTP-live-manual-review-{batch}{suffix}.html'
            if not path.is_file():return self.reply(404,{'error':'Underlag saknas'})
            page=path.read_text(encoding='utf-8')
            names=json.dumps(reviewable_names(batch,account),ensure_ascii=False).replace('<','\\u003c')
            marker='let index=0, decisions={};'
            if marker not in page:return self.reply(503,{'error':'Ogiltigt granskningsunderlag'})
            page=page.replace(marker, 'const eligibleNames=new Set('+names+');\n'
                'packet.rows=packet.rows.filter(r=>eligibleNames.has(r.package));\n'
                "if(!packet.rows.length){document.getElementById('position').textContent="
                "'Inga revisioner redo för denna granskare';document.getElementById('save').disabled=true;}\n"
                +marker,1)
            content=page.encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type','text/html; charset=utf-8')
            self.send_header('Cache-Control','no-store')
            self.send_header('Content-Length',str(len(content)))
            self.end_headers();self.wfile.write(content);return
        if url.path=='/api/daily-accounts':
            try:
                data=json.loads((ROOT/'DDTP-daily-account-progress.json').read_text())
            except (OSError,ValueError):
                return self.reply(503,{'error':'Dygnsstatistik saknas'})
            try:
                live=json.loads((ROOT/'DDTP-live-account-queues.json').read_text())['accounts']
                for account, values in data['accounts'].items():
                    values['live_queue']=live.get(account,{})
            except (OSError,ValueError,KeyError):
                pass
            return self.reply(200,data)
        if url.path=='/api/package-flags':
            return self.reply(200,{'flags':package_flags()})
        if url.path=='/api/watchdog':
            try: data=json.loads((ROOT/'DDTP-watchdog-status.json').read_text())
            except (OSError,ValueError):return self.reply(503,{'error':'Watchdog saknar status'})
            return self.reply(200,data)
        if url.path=='/api/status':return self.reply(200,status(self.db_path))
        if url.path=='/api/stats':return self.reply(200,self.cached_stats())
        if url.path=='/api/history':
            period=parse_qs(url.query).get('range',['24h'])[0]
            if period not in ('24h','7d','30d'):
                return self.reply(400,{'error':'Ogiltigt tidsintervall'})
            return self.reply(200,history(period))
        if url.path=='/api/activity':
            q=parse_qs(url.query)
            return self.reply(200,activity(q.get('limit',[30])[0],self.db_path))
        if url.path=='/api/jobs':
            q=parse_qs(url.query)
            return self.reply(200,{'jobs':jobs(q.get('stage',[None])[0],q.get('state',[None])[0],q.get('limit',[100])[0],self.db_path)})
        if url.path=='/':
            content=(ROOT/'ddtp_dashboard.html').read_bytes()
            self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(content)));self.end_headers();self.wfile.write(content);return
        self.reply(404,{'error':'not found'})
    def do_POST(self):
        try:
            data=self.read_json()
            if self.path=='/api/sync':
                return self.reply(200,{'total':sync(self.db_path),'status':status(self.db_path)})
            if self.path=='/api/jobs/claim':
                return self.reply(200,{'job':claim(data.get('stage'),data.get('worker'),data.get('lease_seconds',120),self.db_path)})
            parts=self.path.strip('/').split('/')
            if len(parts)==4 and parts[:2]==['api','jobs'] and parts[3]=='complete':
                return self.reply(200,complete(int(parts[2]),data.get('lease_token'),data.get('state'),data.get('result'),self.db_path))
            self.reply(404,{'error':'not found'})
        except (ValueError,TypeError) as e:self.reply(400,{'error':str(e)})
        except PermissionError as e:self.reply(409,{'error':str(e)})
    def log_message(self,format,*args):
        pass


def main():
    p=argparse.ArgumentParser()
    p.add_argument('action',choices=['serve','sync','status'],nargs='?',default='serve')
    p.add_argument('--db',type=Path,default=DB)
    p.add_argument('--port',type=int,default=8765)
    args=p.parse_args()
    if args.action=='sync':print(sync(args.db));return
    if args.action=='status':print(json.dumps(status(args.db),ensure_ascii=False));return
    Handler.db_path=args.db
    # Bind before the potentially lengthy inventory reconciliation.
    connect(args.db).close()
    server=ThreadingHTTPServer(('127.0.0.1',args.port),Handler)
    stop_sync=threading.Event()
    def periodic_sync():
        while not stop_sync.is_set():
            try: sync(args.db)
            except Exception as error: print(f'sync error: {error}',flush=True)
            if stop_sync.wait(120):break
    threading.Thread(target=periodic_sync,daemon=True,name='ddtp-dashboard-sync').start()
    def periodic_live_queue():
        while not stop_sync.is_set():
            try: refresh_live_queue()
            except Exception as error: print(f'DDTSS count refresh error: {error}',flush=True)
            if stop_sync.wait(300):break
    threading.Thread(target=periodic_live_queue,daemon=True,name='ddtp-dashboard-live-count').start()
    print(f'http://127.0.0.1:{args.port}/',flush=True)
    try: server.serve_forever()
    finally: stop_sync.set()

if __name__=='__main__':main()
