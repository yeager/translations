#!/usr/bin/env python3
"""Recover live DDTP aliases for locally compared, identical signed descriptions."""
import argparse,fcntl,hashlib,json,subprocess,sys,time
from collections import defaultdict
from pathlib import Path
from ddtp_offline_review import ROOT,SPOOL,connect,sha,candidate_sha
from ddtp_build_debian_fallback import INDEX,descriptions,verify_indexes
from ddtp_alias_workbench import alias_order,record_check,recent_unavailable
from ddtp_send_parallel import verify_description,DescriptionUnavailable

def run(limit=4,plan=False):
 with (ROOT/'.ddtp-offline-alias.lock').open('a') as lock:
  try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return
  verify_indexes()
  db=connect()
  rows=db.execute("select package,source,candidate,rank,release,item,evidence,status from jobs where status in ('assistant_compared','local_compared') order by rank,package").fetchall()
  wanted={json.loads(r[5]).get('description_md5') for r in rows}
  wanted.discard(None)
  aliases=defaultdict(list)
  for file in ('Translation-en.xz','Translation-contrib-en.xz'):
   for md,name,lines in descriptions(INDEX/file):
    if md not in wanted or not lines or not lines[0].startswith('Description-en: '):continue
    short=lines[0].split(': ',1)[1];long='\n'.join(lines[1:])
    if hashlib.md5((short+'\n'+long+'\n').encode()).hexdigest()==md:
     aliases[md].append((name,short,long))
  unavailable=recent_unavailable(time.time())
  existing={r[0] for r in db.execute('select distinct package from jobs')}
  attempts=0
  for name,source,candidate,rank,release,raw,evidence,status in rows:
   item=json.loads(raw);md=item.get('description_md5')
   if sha(item['original_short'],item['original_long'])!=source or candidate_sha(item)!=candidate:continue
   for alias,short,long in sorted(aliases.get(md,[]),key=alias_order):
    if alias==name or alias in existing or (md,alias) in unavailable:continue
    if sha(short,long)!=source:continue
    if plan:
     print(name,'->',alias,flush=True);attempts+=1
     if attempts>=limit:return
     continue
    time.sleep(8)
    attempts+=1
    try:
     proposed=dict(item,package=alias,description_id=None)
     desc,published=verify_description(proposed,with_publication=True,delay=8)
    except DescriptionUnavailable:
     record_check(md,alias,'unavailable')
     if attempts>=limit:return
     continue
    except (OSError,ValueError,RuntimeError) as exc:
     print(alias,'deferred',type(exc).__name__,flush=True)
     if attempts>=limit:return
     continue
    record_check(md,alias,'verified')
    if published:
     with db:
      db.execute("update jobs set status='already_published',evidence=? where package=? and source=? and candidate=? and status=?",
        (json.dumps(dict(status='published_on_shared_description',alias=alias,description_id=desc,
                         checked_at=time.time())),name,source,candidate,status))
     print(alias,'already published',flush=True)
     if attempts>=limit:return
     break
    proposed.update(description_id=desc,live_source_checked=True,source_shared_with=name)
    # Re-run the five tools because report identity includes the package name.
    token=hashlib.sha256((alias+source+candidate).encode()).hexdigest()[:20]
    path=SPOOL/('alias-'+token+'.json')
    if not path.exists():path.write_text(json.dumps([proposed],ensure_ascii=False,indent=2)+'\n')
    subprocess.run([sys.executable,str(ROOT/'ddtp_alla_granskningar.py'),str(path)],check=True,timeout=900)
    report=json.loads(path.with_name(path.stem+'-alla-granskningar.json').read_text())
    q=report['rows'][0]
    if (report['batch_sha256']!=hashlib.sha256(path.read_bytes()).hexdigest()
        or q['package']!=alias or q['source_sha256']!=source or q['candidate_sha256']!=candidate
        or not q['all_five_reports_current'] or q['lint_errors']):
     print(alias,'QA held',flush=True);continue
    e=json.loads(evidence)
    e.update(package=alias,item=proposed,source_shared_with=name,alias_qa_report=str(path.with_name(path.stem+'-alla-granskningar.json')))
    with db:
     current=db.execute('select status from jobs where package=? and source=? and candidate=?',
                        (name,source,candidate)).fetchone()
     if not current or current[0]!=status:continue
     inserted=db.execute('insert or ignore into jobs(package,source,candidate,rank,release,item,status,evidence) values(?,?,?,?,?,?,?,?)',
      (alias,source,candidate,rank,release,json.dumps(proposed,ensure_ascii=False),status,json.dumps(e,ensure_ascii=False))).rowcount
     if not inserted:continue
     db.execute("update jobs set status='superseded' where package=? and source=? and candidate=? and status=?",
                (name,source,candidate,status))
    existing.add(alias)
    print(name,'recovered through',alias,'description',desc,flush=True)
    if attempts>=limit:return
    break
  print('Alias probes',attempts,flush=True)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--limit',type=int,default=4);p.add_argument('--plan',action='store_true')
 a=p.parse_args()
 if not 1<=a.limit<=10:p.error('limit must be 1..10')
 run(a.limit,a.plan)
