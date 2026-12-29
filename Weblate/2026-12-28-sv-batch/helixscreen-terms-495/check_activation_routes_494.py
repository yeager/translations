import requests,time,json,pathlib
from auth import token
b=pathlib.Path(__file__).parent
keys=json.loads((b/'component-permissions-437.json').read_text())
s=requests.Session();s.headers['Authorization']='Token '+token()
out={}
def get(url):
 for n in range(5):
  r=s.get(url,timeout=60)
  if r.status_code!=429:time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
for k in keys:
 c=get('https://hosted.weblate.org/api/components/'+k+'/')
 if c.ok:
  j=c.json();data={v:j.get(v) for v in ['new_lang','language_regex','locked']}
 else:data={}
 t=get('https://hosted.weblate.org/api/translations/'+k+'/sv/')
 out[k]={'component_http':c.status_code,'translation_http':t.status_code,**data}
 print(k,out[k],flush=True)
 (b/'activation-routes-494.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
