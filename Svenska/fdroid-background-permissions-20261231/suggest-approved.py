import sys,pathlib,json,time
r=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(r.parent/'local-l10n-review-20261228'))
from weblate_api import session,BASE
items=[
 (106737592,'permissions.permdesc_startForegroundServicesFromBackground','Tillåter att en tillhörande app startar förgrundstjänster när appen är i bakgrunden.'),
 (106737616,'permissions.permlab_startForegroundServicesFromBackground','Starta förgrundstjänster när appen är i bakgrunden'),
]
results=[]
for uid,context,target in items:
 u=BASE+f'/api/units/{uid}/'
 q=session.get(u,timeout=30);q.raise_for_status();unit=q.json()
 assert unit['context']==context and unit['state']==30
 url=u+'suggestions/'
 q=session.get(url,timeout=30);q.raise_for_status();j=q.json()
 rows=j if isinstance(j,list) else j.get('results',[])
 if not any(x.get('target')==[target] for x in rows):
  for n in range(5):
   q=session.post(url,json={'target':[target]},timeout=30)
   if q.status_code!=429:break
   time.sleep(min(300,max(1,int(q.headers.get('Retry-After','60')))))
  q.raise_for_status()
 q=session.get(url,timeout=30);q.raise_for_status();j=q.json()
 rows=j if isinstance(j,list) else j.get('results',[])
 verified=any(x.get('target')==[target] for x in rows)
 results.append(dict(unit=uid,context=context,target=target,verified=verified))
(r/'suggestions-result.json').write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n')
print(results)
