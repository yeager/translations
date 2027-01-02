#!/usr/bin/env python3
"""Local DDTP health monitor. No DDTP writes or automatic retries of submissions."""
import argparse
import collections
from contextlib import closing
import fcntl
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import time
import urllib.request
from datetime import datetime
from ddtp_deadline import coverage_trend

ROOT=Path(__file__).resolve().parent
REPORT=ROOT/'DDTP-watchdog-status.json'
STATE=ROOT/'.ddtp-watchdog-state.json'
DAEMONS=('ddtp-autonomous-intake','ddtp-preflight-worker',
         'ddtp-live-queue-audit','ddtp-live-queue-qa',
         'ddtp-dashboard')
# These scripts exit successfully after exhausting their finite batch ranges.
FINITE_JOBS=('ddtp-archive-autonomous','ddtp-draft-pipeline','ddtp-fallback-pipeline')
# These processes prepare local data or serve the dashboard. Never restart writers.
RESTARTABLE={'ddtp-dashboard'}
# These oneshots only compare or read back locally. Never include submitters,
# account reviewers, publishers or services with remote write access here.
LOCAL_RECOVERABLE={'ddtp-workbench-semantic', 'ddtp-live-semantic-review',
                   'ddtp-live-semantic-readback', 'ddtp-signed-semantic'}

def recovery_due(stem, attempts, now):
    history=[t for t in attempts.get(stem,[]) if isinstance(t,(int,float)) and 0<=now-t<3600]
    return history, len(history)<3 and (not history or now-max(history)>=900)

def recover_local_failure(stem, props, attempts, now, enabled, run=None):
    if run is None:run=command
    if (not enabled or stem not in LOCAL_RECOVERABLE
            or props.get('ActiveState')!='failed'):
        return None
    history,due=recovery_due(stem,attempts,now)
    if not due:return None
    history.append(now)
    attempts[stem]=history
    try:
        # Queue a start without blocking the watchdog on local inference.
        run('systemctl','--user','start','--no-block',stem+'.service')
        return 'queued'
    except (subprocess.SubprocessError,OSError):
        return 'start_failed'

WRITE_WORKERS=('ddtp-archive-submit-worker',)
# Automatic account votes cannot stand in for independent proofreading.
PAUSED_REVIEW_WORKERS=('ddtp-live-unchanged-review', 'ddtp-separate-malin-review',
                       'ddtp-additional-review-axel', 'ddtp-additional-review-alma',
                       'ddtp-review-dispatch', 'ddtp-existing-review-dispatch')
PROGRESS_FILES={
 'ddtp-archive-submit-worker':'DDTP-archive-yeager-submissions.jsonl',
 'ddtp-separate-malin-review':'DDTP-separate-malin-reviews.jsonl',
 'ddtp-additional-review-axel':'DDTP-additional-reviews.jsonl',
 'ddtp-additional-review-alma':'DDTP-additional-reviews.jsonl',
 'ddtp-archive-publication-check':'DDTP-archive-publication-checks.jsonl',
 'ddtp-archive-backtranslation-audit':'DDTP-archive-backtranslation-qa.jsonl',
 'ddtp-model-account-review':'DDTP-model-account-review-results.jsonl',
}

def command(*args,timeout=8):
    return subprocess.run(args,capture_output=True,text=True,timeout=timeout,check=True).stdout

def timer_search_paths():
    """Find user unit paths without asking the manager to enumerate unit files."""
    home=Path.home()
    config=Path(os.environ.get('XDG_CONFIG_HOME',home/'.config'))
    runtime=Path(os.environ.get('XDG_RUNTIME_DIR',f'/run/user/{os.getuid()}'))
    data=Path(os.environ.get('XDG_DATA_HOME',home/'.local/share'))
    paths=[config/'systemd/user',runtime/'systemd/user',data/'systemd/user',
           Path('/etc/systemd/user'),Path('/usr/local/lib/systemd/user'),
           Path('/usr/lib/systemd/user')]
    try:
        paths.extend(Path(p) for p in command('systemd-analyze','--user','unit-paths',
                                             timeout=5).splitlines() if p.startswith('/'))
    except (subprocess.SubprocessError,OSError):
        pass
    return list(dict.fromkeys(paths))

def enabled_timer_names(paths=None):
    """Discover enabled timers through the user's target dependency links."""
    found=set()
    for base in timer_search_paths() if paths is None else paths:
        try:
            for entry in base.iterdir():
                if not entry.name.endswith(('.wants','.requires','.upholds')) or not entry.is_dir():
                    continue
                for link in entry.glob('ddtp-*.timer'):
                    if link.is_symlink() or link.is_file():
                        found.add(link.name)
        except (OSError,PermissionError):
            continue
    return sorted(found-{'ddtp-watchdog.timer'})

