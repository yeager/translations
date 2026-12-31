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
url='https://hosted.weblate.org/api/translations/peach/dev/sv/file/'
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
row=json.loads((root/'manifest.json').read_text())[0]
po=fetch()
matches=[e for e in po if e.msgctxt==row['key'] and not e.obsolete]
if len(matches)!=1: raise SystemExit('Key missing or ambiguous')
e=matches[0]
if e.msgid!=row['source_zh'] or e.fuzzy or e.msgid_plural: raise SystemExit('Source changed or not eligible')
if e.msgstr==row['proposed_sv']:
    result={'uploaded':False,'verified':True,'reason':'already current'}
elif e.msgstr!=row['expected_sv']:
    result={'uploaded':False,'verified':False,'reason':'translation changed; skipped'}
else:
    e.msgstr=row['proposed_sv']
    tokens=lambda x:sorted(re.findall(r'\{\{\w+\}\}',x))
    assert tokens(e.msgid)==tokens(e.msgstr)
    call('POST',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.po',str(po).encode(),'text/x-gettext-translation')})
    time.sleep(3)
    live=fetch()
    verified=any(x.msgctxt==row['key'] and x.msgid==row['source_zh'] and x.msgstr==row['proposed_sv'] for x in live)
    result={'uploaded':True,'verified':verified,'file_entries':len(po)}
(root/'submission.json').write_text(json.dumps(result,indent=2)+'\n')
print(result)
if not result['verified']: raise SystemExit(1)
