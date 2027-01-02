#!/usr/bin/env python3
"""Queue hash-bound structured drafts for semantic review, never for submission."""
import argparse
import fcntl
import hashlib
import json
import time
import subprocess
from pathlib import Path
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_offline_fallback import signed_rows
from ddtp_offline_review import ROOT,SPOOL,connect,used_revisions,structured_target,source_held,triage_accepted
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_send_parallel import validate
from ddtp_advisory_triage import triage
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK

def local_qa_revision(db, name, source, candidate, spool, status, require_warnings):
 """Identify one exact, unreviewed local revision from its bound QA report."""
 matches=db.execute("SELECT candidate,item,evidence FROM jobs WHERE package=? AND source=? AND status=?",(name,source,status)).fetchall()
 other=db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND status NOT IN (?, 'superseded') LIMIT 1",(name,source,status)).fetchone()
 if len(matches)!=1 or other:return None
 old,raw,evidence=matches[0]
 if old==candidate:return None
 try:
  item=json.loads(raw);e=json.loads(evidence or '{}')
  if (item.get('source_sha256')!=source or sha(item['original_short'],item['original_long'])!=source
      or candidate_sha(item)!=old or item.get('live_source_checked') or e.get('format_problem')
      or (require_warnings and not e.get('qa_warnings'))
      or not set(e).issubset({'qa_report','qa_warnings','format_problem'})):return None
  if status=='model_pending' and not item.get('structured_list_source_bound'):return None
  report=Path(e['qa_report']).resolve()
  if report.parent!=spool.resolve() or not report.name.endswith('-alla-granskningar.json'):return None
  batch=report.with_name(report.name.replace('-alla-granskningar.json','.json'))
  qa=json.loads(report.read_text());data=batch.read_bytes()
  if qa.get('batch_sha256')!=hashlib.sha256(data).hexdigest():return None
  rows=[r for r in json.loads(data) if r.get('package')==name]
  checks=[r for r in qa['rows'] if r.get('package')==name]
  if len(rows)!=1 or len(checks)!=1:return None
  q=checks[0]
  if (rows[0].get('source_sha256')!=source or candidate_sha(rows[0])!=old
      or q.get('source_sha256')!=source or q.get('candidate_sha256')!=old
      or not q.get('all_five_reports_current') or q.get('lint_errors')
      or q.get('lint_warnings')!=e.get('qa_warnings',[])):return None
 except (OSError,ValueError,TypeError,KeyError):return None
 return old


def qa_warning_hold(db, name, source, candidate, spool):
 return local_qa_revision(db,name,source,candidate,spool,'needs_check',True)


def pending_qa_revision(db, name, source, candidate, spool):
 return local_qa_revision(db,name,source,candidate,spool,'model_pending',False)

def unreviewed_qa_pending(db, name, source, candidate):
 """Identify a single untouched structured draft, never a reviewed or live job."""
 matches=db.execute("SELECT candidate,item,evidence FROM jobs WHERE package=? AND source=? AND status='qa_pending'",(name,source)).fetchall()
 other=db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND status NOT IN ('qa_pending','superseded') LIMIT 1",(name,source)).fetchone()
 if len(matches)!=1 or other:return None
 old,raw,evidence=matches[0]
 try:
  item=json.loads(raw)
  if (old==candidate or evidence not in (None,'','{}')
      or item.get('source_sha256')!=source
      or sha(item['original_short'],item['original_long'])!=source
      or candidate_sha(item)!=old or not item.get('structured_list_source_bound')
      or item.get('live_source_checked') or item.get('language_checked')
      or item.get('second_pass_checked')):
   return None
 except (ValueError,TypeError,KeyError):return None
 return old


