import csv,json,time,requests,concurrent.futures
from pathlib import Path
D=Path('translations/Transifex/2026-12-08')
projects={'o:danielnylander:p:tp-lint','o:danielnylander:p:l10n-lint','o:azahar:p:azahar','o:danielnylander:p:linguaedit'}
resources=[]
for fn in sorted(D.glob('resource-status-*.csv')):
 with fn.open(encoding='utf-8-sig',newline='') as f:
  for r in csv.DictReader(f):
   if r['project_id'] in projects:resources.append({'project':r['project'],'project_id':r['project_id'],'resource':r['resource'],'resource_id':r['resource_id'],'expected':int(r['total_strings'] or 0)})
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='));H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
def fetch(r):
 def get(endpoint,extra={}):
  u='https://rest.api.transifex.com/'+endpoint;params={'filter[resource]':r['resource_id'],**extra};out=[]
  while u:
   for attempt in range(10):
    q=requests.get(u,headers=H,params=params if u.endswith(endpoint) else None,timeout=60)
    if q.status_code==429:time.sleep(int(q.headers.get('Retry-After','5'))+attempt);continue
    q.raise_for_status();break
   d=q.json();out+=d['data'];u=d.get('links',{}).get('next');params=None
  return out
 ss=get('resource_strings');ts=get('resource_translations',{'filter[language]':'l:sv'});tm={x['relationships']['resource_string']['data']['id']:x for x in ts}
 rows=[]
 for s in ss:
  t=tm.get(s['id']);a=s['attributes'];ta=(t['attributes'] if t else {}) or {};strings=ta.get('strings') or {}
  rows.append({'source':a.get('strings',{}).get('other') or a.get('key',''),'translation':strings.get('other'),'reviewed':ta.get('reviewed')})
 return {**r,'actual':len(rows),'untranslated':sum(not x['translation'] for x in rows),'reviewed':sum(x['reviewed'] is True for x in rows),'unreviewed':sum(x['reviewed'] is not True for x in rows),'rows':rows}
out=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as ex:
 for i,x in enumerate(ex.map(fetch,resources),1):out.append(x);print(i,'/',len(resources),x['project'],x['resource'],x['actual'],x['reviewed'],'reviewed',x['untranslated'],'empty',flush=True)
(D/'prior-reviewed-api-verification.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print('TOTAL',sum(x['actual'] for x in out),'empty',sum(x['untranslated'] for x in out),'reviewed',sum(x['reviewed'] for x in out),'unreviewed',sum(x['unreviewed'] for x in out))
