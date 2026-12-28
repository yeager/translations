import pathlib,requests,time,json,sys
from auth import token
D=pathlib.Path(__file__).parent
n=sys.argv[1]
log=D/('core-upload-'+n+'.json')
if log.exists(): raise SystemExit('Result already exists')
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/curvemole/messages-gettext/sv/'
def req(method,url,**kw):
 for _ in range(4):
  r=s.request(method,base+url,timeout=120,**kw)
  if r.status_code!=429:return r
  delay=int(r.headers.get('Retry-After','60'))
  print('Rate limit',delay,flush=True)
  if delay>180:raise RuntimeError('Rate limit')
  time.sleep(delay+2)
 raise RuntimeError('Rate limit')
before=req('GET','');before.raise_for_status()
f=D/'manual-reviewed/curvemole/messages-gettext.po'
with f.open('rb') as stream:
 r=req('POST','file/',files={'file':(f.name,stream,'text/x-po')},data={'method':'translate','conflicts':'ignore'})
result={'http':r.status_code,'before':before.json().get('translated'),'response':r.json() if r.headers.get('Content-Type','').startswith('application/json') else r.text[:300]}
log.write_text(json.dumps(result,indent=2,ensure_ascii=False))
r.raise_for_status()
time.sleep(3)
a=req('GET','');a.raise_for_status();result['after']=a.json().get('translated')
log.write_text(json.dumps(result,indent=2,ensure_ascii=False))
print(result)