def unit_properties(names,run=command):
    """Bound each manager query and retain results from successful chunks."""
    result={}
    failed=[]
    names=sorted(set(names))
    for offset in range(0,len(names),40):
        chunk=names[offset:offset+40]
        try:
            text=run('systemctl','--user','show',*chunk,'-p',
                     'Id,LoadState,ActiveState,SubState,Result,MainPID,LastTriggerUSec',
                     timeout=8)
            result.update(properties(text))
        except (subprocess.SubprocessError,OSError):
            failed.extend(chunk)
    return result,failed

def atomic(path,obj):
    tmp=path.with_name(path.name+'.tmp')
    tmp.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
    os.replace(tmp,path)

def read_json(path,default=None):
    try:return json.loads(path.read_text())
    except (OSError,ValueError):return default

def daemon_activity(stem,now):
    """Use the intake heartbeat and HTTP responsiveness for quiet daemons."""
    heartbeat_paths={
        'ddtp-autonomous-intake':'.ddtp-autonomous-review/runtime.json',
        'ddtp-live-correction-review-intake':'.ddtp-live-review-malin/runtime.json',
    }
    if stem in heartbeat_paths:
        heartbeat=read_json(ROOT/heartbeat_paths[stem],{}) or {}
        stamp=heartbeat.get('timestamp')
        return (stamp if isinstance(stamp,(int,float)) else None,
                heartbeat.get('phase','unknown'))
    if stem=='ddtp-dashboard':
        try:
            with urllib.request.urlopen('http://127.0.0.1:8766/',timeout=4) as response:
                if response.status==200:return now,'HTTP svarar'
        except (OSError,ValueError):
            pass
        return None,'HTTP svarar inte'
    return None,None

def properties(text):
    result={}
    for block in text.strip().split('\n\n'):
        values=dict(line.split('=',1) for line in block.splitlines() if '=' in line)
        if values.get('Id'):result[values['Id']]=values
    return result

def unit_health(name,props,daemon=False):
    if not props or props.get('LoadState')=='not-found':
        return 'error','Enheten saknas'
    state=props.get('ActiveState')
    if state=='failed' or props.get('Result') not in (None,'success'):
        return 'error','Tjänsten rapporterar fel'
    if daemon and (state!='active' or props.get('SubState')!='running'
                   or props.get('MainPID','0')=='0'):
        return 'error','Långkörande tjänst är inte igång'
    if name.endswith('.timer') and state!='active':
        return 'error','Timer är inte aktiv'
    return 'ok',('Arbetar' if state in ('active','activating') and not name.endswith('.timer')
                 else 'Väntar' if name.endswith('.timer') else 'Vilar')

def schedule(config,coverage,now):
    if not coverage or not isinstance(coverage.get('total'),int) or not isinstance(coverage.get('published'),int):
        return {'state':'unknown'}
    total,published=coverage['total'],coverage['published']
    start,end=config['start_at'],config['deadline_at']
    if not 0<=published<=total or end<=start:return {'state':'unknown'}
    planned=config['baseline_published']+max(0,min(1,(now-start)/(end-start)))*(config['baseline_total']-config['baseline_published'])
    remaining=max(0,total-published)
    seconds=max(0,end-now)
    checked=coverage.get('checked_at')
    stale=not isinstance(checked,(float,int)) or now-checked>36*3600
    return dict(state='stale' if stale else 'overdue' if seconds==0 and remaining else
                'behind' if published<int(planned) else 'on_track',
                published=published,total=total,planned=int(planned),gap=published-int(planned),
                required_per_day=round(remaining*86400/seconds,1) if seconds else None,
                checked_at=checked,release_timestamp=coverage.get('release_timestamp'),deadline_at=end)

def recent_failure(stamp,now):
    if not stamp or stamp=='n/a':return True
    try:
        # systemd's local timestamp includes a timezone abbreviation.
        value=datetime.strptime(stamp.rsplit(' ',1)[0],'%a %Y-%m-%d %H:%M:%S').timestamp()
        return 0<=now-value<86400
    except ValueError:return True

def publication_rate(now):
    path=ROOT/'DDTP-archive-publication-checks.jsonl'
    latest={}
    if path.exists():
        with path.open() as f:
            for line in f:
                try:
                    row=json.loads(line)
                    if row.get('status')!='verified' or row.get('submitted') is not True:continue
                    stamp=datetime.fromisoformat(row['timestamp_utc']).timestamp()
                    key=(row['package'],row.get('description_id'),row.get('candidate_sha256'))
                    latest[key]=min(stamp,latest.get(key,stamp))
                except (ValueError,KeyError,TypeError):continue
    return {'verified_last_hour':sum(now-3600<=t<=now for t in latest.values()),
            'verified_last_day':sum(now-86400<=t<=now for t in latest.values()),
            'scope':'lokalt verifierade arkivrevisioner'}

