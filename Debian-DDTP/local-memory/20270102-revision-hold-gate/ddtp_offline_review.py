#!/usr/bin/env python3
"""Review cached Ubuntu candidates against signed Debian sources without DDTSS."""
import argparse,fcntl,hashlib,json,os,re,sqlite3,subprocess,sys,textwrap,time
from pathlib import Path
from ddtp_autonomous_intake import write_json
from ddtp_batch_paths import archive_batches
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_content_scope import requires_scope_review
from ddtp_local_translate import RISK
from ddtp_queue_correct_worker import sha,candidate_sha
from ddtp_structure_gate import source_list_markers,structure_issues
from ddtp_advisory_triage import triage, recorded_exception, valid_review_exception
from ddtp_verify_signed_publications import text_key
from ddtp_source_identity import source_identity
from ddtp_workbench_semantic_stage import (compare_draft_group,stage,source_held,
 revision_blocked,blocked_revisions,comparison_metadata,EVIDENCE)

ROOT=Path(__file__).resolve().parent
SPOOL=ROOT/'.ddtp-offline-review'
SOURCE=ROOT/'DDTP-review-workbench-ubuntu-current-signed.json'

def connect():
 SPOOL.mkdir(exist_ok=True)
 db=sqlite3.connect(SPOOL/'queue.sqlite3',timeout=30)
 db.execute("""CREATE TABLE IF NOT EXISTS jobs (
  package TEXT, source TEXT, candidate TEXT, rank INTEGER, release TEXT,
  item TEXT, status TEXT, evidence TEXT, retry REAL DEFAULT 0,
  PRIMARY KEY(package,source,candidate))""")
 return db

def records(db,status,limit):
 return [(p,s,c,json.loads(item)) for p,s,c,item in db.execute(
  'SELECT package,source,candidate,item FROM jobs WHERE status=? AND retry<=? ORDER BY rank,package LIMIT ?',
  (status,time.time(),limit))]

def preferred_revision(db, name, source, candidate):
 """Find an already reviewed or staged alternative for the same source."""
 return db.execute("""SELECT candidate,status FROM jobs
   WHERE package=? AND source=? AND candidate<>?
   AND status IN ('assistant_compared','local_compared','staging','staged',
                  'existing_stage','already_published','signed_present')
   ORDER BY CASE status WHEN 'already_published' THEN 0 WHEN 'signed_present' THEN 0
     WHEN 'staged' THEN 1 WHEN 'staging' THEN 2 ELSE 3 END,candidate LIMIT 1""",
   (name,source,candidate)).fetchone()

def structured_target(row):
 """Accept explicitly formatted lists only for the exact bound revision."""
 target=row.get('structured_candidate_long')
 if (not isinstance(target,str) or row.get('structured_source_sha256')!=row.get('source_sha256')
     or sha(row['original_short'],row['original_long'])!=row.get('source_sha256')
     or sha(row.get('local_short',''),target)!=row.get('structured_candidate_sha256')
     or structure_issues(row['original_long'],target)):
  return None
 return target

def triage_accepted(item):
 """Retain only explicitly documented exceptions for this exact revision."""
 if not triage(item)['issues']:return True
 exception=recorded_exception(item)
 if not valid_review_exception(item,exception):return False
 item['triage_exception']=exception
 return True

def used_revisions(db, release):
 """Exclude exact source revisions, allowing changed descriptions to be reviewed."""
 used=set()
 for name,source,raw in db.execute(
  "SELECT package,source,item FROM jobs WHERE status NOT IN "
  "('source_not_current','signed_present') OR release=?", (release,)):
  used.add((name,source))
  identity=source_identity(json.loads(raw))
  if identity:used.add((name,identity))
 for path in archive_batches(ROOT):
  for row in json.loads(path.read_text()):
   if row.get('source_sha256'):
    used.add((row['package'],row['source_sha256']))
    identity=source_identity(row)
    if identity:used.add((row['package'],identity))
 return used

def retire_noncurrent(db,index):
 """Retain local evidence but stop reviewing descriptions absent from signed packages."""
 statuses=('model_pending','assistant_compared','local_compared','qa_pending',
           'manual_required','needs_check')
 placeholders=','.join('?' for _ in statuses)
 rows=db.execute('SELECT package,source,candidate,item FROM jobs WHERE status IN ('+
                 placeholders+')',statuses).fetchall()
 retired=0
 with db:
  for name,source,candidate,raw in rows:
   item=json.loads(raw)
   md5=item.get('description_md5')
   if not md5 or md5 in index.get(name,set()):continue
   retired+=db.execute('UPDATE jobs SET status=?,retry=0 WHERE package=? AND source=? '
       'AND candidate=? AND status IN ('+placeholders+')',
       ('source_not_current',name,source,candidate,*statuses)).rowcount
 return retired

