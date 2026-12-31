"""Upload a complete Weblate PO with a guarded single-entry change."""
import json, os, re, subprocess, time, email.utils
from pathlib import Path
import polib, requests
root=Path(__file__).parent
cooldown=root.parent/'peach-submission-staging-20261230/cooldown.json'
def guard():
    if cooldown.exists() and time.time()<json.loads(cooldown.read_text())['until']:
        raise SystemExit('Weblate cooldown active')
guard()
token=subprocess.check_output(['secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
if not token: raise SystemExit('Weblate credential unavailable')
s=requests.Session()
s.headers['Authorization']='Token '+token
url='https://hosted.weblate.org/api/translations/peach/navigation/sv/file/'
def call(method,**kw):
    guard()
    r=s.request(method,url,timeout=90,allow_redirects=False,**kw)
    if r.status_code==429:
        value=r.headers.get('Retry-After','')
        match=re.search(r'available in (\d+) seconds',r.text,re.I)
        try: delay=int(value)
        except ValueError:
            try: delay=int(email.utils.parsedate_to_datetime(value).timestamp()-time.time())
            except (TypeError,ValueError,OverflowError): delay=int(match[1]) if match else 3600
        cooldown.write_text(json.dumps({'until':time.time()+max(1,delay),'basis':'HTTP 429'})+'\n')
        raise SystemExit('Weblate rate limited; cooldown saved')
    r.raise_for_status()
    if r.is_redirect: raise SystemExit('Unexpected redirect')
    return r
def fetch(): return polib.pofile(call('GET',params={'format':'po'}).text)

rows=[json.loads((root/'manifest.json').read_text())]
po=fetch()
by={e.msgctxt:e for e in po if not e.obsolete}
for row in rows:
    e=by.get(row['key'])
    if not e or e.msgid!=row['source_zh'] or e.fuzzy or e.msgid_plural or e.msgstr not in (row['expected_sv'],row['proposed_sv']):
        raise SystemExit('Source or translation changed; nothing uploaded: '+row['key'])
changed=0
for row in rows:
    e=by[row['key']]
    if e.msgstr!=row['proposed_sv']:
        e.msgstr=row['proposed_sv']
        changed+=1
if changed:
    response=call('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
    print('Upload response',response.status_code)
    if response.status_code==202:
        task=response.json()['task_url']
        if not task.startswith('https://hosted.weblate.org/api/tasks/'): raise SystemExit('Unexpected task URL')
        for _ in range(30):
            guard()
            tr=s.get(task,timeout=30,allow_redirects=False)
            tr.raise_for_status()
            state=tr.json()
            if state['completed']:
                (root/'task-result.json').write_text(json.dumps(state,ensure_ascii=False,indent=2)+'\n')
                print('Task completed',state.get('result',{}))
                break
            time.sleep(3)
        else:
            (root/'pending-task.json').write_text(json.dumps({'task_url':task})+'\n')
            raise SystemExit('Task still running; poll existing task')
    time.sleep(3)
    live={e.msgctxt:e for e in fetch() if not e.obsolete}
else:
    live=by
verified=sum(r['key'] in live and live[r['key']].msgid==r['source_zh'] and live[r['key']].msgstr==r['proposed_sv'] for r in rows)
result={'uploaded':bool(changed),'changed':changed,'verified':verified,'file_entries':len(po)}
(root/'submission.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
if verified!=len(rows): raise SystemExit(1)