def last_journal_activity(unit):
    try:
        data=command('journalctl','--user','-u',unit,'-n','1','-o','json','--no-pager',timeout=3)
        return int(json.loads(data.strip())['__REALTIME_TIMESTAMP'])/1000000 if data.strip() else None
    except (subprocess.SubprocessError,OSError,ValueError,KeyError,TypeError):return None

def queue_summary():
    path=ROOT/'ddtp_dashboard.sqlite3'
    with sqlite3.connect(path.as_uri()+'?mode=ro',uri=True,timeout=5) as db:
        rows=db.execute('SELECT stage,state,count(*) FROM jobs GROUP BY stage,state').fetchall()
        expired=db.execute("SELECT count(*) FROM jobs WHERE state='leased' AND lease_until<?",(time.time(),)).fetchone()[0]
        activity=db.execute("SELECT stage,max(updated_at) FROM jobs WHERE state='done' GROUP BY stage").fetchall()
        oldest=db.execute("SELECT stage,min(updated_at) FROM jobs WHERE state='queued' GROUP BY stage").fetchall()
    return {'stages':{s:{state:n for st,state,n in rows if st==s} for s,_,_ in rows},
            'expired_leases':expired,'last_done_at':dict(activity),'oldest_queued_at':dict(oldest)}

def queue_stalls(queues,previous,now,threshold=3600):
    """Track observable completed work, with a grace period for new queues."""
    alerts=[]
    state={}
    for stage,counts in queues.get('stages',{}).items():
        pending=counts.get('queued',0)+counts.get('leased',0)
        if not pending:continue
        signature=[counts.get('done',0),queues.get('last_done_at',{}).get(stage)]
        old=previous.get(stage,{})
        since=old.get('since',now) if old.get('signature')==signature else now
        state[stage]={'signature':signature,'since':since}
        if now-since>=threshold:
            alerts.append((stage,pending,now-since))
    return alerts,state

def model_queue_health(previous, now, path=None):
    """Observe the inference queue without changing tickets or interrupting reviews."""
    path = path or ROOT/'.ddtp-model-inference.lock.queue.sqlite3'
    try:
        with closing(sqlite3.connect(path.resolve().as_uri()+'?mode=ro', uri=True, timeout=1)) as db:
            rows = db.execute('SELECT token,background,granted FROM tickets ORDER BY seq').fetchall()
    except (OSError, sqlite3.Error):
        return {'state':'unavailable'}, {}
    active = next((token for token, _, granted in rows if granted), None)
    since = previous.get('since', now) if active and active == previous.get('token') else now
    seconds = max(0, now-since) if active else 0
    report = dict(state='long_grant' if seconds >= 900 else 'ok',
                  waiting_foreground=sum(not b and not g for _,b,g in rows),
                  waiting_background=sum(bool(b) and not g for _,b,g in rows),
                  active=bool(active), observed_grant_seconds=int(seconds))
    return report, dict(token=active, since=since)

def signed_pace(coverage):
    path=ROOT/'DDTP-signed-coverage-history.jsonl'
    try:
        rows=[json.loads(line) for line in path.read_text().splitlines()] if path.exists() else []
        return coverage_trend(coverage,rows)
    except (OSError,ValueError,TypeError):
        return None

