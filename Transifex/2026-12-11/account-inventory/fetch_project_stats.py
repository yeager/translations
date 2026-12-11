import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
import time
D=Path(__file__).parent
T=next(x.split('=',1)[1].strip() for x in Path.home().joinpath('.config/l10n/transifex.env').read_text().splitlines() if x.startswith('TRANSIFEX_TOKEN='))
H={'Authorization':'Bearer '+T,'Accept':'application/vnd.api+json'}
projects=json.loads((D/'membership-inventory.json').read_text())['projects']
def fetch(p):
 url='https://rest.api.transifex.com/resource_language_stats';params={'filter[project]':p['project_id'],'filter[language]':'l:sv'};out=[]
 while url:
  for attempt in range(6):
   try:
    r=requests.get(url,params=params,headers=H,timeout=60)
    if r.status_code in (429,500,502,503,504):raise requests.HTTPError(f'transient {r.status_code}')
    if r.status_code==404:return p['project_id'],[]
    r.raise_for_status();break
   except (requests.RequestException,requests.Timeout):
    if attempt==5:raise
    time.sleep(min(2**attempt,20))
  page=r.json();out.extend(page.get('data',[]));url=page.get('links',{}).get('next');params=None
 return p['project_id'],out
with ThreadPoolExecutor(max_workers=3) as pool:results=list(pool.map(fetch,projects))
byid={k:v for k,v in results};summary=[]
for p in projects:
 stats=byid.get(p['project_id'],[])
 def total(k):return sum(int(x.get('attributes',{}).get(k) or 0) for x in stats)
 summary.append({**p,'resources_with_sv_stats':len(stats),'translated_strings':total('translated_strings'),'untranslated_strings':total('untranslated_strings'),'reviewed_strings':total('reviewed_strings'),'total_strings':total('total_strings'),'translated_words':total('translated_words'),'total_words':total('total_words')})
(D/'project-status.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
needs=[p for p in summary if p['total_strings'] and (p['untranslated_strings']>0 or p['reviewed_strings']<p['translated_strings'])]
print(json.dumps({'projects':len(summary),'with_stats':sum(bool(x['resources_with_sv_stats']) for x in summary),'no_stats':sum(not x['resources_with_sv_stats'] for x in summary),'needs_translation_or_review':len(needs),'fully_translated_and_reviewed':sum(x['total_strings']>0 and x['untranslated_strings']==0 and x['reviewed_strings']==x['translated_strings'] for x in summary)},ensure_ascii=False))
for p in needs:print(p['project_id'],p['name'],'total',p['total_strings'],'translated',p['translated_strings'],'empty',p['untranslated_strings'],'reviewed',p['reviewed_strings'])
