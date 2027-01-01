from pathlib import Path
import sys,time,json,email.utils
p=Path(__file__).parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
cool=p.parent/'peach-submission-staging-20261230/cooldown.json'
def request(method,url,**kw):
 if cool.exists() and json.loads(cool.read_text())['until']>time.time():raise SystemExit('Weblate cooldown active')
 r=session.request(method,url,timeout=90,**kw)
 if r.status_code==429:
  try:t=time.time()+int(r.headers.get('Retry-After','3600'))
  except ValueError:t=time.time()+3600
  cool.write_text(json.dumps({'until':t})+'\n');raise SystemExit('Rate limited')
 return r
report=[]
for c in ['website-docs','website-posts','website-pages','repomaker','repomaker-javascript']:
 url=BASE+f'/api/translations/f-droid/{c}/sv/'
 r=request('GET',url)
 row={'component':c,'before_http':r.status_code}
 if r.status_code==404:
  meta=request('GET',BASE+f'/api/components/f-droid/{c}/');meta.raise_for_status()
  row['new_lang']=meta.json().get('effective_new_lang')
  time.sleep(2)
  q=request('POST',BASE+f'/api/components/f-droid/{c}/translations/',data={'language_code':'sv'})
  row['create_http']=q.status_code
  if not q.ok:
   try:row['detail']=str(q.json().get('detail',''))[:300]
   except ValueError:pass
  time.sleep(2)
  row['after_http']=request('GET',url).status_code
 report.append(row)
 (p/'result.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 print(row,flush=True)
 time.sleep(2)