def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('batch',nargs='?',type=Path,default=ROOT/'DDTP-structured-reviewed-477.json')
 ap.add_argument('--replace-pending',action='store_true',help='Replace an unreviewed structured draft of the same source')
 ap.add_argument('--replace-unreviewed-qa-pending',action='store_true',help='Replace a single untouched structured QA-pending draft')
 ap.add_argument('--replace-held',action='store_true',help='Replace a locally held structured draft after correction')
 ap.add_argument('--replace-qa-held',action='store_true',help='Replace an exact local draft held for recorded lint warnings')
 args=ap.parse_args()
 batch=args.batch
 report=batch.with_name(batch.stem+'-alla-granskningar.json')
 raw=batch.read_bytes()
 qa=json.loads(report.read_text())
 if qa['batch_sha256']!=hashlib.sha256(raw).hexdigest():raise ValueError('Stale QA')
 from linta_ddtp_batch import LINTER
 revision=subprocess.check_output(['git','-C',str(LINTER.parent),'rev-parse','HEAD'],text=True).strip()
 if (qa.get('linter_revision')!=revision or set(qa.get('tools',[]))!=
     {'svlang','hunspell-sv','swedish-tm','l10n-lint','swedish-foss-terminology'}):
  raise ValueError('Stale or incomplete tool evidence')
 checks={q['package']:q for q in qa['rows']}
 verify_indexes()
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 published={md for md,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
 sources={(r['package'],r['source_sha256']):r for r in signed_rows(ROOT)}
 db=connect()
 try:
  with (SPOOL/'worker-prepare-qa.lock').open('a') as lock:
   try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError:print('Preparation busy');return
   used=used_revisions(db,release)
   for row in json.loads(raw):
    n=row['package'];s=row['source_sha256'];c=candidate_sha(row)
    original=sources.get((n,s));q=checks.get(n,{})
    previous=None
    previous_status=None
    if args.replace_held:
     matches=db.execute("SELECT candidate,item,evidence FROM jobs WHERE package=? AND source=? AND status='needs_check'",(n,s)).fetchall()
     other=db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND status NOT IN ('needs_check','superseded') LIMIT 1",(n,s)).fetchone()
     if len(matches)==1 and not other:
      old_candidate,old_item,old_evidence=matches[0]
      old_item=json.loads(old_item);old_evidence=json.loads(old_evidence or '{}')
      if (old_candidate!=c and old_item.get('source_sha256')==s
          and sha(old_item['original_short'],old_item['original_long'])==s
          and candidate_sha(old_item)==old_candidate and not old_item.get('live_source_checked')
          and ((old_evidence.get('status')=='needs_check' and old_evidence.get('model')=='qwen3-local') or
               (old_evidence.get('status')=='local_assistant_compared' and
                old_evidence.get('separate_local_comparison',{}).get('model')=='qwen3-local' and
                old_evidence['separate_local_comparison'].get('passed') is False))):
       previous=old_candidate;previous_status='needs_check'
    if args.replace_qa_held:
     old=qa_warning_hold(db,n,s,c,SPOOL)
     if old:
      previous=old;previous_status='needs_check'
    if args.replace_pending:
     matches=db.execute("SELECT candidate,item,evidence FROM jobs WHERE package=? AND source=? AND status='model_pending'",(n,s)).fetchall()
     other=db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND status NOT IN ('model_pending','superseded') LIMIT 1",(n,s)).fetchone()
     if len(matches)==1 and not other:
      old_candidate,old_item,old_evidence=matches[0]
      old_item=json.loads(old_item);old_evidence=json.loads(old_evidence or '{}')
      if (old_candidate!=c and old_item.get('structured_list_source_bound')
          and (old_evidence.get('semantic_review_pending') or
               pending_qa_revision(db,n,s,c,SPOOL)==old_candidate)
          and old_item.get('source_sha256')==s
          and sha(old_item['original_short'],old_item['original_long'])==s
          and candidate_sha(old_item)==old_candidate and not old_item.get('live_source_checked')):
       previous=old_candidate;previous_status='model_pending'
    if args.replace_unreviewed_qa_pending:
     old=unreviewed_qa_pending(db,n,s,c)
     if old:
      previous=old;previous_status='qa_pending'
    if (not original or original['description_md5'] in published or ((n,s) in used and not previous)
        or original['original_short']!=row['original_short']
        or original['original_long']!=row['original_long']
        or structured_target(row)!=row['candidate_long']
        or row['local_short']!=row['candidate_short']
        or not q.get('all_five_reports_current') or q.get('lint_errors')
        or q.get('source_sha256')!=s or q.get('candidate_sha256')!=c
        or requires_scope_review(row['original_short'],row['original_long'])
        or RISK.search(row['original_short']+' '+row['original_long'])
        or source_held(row) or not triage_accepted(row)):
     print(n,'not eligible');continue
    if previous and db.execute("SELECT 1 FROM jobs WHERE package=? AND source=? AND candidate=?",(n,s,c)).fetchone():
     print(n,'replacement already exists');continue
    item=dict(row,language_checked=False,second_pass_checked=False,live_source_checked=False,
              advisory_only=True,signed_release_sha256=release,structured_list_source_bound=True)
    try:
     validate(dict(item,language_checked=True))  # Format validation only.
    except ValueError as exc:
     print(n,'format held:',str(exc)[:160]);continue
    with db:
     if previous:
      changed=db.execute("UPDATE jobs SET status='superseded' WHERE package=? AND source=? AND candidate=? AND status=?",(n,s,previous,previous_status)).rowcount
      if changed!=1:raise RuntimeError('Pending revision changed during replacement')
     db.execute('INSERT OR IGNORE INTO jobs(package,source,candidate,rank,release,item,status,evidence) VALUES(?,?,?,?,?,?,?,?)',
      (n,s,c,row['popcon_rank'],release,json.dumps(item,ensure_ascii=False),'model_pending',
       json.dumps(dict(qa_report=report.name,format_checked=True,semantic_review_pending=True))))
    print(n,'queued for semantic comparison',flush=True)
 finally:db.close()
if __name__=='__main__':main()
