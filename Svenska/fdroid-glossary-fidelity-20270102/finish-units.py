from pathlib import Path
import sys,time,json
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
changes=json.loads((p/'changes.json').read_text())
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def req(method,url,**kw):
 assert url.startswith(BASE+'/api/')
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Cooldown active')
 r=session.request(method,url,timeout=60)
 if r.status_code==429:
  cool.write_text(json.dumps({'until':time.time()+int(r.headers.get('Retry-After','3600'))})+'\n')
  raise SystemExit('Rate limited')
 r.raise_for_status();time.sleep(1.3);return r.json()
results={}
for src,(before,after) in changes.items():
 from urllib.parse import quote
 data=req('GET',BASE+'/api/translations/f-droid/glossary-f-droid/sv/units/?q='+quote('source:"'+src+'"',safe=''))
 matches=[u for u in data['results'] if u['source']==[src]]
 if len(matches)!=1:raise RuntimeError('Ambiguous source '+src)
 u=matches[0]
 if u['target']==[after]:results[src]='already verified';continue
 if u['target']!=[before]:raise RuntimeError('Concurrent edit '+src)
 url=BASE+f"/api/units/{u['id']}/"
 updated=req('PATCH',url,json={'target':[after],'state':20})
 check=req('GET',url)
 if check['target']!=[after]:raise RuntimeError('Readback mismatch '+src)
 results[src]='verified'
(p/'unit-readback.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print('Verified',len(results))
