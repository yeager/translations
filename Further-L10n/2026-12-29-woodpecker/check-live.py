from pathlib import Path
from datetime import datetime, timezone
from urllib.request import urlopen
from urllib.error import HTTPError
import json
p=Path(__file__).resolve().parent
def get(url):
 try:
  with urlopen(url,timeout=30) as r:return r.status,r.read()
 except HTTPError as e:return e.code,e.read()
base='https://translate.woodpecker-ci.org/api/'
report={'checked_at_utc':datetime.now(timezone.utc).isoformat(),'components':{}}
for name in ['ui','glossary']:
 status,body=get(base+'components/woodpecker-ci/'+name+'/')
 if status!=200:raise RuntimeError((name,status))
 data=json.loads(body)
 sv_status,_=get(base+'translations/woodpecker-ci/'+name+'/sv/')
 report['components'][name]={'new_lang':data.get('new_lang'),'swedish_http_status':sv_status}
status,body=get('https://raw.githubusercontent.com/woodpecker-ci/woodpecker/main/web/src/assets/locales/en.json')
if status!=200:raise RuntimeError(status)
report['english_matches_snapshot']=json.loads(body)==json.loads((p/'upstream/web/src/assets/locales/en.json').read_text())
(p/'qa/live-status.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
