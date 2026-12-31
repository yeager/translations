import sys,json,pathlib
sys.path.insert(0,'local-l10n-review-20261228')
from weblate_api import session,BASE,request
p=pathlib.Path(__file__).resolve().parent
change=json.loads((p/'change.json').read_text());target=json.loads((p/'upload.json').read_text())
live=request('GET','/api/translations/peach/settings/sv/file/',params={'format':'json'}).json()
def find(d,k):
 if k in d:return d,k
 parts=k.split('.')
 for x in parts[:-1]:d=d[x]
 return d,parts[-1]
o,k=find(live,change['key'])
if o[k]==change['new']:raise SystemExit('Already present; no upload')
assert o[k]==change['old'],'Changed target'
o[k]=change['new']
assert live==target,'Concurrent changes; regenerate file'
r=session.post(BASE+'/api/translations/peach/settings/sv/file/',data={'method':'translate','conflicts':'replace-translated'},files={'file':('sv.json',(p/'upload.json').read_bytes(),'application/json')},timeout=120)
try:body=r.json()
except ValueError:body={'text':r.text[:300]}
(p/'submission.json').write_text(json.dumps({'status':r.status_code,'response':body,'retry_after':r.headers.get('Retry-After')},ensure_ascii=False,indent=2)+'\n')
print(r.status_code)