def retire_staged_source_aliases(db,index):
 """Retire held whitespace aliases when the exact signed source is staged."""
 held=('model_pending','assistant_compared','local_compared','qa_pending',
       'manual_required','needs_check')
 staged={}
 for name,source,raw in db.execute("SELECT package,source,item FROM jobs WHERE status='staged'"):
  item=json.loads(raw)
  md5=item.get('description_md5')
  if (not md5 or md5 not in index.get(name,set())
      or sha(item['original_short'],item['original_long'])!=source
      or hashlib.md5((item['original_short']+'\n'+item['original_long']+'\n').encode()).hexdigest()!=md5):
   continue
  identity=source_identity(item)
  if identity:staged[(name,identity)]=source
 placeholders=','.join('?' for _ in held)
 rows=db.execute('SELECT package,source,candidate,item FROM jobs WHERE status IN ('+placeholders+')',held).fetchall()
 count=0
 with db:
  for name,source,candidate,raw in rows:
   item=json.loads(raw)
   canonical=staged.get((name,source_identity(item)))
   if canonical and canonical!=source and sha(item['original_short'],item['original_long'])==source:
    count+=db.execute('UPDATE jobs SET status=?,retry=0 WHERE package=? AND source=? AND candidate=? '
                      'AND status IN ('+placeholders+')',
                      ('superseded',name,source,candidate,*held)).rowcount
 return count

def prepare(db,limit):
 from ddtp_current_description_index import package_index
 current=package_index()
 verify_indexes()
 from ddtp_refresh_job_ranks import load_ranks,refresh
 print('Refreshed Popcon priorities',refresh(db,load_ranks()),flush=True)
 from ddtp_signed_paragraph_memory import build,apply,migrate
 memory=build(verify=False)
 print('Signed paragraph draft revisions',migrate(db,memory,limit),flush=True)
 from ddtp_curated_paragraph_memory import build as curated_build, migrate as curated_migrate
 print('Curated paragraph draft revisions',curated_migrate(db,curated_build(SPOOL),limit),flush=True)
 from ddtp_signed_short_memory import build as build_short, apply as apply_short, migrate as migrate_short
 short_memory=build_short()
 print('Signed synopsis draft revisions',migrate_short(db,short_memory,limit),flush=True)
 release=hashlib.sha256((INDEX/'InRelease').read_bytes()).hexdigest()
 signed_sv={md5 for md5,_,_ in descriptions(INDEX/'Translation-sv.bz2')}
 used=used_revisions(db,release)
 rows=json.loads(SOURCE.read_text())
 # Exact signed-index matches can be reviewed before DDTSS supplies a live ID.
 from ddtp_offline_ubuntu_candidates import candidates as ubuntu_candidates
 rows.extend(ubuntu_candidates())
 # Live DDTSS preflight is optional for local work. The signed index supplies
 # the exact source, and the live description ID is resolved at promotion.
 from ddtp_offline_fallback import signed_rows
 from ddtp_offline_fallback import references
 refs=references(ROOT)
 from ddtp_recover_fallback_lists import recover_signed_rows
 # Recover unambiguous list line breaks without changing Swedish words.
 # These drafts still pass the normal source, triage, QA and model gates.
 rows.extend(recover_signed_rows(signed_rows(ROOT,refs)))
 # A signed description can be shared by multiple binary packages. Recover
 # drafts for aliases only when the complete signed source matches, without
 # inheriting any review or submission state.
 from ddtp_offline_alias_candidates import candidates as alias_candidates
 import csv
 with (ROOT/'.ddtp-current-popcon.tsv').open() as stream:
  ranks=[(r['paket'],int(r['popcon_rank']),r['beskrivnings_md5'])
         for r in csv.DictReader(stream,delimiter='\t')]
 excluded=set(signed_sv)
 excluded.update(r.get('description_md5') for r in rows)
 excluded.update(r[0] for r in db.execute("SELECT json_extract(item,'$.description_md5') FROM jobs"))
 aliases=alias_candidates(refs,(r for filename in ('Translation-en.xz','Translation-contrib-en.xz')
      for r in descriptions(INDEX/filename)),ranks,excluded)
 rows.extend(aliases)
 # Historical drafts are not approvals. Reuse them only after matching the
 # complete current signed English source and pass them through normal QA.
 from ddtp_popcon_draft_intake import candidates as popcon_candidates
 rows.extend(popcon_candidates(ROOT,used,signed_sv,limit=500))
 # Locally generated fallback drafts can be checked even when no Ubuntu
 # translation exists or DDTSS has never returned a live description.
 for path in sorted(ROOT.glob('DDTP-review-workbench-fallback-*.json')):
  try:
   fallback=json.loads(path.read_text())
   if isinstance(fallback,list):rows.extend(fallback)
  except (OSError,ValueError):
   continue
 selected={}
 blocked=blocked_revisions()
 for r in sorted(rows,key=lambda x:(int(x.get('popcon_rank') or 2147483647),
                                    x['package'],not bool(x.get('ubuntu_short')))):
  name=r['package']
  if r.get('description_md5') not in current.get(name,set()):continue
  if ((name,r.get('source_sha256')) in used
      or (source_identity(r) and (name,source_identity(r)) in used) or name in selected
      or r.get('description_md5') in signed_sv):continue
  variant='ubuntu' if r.get('ubuntu_short') and r.get('ubuntu_paragraphs') else 'local'
  if not r.get(variant+'_short') or not r.get(variant+'_paragraphs'):continue
  if not all(k in r for k in ('description_md5','description_id','source_sha256',
                               'original_short','original_long')):continue
  short,long=r['original_short'],r['original_long']
  structured=structured_target(r) if variant=='local' else None
  if (sha(short,long)!=r.get('source_sha256') or requires_scope_review(short,long)
      or RISK.search(short+' '+long) or (source_list_markers(long) and not structured)):continue
  paras=r[variant+'_paragraphs']
  if len(paras)!=len(re.split(r'\n[ \t]*\.[ \t]*\n',long.strip())):continue
  target=structured or '\n .\n'.join(textwrap.fill(p.strip(),79,initial_indent=' ',subsequent_indent=' ',
       break_long_words=False,break_on_hyphens=False) for p in paras)
  item={k:r[k] for k in ('package','description_md5','description_id','source_sha256',
                          'original_short','original_long')}
  item.update(popcon_rank=int(r.get('popcon_rank') or 2147483647),
    candidate_short=r[variant+'_short'],candidate_long=target,ubuntu_sources=r.get('ubuntu_sources',[]),
    live_source_checked=False,language_checked=False,second_pass_checked=False,advisory_only=True,
    provenance=variant+' candidate; signed Debian source pending verification',draft_variant=variant)
  if structured:
   item['structured_list_source_bound']=True
  else:
   item=apply(item,memory)
  item=apply_short(item,short_memory)
  if (structure_issues(long,item['candidate_long']) or not triage_accepted(item)
      or source_held(item) or revision_blocked(item,blocked)):continue
  selected[name]=item
  if len(selected)>=limit:break
 if not selected:return 0
 matched={}
 for file in ('Translation-en.xz','Translation-contrib-en.xz'):
  for md5,name,lines in descriptions(INDEX/file):
   if name not in selected or not lines or not lines[0].startswith('Description-en: '):continue
   item=selected[name]
   if text_key(lines[0].split(': ',1)[1],'\n'.join(lines[1:]))==text_key(item['original_short'],item['original_long']):
    matched[name]=md5
 count=0
 with db:
  for name,item in selected.items():
   md5=matched.get(name)
   status=('source_not_current' if md5!=item['description_md5'] else
           'signed_present' if md5 in signed_sv else 'qa_pending')
   item['signed_release_sha256']=release
   db.execute('INSERT OR REPLACE INTO jobs(package,source,candidate,rank,release,item,status) VALUES(?,?,?,?,?,?,?)',
     (name,item['source_sha256'],candidate_sha(item),item['popcon_rank'],release,
      json.dumps(item,ensure_ascii=False),status))
   count+=int(status=='qa_pending')
 return count

