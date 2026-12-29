import pathlib,requests,time,json
from auth import token
b=pathlib.Path(__file__).parent;o=b/'arch-os-497';o.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/'
def get(p):
 u=p if p.startswith(base) else base+p
 for i in range(5):
  r=s.get(u,timeout=60)
  if r.status_code!=429:time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
r=get('projects/arch-os/components/');r.raise_for_status()
j=r.json();cs=j['results']
while j.get('next'):
 r=get(j['next']);r.raise_for_status();j=r.json();cs+=j['results']
out={}
for c in cs:
 k=c['slug']
 if c.get('is_glossary'):continue
 r=get('translations/arch-os/'+k+'/sv/')
 out[k]={'component':{x:c.get(x) for x in ['name','slug','file_format','filemask','new_lang','language_regex','locked','repo','web_url']},'sv_http':r.status_code}
 if r.ok:
  j=r.json();out[k]['sv']={x:j.get(x) for x in ['total','translated','fuzzy','failing_checks','last_change','file_url']}
 print(k,out[k].get('sv',out[k]['sv_http']),flush=True)
 (o/'inventory.json').write_text(json.dumps(out,ensure_ascii=False,indent=2))
