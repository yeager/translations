import pathlib,requests,time,json,sys
from auth import token
b=pathlib.Path(__file__).parent;o=b/'quizdock-501'
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/quizdock/'
def req(method,url,**kw):
 for i in range(5):
  r=s.request(method,url,timeout=240,**kw)
  if r.status_code!=429:
   r.raise_for_status();time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited; retry later')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
def flat(x,p=()):
 if isinstance(x,dict):
  for k,v in x.items():yield from flat(v,p+(k,))
 else:yield p,x
def save(name,data):
 (o/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
results=json.loads((o/'upload-readback.json').read_text()) if (o/'upload-readback.json').exists() else {}
for f in sorted((o/'sv').glob('*.json')):
 comp=f.stem
 if comp in results and not results[comp].get('blocked_existing') and all(k.endswith(('place_ordinal_two','place_ordinal_few')) for k in results[comp].get('mismatches',[])):continue
 u=base+comp+'/'
 src=req('GET',u+'en/file/').json()
 assert src==json.loads((o/'source'/f.name).read_text()),'Source changed: '+comp
 target=json.loads(f.read_text());live=req('GET',u+'sv/file/').json()
 sf=dict(flat(src));tf=dict(flat(target));lf=dict(flat(live))
 assert sf.keys()==tf.keys(),comp
 existing={k:v for k,v in lf.items() if v}
 diffs=[k for k,v in existing.items() if k not in tf or tf[k]!=v]
 if diffs:
  results[comp]={'blocked_existing': ['.'.join(k) for k in diffs]};save('upload-readback.json',results);print(comp,'existing conflicts',len(diffs),flush=True);continue
 if all(lf.get(k)==v for k,v in tf.items()):
  results[comp]={'expected':len(tf),'already_exact':True}
 else:
  with f.open('rb') as file:
   response=req('POST',u+'sv/file/',files={'file':('sv.json',file,'application/json')},data={'method':'translate','conflicts':'ignore'}).json()
  read=dict(flat(req('GET',u+'sv/file/').json()))
  wrong=['.'.join(k) for k,v in tf.items() if read.get(k)!=v]
  results[comp]={'expected':len(tf),'readback':len(read),'mismatches':wrong,'response':response}
 save('upload-readback.json',results)
 print(comp,{k:v if k!='mismatches' else len(v) for k,v in results[comp].items() if k!='response'},flush=True)