def inspect(recover=False):
    now=time.time()
    old=read_json(STATE,{}) or {}
    alerts=[]
    def alert(code,level,message):
        alerts.append(dict(code=code,level=level,message=message))
    timers=enabled_timer_names()
    services=[x+'.service' for x in DAEMONS+FINITE_JOBS+WRITE_WORKERS+tuple(sorted(LOCAL_RECOVERABLE))]
    timerservices=[x.removesuffix('.timer')+'.service' for x in timers]
    names=sorted(set(services+timers+timerservices))
    props,unavailable=unit_properties(names)
    if unavailable:
        alert('unit_query','warning',f'Enhetsstatus kunde inte läsas för {len(unavailable)} enheter')
    services_out=[]
    historical_failures=[]
    seen_failures=dict(old.get('seen_failures',{}))
    seen_failures_before=set(seen_failures)
    alerted_failures=set(old.get('alerted_failures',[]))
    attempts=old.get('restart_attempts',{})
    for name in names:
        if name in unavailable:
            services_out.append(dict(unit=name,level='warning',detail='Statusfrågan misslyckades',
                                     state='unknown',pid=0))
            continue
        p=props.get(name,{})
        level,detail=unit_health(name,p,name.removesuffix('.service') in DAEMONS)
        if level=='error':
            alert('unit:'+name,'error',name+' · '+detail)
            stem=name.removesuffix('.service')
            recovery=recover_local_failure(stem,p,attempts,now,recover)
            if recovery:
                print('LOCAL RECOVERY',stem,recovery,flush=True)
            if recover and stem in RESTARTABLE and p.get('ActiveState')=='failed':
                history=[t for t in attempts.get(stem,[]) if now-t<3600]
                if len(history)<3:
                    # Only explicitly read-only failed services are eligible.
                    history.append(now);attempts[stem]=history
                    try:command('systemctl','--user','restart',name)
                    except (subprocess.SubprocessError,OSError):pass
        stem=name.removesuffix('.service')
        item=dict(unit=name,level=level,detail=detail,state=p.get('ActiveState','unknown'),
                  pid=int(p.get('MainPID') or 0))
        file=PROGRESS_FILES.get(stem)
        if file:
            path=ROOT/file
            stamp=path.stat().st_mtime if path.exists() else None
            item['journal_updated_at']=stamp
            # A running oneshot can legitimately be idle. Report possible stalls
            # only after the same journal has been unchanged over two polls.
            previous=old.get('journals',{}).get(stem,{})
            unchanged_since=previous.get('since',now) if previous.get('mtime')==stamp else now
            item['unchanged_since']=unchanged_since
            if (item['pid'] and p.get('ActiveState')=='activating'
                    and now-unchanged_since>1800):
                alert('stall:'+stem,'warning',stem+' · journalen har stått still i 30 min')
        if name.removesuffix('.service') in DAEMONS and p.get('ActiveState')=='active':
            activity=last_journal_activity(name)
            heartbeat,health=daemon_activity(stem,now)
            item['last_journal_at']=activity
            if health is not None:
                activity=heartbeat
                item['detail']=health
                item['health_checked_at']=heartbeat
                if heartbeat is None or now-heartbeat>1200:
                    item['level']='warning'
                    alert('health:'+stem,'warning',stem+' · '+health+' · hälsokontroll saknas eller är för gammal')
            if activity and now-activity>3600:
                item['detail']='Ingen journalaktivitet senaste timmen'
                item['level']='warning'
                alert('quiet:'+stem,'warning',stem+' · ingen journalaktivitet senaste timmen, kan vara vilande')
        services_out.append(item)
    try:
        queues=queue_summary()
        if queues['expired_leases']:alert('leases','warning','Förfallna jobbhyresperioder: '+str(queues['expired_leases']))
    except (sqlite3.Error,OSError):
        queues={};alert('queue','error','Ködatabasen kunde inte läsas')
    stalls,queue_state=queue_stalls(queues,old.get('queue_progress',{}),now)
    for stage,pending,seconds in stalls:
        alert('queue-stall:'+stage,'warning',f'{stage} · {pending} jobb utan observerad framdrift i {int(seconds//60)} min')
    model_queue,model_state=model_queue_health(old.get('model_queue',{}),now)
    if model_queue['state']=='long_grant':
        alert('model-queue-grant','warning','Lokal modellplats upptagen i minst 15 min · kontrollera väntande granskningar')
    config=read_json(ROOT/'ddtp_deadline.json',{})
    coverage=read_json(ROOT/'ddtp_archive_coverage.json',{})
    plan=schedule(config,coverage,now)
    completion=read_json(ROOT/'DDTP-verified-completion.json',{}) or {}
    # The requested workflow permits documented assistant reviews. Keep the
    # human-attested count separate from the operational ordered-review count.
    verified_count=completion.get('signed_with_ordered_unique_descriptions')
    verified_plan={'state':'unknown'}
    if (isinstance(verified_count,int) and completion.get('release_timestamp')==coverage.get('release_timestamp')
            and isinstance(coverage.get('total'),int) and 0<=verified_count<=coverage['total']):
        verified_plan=schedule(dict(config,baseline_published=0,baseline_total=coverage['total']),
                               dict(coverage,published=verified_count),now)
    if verified_plan['state'] in ('behind','overdue'):
        alert('verified-schedule','warning',
              f"Signerade med dokumenterad granskningskedja · {verified_plan['published']} av {verified_plan['total']} · "
              f"{verified_plan['required_per_day']} per dygn behövs")
    trend=signed_pace(coverage)
    plan['signed_trend']=trend
    plan['signed_pace_state']=('unknown' if trend is None else
        'below_required' if plan.get('required_per_day') and trend['net_per_day']<plan['required_per_day'] else 'sufficient')
    if plan['signed_pace_state']=='below_required':
        alert('signed-pace','warning',
              f"Senaste signerade utgåvor · {trend['net_change']:+d} på "
              f"{trend['seconds']/3600:.1f} h ({trend['net_per_day']:g} per dygn), "
              f"{plan['required_per_day']:g} per dygn behövs")
    if plan['state']!='on_track':
        labels={'behind':'efter tidsplanen','stale':'inaktuellt underlag',
                'overdue':'tiden har gått ut','unknown':'saknar underlag'}
        detail=(f" · {abs(plan['gap'])} under plan" if plan.get('gap',0)<0 else '')
        alert('schedule','warning','Tidsplan · '+labels.get(plan['state'],plan['state'])+detail)
    if plan.get('checked_at') and now-plan['checked_at']>36*3600:
        alert('coverage','warning','Arkivtäckningen är äldre än 36 timmar')
    rate=publication_rate(now)
    if plan.get('required_per_day') and rate['verified_last_day']<plan['required_per_day']:
        alert('rate','warning','Lokal verifieringstakt understiger beräknat dagsbehov')
    live=read_json(ROOT/'ddtss_live_queue_status.json',{}) or {}
    if not live.get('checked_at') or now-live['checked_at']>3600:
        alert('live_queue','warning','DDTSS-kön har inte kontrollerats senaste timmen')
    # Discover transient batch runners, including those waiting on a predecessor.
    try:
        text=command('systemctl','--user','list-units','ddtp-reviewed-batch-*.service',
                     '--all','--plain','--no-legend','--no-pager')
        batches=[line.split()[0] for line in text.splitlines() if line.strip()]
        bp=properties(command('systemctl','--user','show',*batches,'-p',
                              'Id,ActiveState,SubState,Result,MainPID,ExecMainExitTimestamp')) if batches else {}
        for name,p in bp.items():
            if p.get('ActiveState')=='failed':
                stamp=p.get('ExecMainExitTimestamp')
                previous=seen_failures.get(name)
                seen_failures[name]=stamp
                if (previous is not None and previous!=stamp) or (old.get('initialized') and name not in seen_failures_before):
                    alerted_failures.add(name)
                if name in alerted_failures:
                    alert('batch:'+name,'error',name+' · batchen misslyckades')
                elif name not in old.get('known_failures',{}):
                    historical_failures.append(name)
                else:
                    historical_failures.append(name)
            services_out.append(dict(unit=name,state=p.get('ActiveState'),
               pid=int(p.get('MainPID') or 0),level='error' if p.get('ActiveState')=='failed' else 'ok',
               detail='Batchtjänst · kan vänta på föregående batch'))
    except (subprocess.SubprocessError,OSError):
        alert('batch_query','warning','Batchtjänster kunde inte läsas')
    journals={x['unit'].removesuffix('.service'):{'mtime':x.get('journal_updated_at'),
              'since':x.get('unchanged_since',now)} for x in services_out if 'unchanged_since' in x}
    report=dict(checked_at=now,level='error' if any(a['level']=='error' for a in alerts) else
                'warning' if alerts else 'ok',alerts=alerts,services=services_out,
                queues=queues,model_queue=model_queue,schedule=plan,verified_schedule=verified_plan,live_queue=live,publication_rate=rate,
                historical_failed_batches=historical_failures,
                paused_review_workers=list(PAUSED_REVIEW_WORKERS))
    return report,dict(initialized=True,restart_attempts=attempts,journals=journals,queue_progress=queue_state,model_queue=model_state,seen_failures=seen_failures,alerted_failures=sorted(alerted_failures))

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--recover',action='store_true',help='Recover failed allowlisted local services, at most 3 times/hour')
    args=parser.parse_args()
    with (ROOT/'.ddtp-watchdog.lock').open('a') as lock:
        try:fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        except BlockingIOError:return
        report,state=inspect(recover=args.recover)
        previous=read_json(REPORT,{}) or {}
        old_codes={a['code'] for a in previous.get('alerts',[])}
        new_codes={a['code'] for a in report['alerts']}
        for a in report['alerts']:
            if a['code'] not in old_codes:print('LARM',a['level'],a['message'],flush=True)
        for code in old_codes-new_codes:print('ÅTERSTÄLLD',code,flush=True)
        atomic(STATE,state);atomic(REPORT,report)
        print('DDTP watchdog',report['level'],'alerts',len(new_codes),flush=True)

if __name__=='__main__':main()
