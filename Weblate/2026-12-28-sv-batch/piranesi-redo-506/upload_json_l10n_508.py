import pathlib,requests,time,json,sys
from auth import token
b=pathlib.Path(__file__).parent;o=b/sys.argv[1];project,component=sys.argv[2:4]
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/'+project+'/'+component+'/'
def req(method,url,**kw):
 for i in range(5):
  r=s.request(method,url,timeout=180,**kw)
  if r.status_code!=429:
   r.raise_for_status();time.sleep(3);return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited')
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
source=req('GET',base+'en/file/').json()
assert source==json.loads((o/'en-source').read_text()),'Source changed'
live=req('GET',base+'sv/file/').json()
target=json.loads((o/'sv.json').read_text())
assert not live,'Existing translations require review'
with (o/'sv.json').open('rb') as f:
 response=req('POST',base+'sv/file/',files={'file':('sv.json',f,'application/json')},data={'method':'translate','conflicts':'ignore'}).json()
read=req('GET',base+'sv/file/').json()
mismatch=[k for k,v in target.items() if read.get(k)!=v]
result={'response':response,'expected':len(target),'readback':len(read),'mismatches':mismatch}
(o/'upload-readback.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
print({k:v for k,v in result.items() if k!='response'},flush=True)
assert not mismatch