def recover_duplicate_qa(db):
 """Requeue only local QA collisions, preserving real format/tool holds."""
 repaired=0
 for name,source,candidate,evidence in db.execute(
     "SELECT package,source,candidate,evidence FROM jobs WHERE status='needs_check'").fetchall():
  try:
   e=json.loads(evidence or '{}')
   path=Path(e['qa_report']).resolve()
   if path.parent!=SPOOL.resolve() or e.get('format_problem'):continue
   batch=path.with_name(path.name.replace('-alla-granskningar.json','.json'))
   raw=batch.read_bytes()
   report=json.loads(path.read_text())
   if report.get('batch_sha256')!=hashlib.sha256(raw).hexdigest():continue
   matches=[r for r in json.loads(raw) if r.get('package')==name]
   if (len(matches)<2 or not any(r.get('source_sha256')==source
       and candidate_sha(r)==candidate for r in matches)):continue
   check=next((r for r in reversed(report['rows']) if r['package']==name),{})
   if (check.get('source_sha256'),check.get('candidate_sha256'))==(source,candidate):continue
  except (OSError,ValueError,KeyError,TypeError):
   continue
  with db:
   repaired+=db.execute("UPDATE jobs SET status='qa_pending',retry=0 WHERE package=? "
       "AND source=? AND candidate=? AND status='needs_check'",(name,source,candidate)).rowcount
 return repaired


def qa_row_usable(check,source,candidate):
 return (check.get('all_five_reports_current') is True
         and not check.get('lint_errors') and not check.get('lint_warnings')
         and not check.get('surface_validation_error')
         and check.get('candidate_sha256')==candidate and check.get('source_sha256')==source)


