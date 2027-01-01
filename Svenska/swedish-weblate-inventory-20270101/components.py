from pathlib import Path
import sys,time,json
p=Path(__file__).resolve().parent
sys.path.insert(0,str(p.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
project=sys.argv[1]
def get(path):
 r=session.get(path if path.startswith(BASE+'/') else BASE+path,timeout=40)
 if r.status_code==429:raise SystemExit('Rate limited; retry after '+r.headers.get('Retry-After','later'))
 return r
url=f'/api/projects/{project}/components/?page_size=100';components=[]
while url:
 r=get(url);r.raise_for_status();d=r.json();components+=d['results'];url=d['next'];time.sleep(.4)
out=[]
for c in components:
 r=get(f"/api/translations/{project}/{c['slug']}/sv/")
 if r.ok:
  j=r.json();out.append({k:j.get(k) for k in ['total','translated','fuzzy','suggestions','last_change','web_url']}|{'component':c['slug']})
 elif r.status_code!=404:print(c['slug'],'HTTP',r.status_code)
 time.sleep(.5)
(p/(project+'-components.json')).write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
for x in out:
 if x.get('fuzzy') or x.get('suggestions') or (x.get('translated') or 0)<(x.get('total') or 0):print(x)
print('Components',len(components),'Swedish',len(out))
