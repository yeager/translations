import json,time,requests
from pathlib import Path
from auth import token
b=Path(__file__).parent
a=json.loads((b/'failing-units-485.json').read_text())
fix={('omniget/frontend-json','research.ex_run'):'Anropa API-ändpunkt',
('scanopy/scanopy','meta_warning_codes_LldpPortNoStrategy_name'):'Ingen sökmetod för det annonserade port-ID:t',
('meadowboard/app-triage','panel.candidate.score'):'Likhet: {score}',
('meadowboard/app-triage','settings.similarity'):'Likhetspoäng: {score}'}
s=requests.Session();s.headers['Authorization']='Token '+token()
def req(method,url,**kw):
 for n in range(5):
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:
   r.raise_for_status();time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
out=[]
for (project,context),target in fix.items():
 xs=[x for x in a[project] if x['context']==context];assert len(xs)==1
 x=xs[0];j=req('GET',x['url']).json()
 if j['source']!=x['source'] or j['target']!=x['target']:
  out.append({'project':project,'context':context,'status':'skipped_changed'});continue
 req('PATCH',x['url'],json={'target':[target],'state':20})
 read=req('GET',x['url']).json()
 out.append({'project':project,'context':context,'source':x['source'],'before':x['target'],'proposed':target,'readback':read['target'],'status':'verified' if read['target']==[target] else 'readback_mismatch'})
 (b/'live-corrections-486.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
 print(project,context,out[-1]['status'],flush=True)