def qa(db,limit):
 rows=[]
 seen=set()
 # Prioritize independently reviewed corrections without skipping the normal
 # five-tool QA. Evidence only affects scheduling, never eligibility.
 pending=[(p,s,c,json.loads(item)) for p,s,c,item in db.execute(
  """SELECT package,source,candidate,item FROM jobs
     WHERE status='qa_pending' AND retry<=?
     ORDER BY CASE WHEN json_valid(evidence)
       AND json_extract(evidence,'$.separate_review_sha256') IS NOT NULL
       AND json_extract(evidence,'$.qa_report_sha256') IS NOT NULL
       THEN 0 ELSE 1 END,rank,package LIMIT ?""",(time.time(),max(1000,limit)))]
 for row in pending:
  if row[0] in seen:continue
  seen.add(row[0]);rows.append(row)
  if len(rows)>=limit:break
 if not rows:return 0
 items=[r[3] for r in rows]
 token=hashlib.sha256(json.dumps(items,sort_keys=True,ensure_ascii=False).encode()).hexdigest()[:20]
 path=SPOOL/('batch-'+token+'.json')
 if not path.exists():write_json(path,items)
 subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],check=True,timeout=900)
 report=json.loads(path.with_name(path.stem+'-alla-granskningar.json').read_text())
 assert report['batch_sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
 checks={r['package']:r for r in report['rows']}
 blocked=blocked_revisions()
 with db:
  for name,source,candidate,item in rows:
   q=checks[name]
   good=qa_row_usable(q,source,candidate)
   if not good and q.get('lint_warnings') and not q.get('lint_errors'):
    from ddtp_replace_ubuntu_reviewed_002 import verified_literal_for_qa
    if verified_literal_for_qa(item,q):
     good=qa_row_usable(dict(q,lint_warnings=[]),source,candidate)
   problem=None
   try:
    # Validate formatting without changing the draft's review status.
    from ddtp_send_parallel import validate
    validate(dict(item,language_checked=True))
   except ValueError as exc:
    good=False
    problem=str(exc)
   if (name,source,candidate) in blocked:
    good=False
    problem='Exact revision held for correction'
   status='model_pending' if good else 'needs_check'
   previous=db.execute("SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=?",
                       (name,source,candidate)).fetchone()
   evidence=json.loads(previous[0] or '{}') if previous else {}
   report_path=path.with_name(path.stem+'-alla-granskningar.json')
   evidence.update(qa_report=str(report_path),
                   qa_report_sha256=hashlib.sha256(report_path.read_bytes()).hexdigest(),
                   qa_warnings=q['lint_warnings'],format_problem=problem)
   db.execute("UPDATE jobs SET status=?,evidence=? WHERE package=? AND source=? AND candidate=? AND status='qa_pending'",
      (status,json.dumps(evidence,ensure_ascii=False),name,source,candidate))
 return len(rows)

def model(db,limit,*,reuse_only=False):
 from ddtp_offline_chunks import chunks
 from ddtp_exact_comparison_reuse import (exact_comparison_index,reuse_exact_comparison,
     prose_comparison_index,reuse_wrapped_comparison)
 index=exact_comparison_index([ROOT/'DDTP-separate-language-reviews.json',
                               ROOT/'DDTP-workbench-semantic-results.jsonl'])
 prose_index=prose_comparison_index(index)
 cached=[]
 pending=[]
 cache_limit=500 if reuse_only else 100
 for row in records(db,'model_pending',10000):
  try:
   if len(chunks(row[3])) != 1:continue
  except ValueError:
   continue
  entry=(reuse_exact_comparison(row[3],index,'offline-signed-cache')
         or reuse_wrapped_comparison(row[3],prose_index,'offline-signed-wrapped-cache'))
  if entry and len(cached)<cache_limit:
   cached.append((row,entry))
  elif not entry and not reuse_only and len(pending)<limit:
   pending.append(row)
  if len(cached)>=cache_limit and (reuse_only or len(pending)>=limit):break
 if not cached and not pending:return 0
 def persist(group):
  with db:
   for (name,source,candidate,item),entry in group:
    assert (entry['package']==name and entry['source_sha256']==source
            and entry['candidate_sha256']==candidate)
    status='local_compared' if entry['status']=='compared' else 'needs_check' if entry['status']=='needs_check' else 'model_pending'
    retry=(time.time()+(60 if 'inference queue busy' in str(entry.get('error','')).lower() else 1800)) if status=='model_pending' else 0
    db.execute("UPDATE jobs SET status=?,evidence=?,retry=? WHERE package=? AND source=? AND candidate=? AND status='model_pending'",
       (status,json.dumps(entry,ensure_ascii=False),retry,name,source,candidate))
 persist(cached)
 print('Reused exact or prose-wrapped comparisons',len(cached),flush=True)
 if not pending:return len(cached)
 from ddtp_model_account_review import comparison_groups
 selected=[(0,('yeager',*row[:3]),row[3]) for row in pending]
 by_key={row[:3]:row for row in pending}
 for group in comparison_groups(selected,max_rows=6):
  group_rows=[by_key[key[1:]] for _,key,_ in group]
  started=time.monotonic()
  fresh=compare_draft_group([(r[3],'offline-signed-cache') for r in group_rows],max_rows=6)
  persist(zip(group_rows,fresh,strict=True))
  print('Compared and saved group',len(group_rows),'in',
        round(time.monotonic()-started,1),'seconds',flush=True)
 return len(cached)+len(pending)

def record_separate_comparison(db, key, result, passed):
 """Preserve newer evidence written while the model comparison was running."""
 raw=db.execute('SELECT evidence,status FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
 if not raw or raw[1]!='assistant_compared':return False
 entry=json.loads(raw[0] or '{}')
 if entry.get('separate_local_comparison'):return False
 entry['separate_local_comparison']=dict(role='malin',model='qwen3-local',
     timestamp=time.time(),segments=result,passed=passed,independent_account_review=False)
 updated=db.execute("""UPDATE jobs SET evidence=?,status=?,retry=0
     WHERE package=? AND source=? AND candidate=? AND status='assistant_compared' AND evidence IS ?""",
     (json.dumps(entry,ensure_ascii=False),'assistant_compared' if passed else 'needs_check',*key,raw[0]))
 return updated.rowcount==1

def separately_check_manual(db, limit=6):
 with (SPOOL/'worker-separate-manual.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return 0
  return _separately_check_manual(db,limit)

def pending_manual_comparisons(db):
 """Scan pending separate passes without completed rows filling a fixed window."""
 return [(p,s,c,json.loads(item)) for p,s,c,item in db.execute("""
   SELECT package,source,candidate,item FROM jobs
   WHERE status='assistant_compared' AND retry<=?
     AND json_valid(evidence)
     AND json_type(evidence,'$.manual_note')='text'
     AND json_type(evidence,'$.separate_local_comparison') IS NULL
   ORDER BY rank,package
 """,(time.time(),))]

def waiting_for_separate_pass(entry):
 return bool((entry.get('local_comparison_report_sha256') or entry.get('manual_note'))
             and not comparison_metadata(entry)['second_pass_checked'])


def _separately_check_manual(db, limit=6):
 """Run bounded, grouped Malin-role comparisons. Results remain advisory."""
 from ddtp_model_account_review import (comparison_groups, compare_group_resilient,
                                       segments, unsupported_script)
 selected=[]
 for name,source,candidate,item in pending_manual_comparisons(db):
  if len(selected)>=limit:break
  key=(name,source,candidate)
  raw=db.execute('SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
  entry=json.loads(raw[0] or '{}')
  if not entry.get('manual_note') or entry.get('separate_local_comparison'):continue
  if (source_held(item) or requires_scope_review(item['original_short'],item['original_long'])
      or RISK.search(item['original_short']+' '+item['original_long'])):continue
  if sha(item['original_short'],item['original_long'])!=source or candidate_sha(item)!=candidate:
   raise ValueError('Comparison identity mismatch: '+name)
  selected.append((0,('malin',*key),item))
 checked=0
 for group in comparison_groups(selected,max_rows=3):
  try:
   results,errors=compare_group_resilient(group)
  except (OSError,ValueError,KeyError,TypeError) as exc:
   if 'inference queue busy' in str(exc).lower():
    with db:
     for _,identity,_ in selected:
      db.execute("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status='assistant_compared'",
                 (time.time()+60,*identity[1:]))
    print('Separate local comparison deferred: model slot busy',flush=True)
    return checked
   results={}
   errors={key:str(exc)[:300] for _,key,_ in group}
  with db:
   for _,identity,item in group:
    key=identity[1:]
    if identity in errors or identity not in results:
     delay=60 if 'inference queue busy' in str(errors.get(identity,'')).lower() else 900
     db.execute("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status='assistant_compared'",
                (time.time()+delay,*key))
     print(key[0],'separate comparison deferred',flush=True)
     continue
    result=results[identity]
    pairs=segments(item)
    passed=(bool(pairs) and len(result)==len(pairs)
            and all(r.get('index')==i and r.get('verdict')=='equivalent'
                    and isinstance(r.get('reason'),str) and r['reason'].strip()
                    and not unsupported_script(r['reason'],*pairs[i])
                    for i,r in enumerate(result)))
    if not record_separate_comparison(db,key,result,passed):continue
    print(key[0],'separate local comparison','passed' if passed else 'needs_check',flush=True)
    checked+=1
 return checked


def model_long(db):
 from ddtp_offline_chunks import chunks,step,defer_chunk_error
 from ddtp_model_http import transient_model_error
 for row in records(db,'model_pending',10000):
  try:
   if len(chunks(row[3])) <= 1:continue
  except ValueError:
   pass
  try:
   result=step(db,row)
  except (ValueError,OSError) as exc:
   return defer_chunk_error(db,row,exc)
  except Exception as exc:
   if transient_model_error(exc):return defer_chunk_error(db,row,exc)
   raise
  if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='comparison_failures'").fetchone():
   with db:db.execute('DELETE FROM comparison_failures WHERE package=? AND source=? AND candidate=?',row[:3])
  return result
 return 'no long descriptions'

def reconcile_staging(db,after_stage=False):
 """Recover a locally staged transaction only from matching QA and comparison evidence."""
 rows=records(db,'staging',1000)
 if not rows:return
 batches={}
 for path in archive_batches(ROOT):
  for r in json.loads(path.read_text()):
   batches[(r['package'],r.get('source_sha256'),candidate_sha(r))]=(path,r)
 with (ROOT/'.ddtp-independent-evidence.lock').open('a') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX)
  evidence=json.loads(EVIDENCE.read_text())
  changed=False
  for name,source,candidate,item in rows:
   key=(name,source,candidate)
   found=batches.get(key)
   status='needs_check' if after_stage else 'local_compared'
   if found:
    path,row=found
    qa_path=path.with_name(path.stem+'-alla-granskningar.json')
    record=db.execute('SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=?',key).fetchone()
    comparison=json.loads(record[0])
    try:
     qa_report=json.loads(qa_path.read_text())
     q=next(q for q in qa_report['rows'] if q['package']==name)
     valid=(qa_report['batch_sha256']==hashlib.sha256(path.read_bytes()).hexdigest()
       and q['candidate_sha256']==candidate and q['all_five_reports_current']
       and not q['lint_errors'] and
       (bool(comparison.get('manual_note')) or comparison_metadata(comparison)['second_pass_checked']))
    except (OSError,ValueError,KeyError,StopIteration):
     valid=False
    if valid:
     matches=[e for e in evidence if (e.get('package'),e.get('source_sha256'),e.get('candidate_sha256'))==key]
     if not matches:
      if any(e.get('package')==name for e in evidence):
       status='needs_check'
      else:
       evidence.append(dict(batch=path.name,package=name,source_sha256=source,
        candidate_sha256=candidate,review_method=('local_assistant_source_comparison'
         if comparison.get('manual_note') else 'local_model_separate_source_comparisons'),
        review_note=(comparison.get('manual_note') or
         'Two local model comparisons. Independent approval unverified.'),
        compared_at=comparison['compared_at']))
       changed=True
       status='staged'
     else:status='staged'
    else:status='needs_check'
   with db:db.execute('UPDATE jobs SET status=?,retry=0 WHERE package=? AND source=? AND candidate=?',
                      (status,name,source,candidate))
  if changed:write_json(EVIDENCE,evidence)

def promotion_order(rows,limit,available=(),matched=()):
 """Prefer recently identified live pages, while reserving discovery slots."""
 ranked=sorted(rows,key=lambda row:(row[3]['popcon_rank'],row[0]))
 available=set(available)
 matched=set(matched)
 exact=[r for r in ranked if (r[0],r[1],r[2]) in matched]
 known=[r for r in ranked if r[0] in available or r[3].get('description_id')]
 unknown=[r for r in ranked if r[0] not in available and not r[3].get('description_id')]
 selected=[]
 seen=set()
 for row in exact:
  if len(selected)>=limit:break
  if row[0] not in seen:selected.append(row);seen.add(row[0])
 while len(selected)<limit and (known or unknown):
  for queue in (known,known,unknown):
   while queue and queue[0][0] in seen:queue.pop(0)
   if len(selected)>=limit:break
   if queue:
    row=queue.pop(0);selected.append(row);seen.add(row[0])
 return selected


def cached_promotion_pages(path,now=None):
 """Read recent live page results without making network requests."""
 from ddtp_offline_live_lookup import TTL
 from contextlib import closing
 now=time.time() if now is None else now
 if not path.exists():return {}
 try:
  with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as db:
   return {name:(json.loads(ids),stamp) for name,ids,stamp in
           db.execute('SELECT package,ids,fetched FROM package_pages WHERE fetched>? AND fetched<=?',
                      (now-TTL,now))}
 except (sqlite3.Error,ValueError,TypeError):
  return {}


def cached_exact_promotion_rows(rows,pages,path,now=None):
 """Identify source-matched, unpublished cached pages for live revalidation."""
 from contextlib import closing
 from ddtp_offline_live_lookup import TTL
 from ddtp_send_parallel import normalized
 now=time.time() if now is None else now
 if not path.exists():return set()
 try:
  with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro',uri=True)) as db:
   descriptions={str(i):json.loads(raw) for i,raw in db.execute(
       'SELECT id,parsed FROM description_pages WHERE fetched>? AND fetched<=?',(now-TTL,now))}
 except (sqlite3.Error,ValueError,TypeError):
  return set()
 matches=set()
 for name,source,candidate,item in rows:
  if not item.get('original_short') or not item.get('original_long'):continue
  ids=pages.get(name,([],0))[0]
  if item.get('description_id'):ids=[i for i in ids if str(i)==str(item['description_id'])]
  target=(normalized(item['original_short']),normalized(item['original_long']))
  for desc_id in ids:
   parsed=descriptions.get(str(desc_id))
   if parsed and tuple(parsed[:2])==target and not parsed[2]:
    matches.add((name,source,candidate));break
 return matches


def defer_empty_promotion_pages(db,rows,pages,now=None):
 """A fresh empty listing cannot yield a description ID. Retry after expiry."""
 from ddtp_offline_live_lookup import TTL
 now=time.time() if now is None else now
 deferred=[]
 remaining=[]
 for row in rows:
  name,source,candidate,item=row
  page=pages.get(name)
  if page and (not page[0] or
       (item.get('description_id') and str(item['description_id']) not in page[0])):
   deferred.append((max(now+60,page[1]+TTL),name,source,candidate))
  else:remaining.append(row)
 if deferred:
  with db:
   db.executemany("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",deferred)
 return remaining


def exclude_pending_promotions(db,rows,pending,now=None):
 """Keep remotely pending packages from consuming promotion slots."""
 now=time.time() if now is None else now
 deferred=[(name,source,candidate) for name,source,candidate,_ in rows if name in pending]
 if deferred:
  with db:
   db.executemany("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                  [(now+3600,*key) for key in deferred])
 return [row for row in rows if row[0] not in pending]

def record_existing_translation(db, key, entry, description_id, status):
 """Stop re-probing a live translation that requires separate reconciliation."""
 if status not in ('already_published','needs_check'):
  raise ValueError('Unknown existing translation status')
 state='signed_present' if status=='already_published' else 'manual_required'
 updated=dict(entry,existing_translation_check=dict(
     description_id=description_id,result=status,checked_at=time.time(),
     reason=('Exact candidate found in signed Swedish index' if status=='already_published'
             else 'Live Swedish exists; candidate differs from signed text or is unverified. Separate correction review required.')))
 with db:
  db.execute("UPDATE jobs SET evidence=?,status=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
             (json.dumps(updated,ensure_ascii=False),state,*key))

def promote(db,limit):
 # No writes to DDTSS here. The normal owner worker handles submission after staging.
 reconcile_staging(db)
 from ddtp_queue_correct_worker import dc
 from ddtp_send_parallel import validate,DescriptionUnavailable
 from ddtp_offline_live_lookup import (lookup as verify_offline_description,
                                      LookupDeferred, existing_translation_status)
 client=dc.DDTSSClient('sv')
 try:
  pending={r['package'] for r in client.get_package_statuses()['pending_review']}
 except Exception as exc:
  print('DDTSS unavailable; local queue retained:',type(exc).__name__,flush=True)
  return 0
 # Filter eligibility before applying the promotion limit. A fixed scan
 # window can otherwise permanently hide later, ready revisions.
 rows=records(db,'local_compared',-1)+records(db,'assistant_compared',-1)
 # Pending DDTSS entries cannot be promoted. Defer them before applying
 # the per-run limit so other packages can use the available slots.
 rows=exclude_pending_promotions(db,rows,pending)
 existing={}
 for path in archive_batches(ROOT):
  for row in json.loads(path.read_text()):
   existing.setdefault(row['package'],set()).add(row.get('source_sha256'))
 # An archived package with a different source cannot pass the unchanged
 # replacement gate until its latest predecessor has a verified save receipt.
 # Delay those exact revisions before any paced DDTP page requests. Revisit
 # hourly so a newly saved predecessor can unlock the normal live lookup.
 from ddtp_promotion_preflight import defer_unreceipted,latest_receipts
 from ddtp_changed_source_recovery import JOURNAL as SUBMISSION_JOURNAL
 rows,deferred=defer_unreceipted(db,rows,existing,latest_receipts(SUBMISSION_JOURNAL))
 if deferred:print('Archived changed sources awaiting verified receipt',deferred,flush=True)
 accepted=[]
 # Bound remote work per invocation. Prefer known description IDs while
 # reserving slots for discovery, so unavailable packages cannot monopolize
 # the worker and the timer can resume the remaining backlog.
 eligible=[]
 for row in rows:
  name,source,candidate,item=row
  original=item.get('original_short','')+' '+item.get('original_long','')
  if (requires_scope_review(item.get('original_short'),item.get('original_long'))
      or RISK.search(original) or source_held(item)):
   with db:db.execute("UPDATE jobs SET status='needs_check' WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                      (name,source,candidate))
   continue
  evidence=db.execute('SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=?',
                      (name,source,candidate)).fetchone()
  entry=json.loads(evidence[0] or '{}') if evidence else {}
  if waiting_for_separate_pass(entry):
   continue  # Ineligible drafts must not consume live promotion slots.
  eligible.append(row)
 from ddtp_offline_live_lookup import CACHE
 pages=cached_promotion_pages(CACHE)
 eligible=defer_empty_promotion_pages(db,eligible,pages)
 available={name for name,(ids,_) in pages.items() if ids}
 matches=cached_exact_promotion_rows(eligible,pages,CACHE)
 rows=promotion_order(eligible,limit,available,matches)
 for name,source,candidate,item in rows:
  evidence=db.execute('SELECT evidence FROM jobs WHERE package=? AND source=? AND candidate=?',
                      (name,source,candidate)).fetchone()
  if not evidence or not evidence[0]:continue
  entry=json.loads(evidence[0])
  if entry.get('local_comparison_report_sha256') and not comparison_metadata(entry)['second_pass_checked']:
   continue  # Imported local comparison still needs the separate source pass.
  if not entry.get('manual_note') and not comparison_metadata(entry)['second_pass_checked']:
   with db:db.execute("UPDATE jobs SET status='needs_check' WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                      (name,source,candidate))
   continue
  if source in existing.get(name,set()):
   with db:db.execute("UPDATE jobs SET status='existing_stage' WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                      (name,source,candidate))
   continue
  if name in pending:
   with db:db.execute("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                      (time.time()+3600,name,source,candidate))
   continue
  try:
   desc,published=verify_offline_description(item,delay=8,max_ids=3)
   if published:
    status=existing_translation_status(item)
    record_existing_translation(db,(name,source,candidate),entry,desc,status)
    continue
   else:
    item.update(description_id=desc,live_source_checked=True,language_checked=True,
                second_pass_checked=comparison_metadata(entry)['second_pass_checked'],review_stage='yeager_local')
    try:
     validate(item)
    except ValueError as exc:
     held=dict(entry,validation_failure=str(exc)[:300])
     with db:db.execute("UPDATE jobs SET status='needs_check',evidence=?,retry=0 WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                        (json.dumps(held,ensure_ascii=False),name,source,candidate))
     print(name,'local validation held:',str(exc)[:200],flush=True)
     continue
    if source_held(item) or revision_blocked(item,blocked_revisions()):
     with db:db.execute("UPDATE jobs SET status='needs_check' WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                        (name,source,candidate))
     continue
    if name in existing:
     from ddtp_changed_source_recovery import conflicting_receipt
     conflict=conflicting_receipt(name,desc)
     if conflict:
      # A fetch refusal is not proof of a saved translation. Keep the
      # comparison and defer this exact ID rather than retrying it hourly.
      held=dict(entry,promotion_hold=dict(reason='prior_fetch_conflict',
                description_id=desc,receipt_timestamp=conflict.get('timestamp'),
                receipt_candidate_sha256=conflict.get('candidate_sha256')))
      with db:db.execute("UPDATE jobs SET evidence=?,retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                         (json.dumps(held,ensure_ascii=False),time.time()+86400,name,source,candidate))
      print(name,'prior fetch conflict; retained locally',flush=True)
      continue
     from ddtp_changed_source_recovery import replacement_for
     replacement=replacement_for(item)
     if not replacement:
      # The previous revision may still be awaiting a verified save.
      with db:db.execute("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                         (time.time()+3600,name,source,candidate))
      continue
     entry=dict(entry,changed_source_replacement=replacement)
    status='staging'
   with db:
    claimed=db.execute("UPDATE jobs SET status=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                       (status,name,source,candidate)).rowcount
   if claimed and status=='staging':
    accepted.append((item,entry))
    # Commit a small batch promptly instead of waiting for every slow live lookup.
    if len(accepted)>=min(3,limit):break
  except Exception as exc:
   print(name,'live check deferred',type(exc).__name__,flush=True)
   # A missing DDTP description generally persists across many polling
   # intervals. Leave room for other packages while retaining a retry.
   delay=(21600 if isinstance(exc,DescriptionUnavailable) else
          900 if isinstance(exc,LookupDeferred) else 1800)
   with db:db.execute("UPDATE jobs SET retry=? WHERE package=? AND source=? AND candidate=? AND status IN ('local_compared','assistant_compared')",
                      (time.time()+delay,name,source,candidate))
 if accepted:
  try:
   stage(accepted)
  finally:
   reconcile_staging(db,after_stage=True)
 return len(accepted)

def main():
 ap=argparse.ArgumentParser(description=__doc__)
 ap.add_argument('--mode',choices=['prepare','qa','prepare-qa','model','compared','reuse','long','promote','all'],default='all')
 args=ap.parse_args()
 SPOOL.mkdir(exist_ok=True)
 with (SPOOL/('worker-'+args.mode+'.lock')).open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  db=connect()
  if args.mode!='reuse':
   from ddtp_current_description_index import package_index
   current=package_index(download=True)
   print('Historical local revisions retired',retire_noncurrent(db,current),flush=True)
   print('Staged source aliases retired',retire_staged_source_aliases(db,current),flush=True)
  if args.mode in ('prepare','prepare-qa','all'):print('Prepared',prepare(db,500),flush=True)
  if args.mode in ('qa','prepare-qa','all'):
   print('Recovered duplicate QA rows',recover_duplicate_qa(db),flush=True)
   print('QA',qa(db,200),flush=True)
   # Bound separate reviews can advance without waiting for a long model run.
   from ddtp_import_compared_drafts import import_compared
   print('Imported bound local comparisons',import_compared(db,current,only_bound=True),flush=True)
  if args.mode in ('model','compared','all'):
   from ddtp_import_compared_drafts import import_compared
   from ddtp_import_agent_reviews import import_agent_reviews
   print('Imported bound local comparisons',import_compared(db,current),flush=True)
   print('Imported separate local agent findings',import_agent_reviews(db),flush=True)
   print('Separate local checks',separately_check_manual(db),flush=True)
  if args.mode in ('model','all'):
   print('Compared',model(db,6),flush=True)
  if args.mode == 'reuse':
   print('Reused comparisons',model(db,0,reuse_only=True),flush=True)
  if args.mode in ('long','all'):print('Long review',model_long(db),flush=True)
  if args.mode in ('promote','all'):print('Staged',promote(db,10),flush=True)
  print(dict(db.execute('SELECT status,count(*) FROM jobs GROUP BY status')),flush=True)
if __name__=='__main__':main()
