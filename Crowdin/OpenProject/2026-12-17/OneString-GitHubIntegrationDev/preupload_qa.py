import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
from secretstorage import search_items
P=Path(__file__).parent;PID=36223
changes=json.loads((P/'reviewed-changes.json').read_text())['changes'];payload=[]
for sid,row in changes.items():
 vals=row['translation'] if isinstance(row['translation'],dict) else {'text':row['translation']}
 for cat,text in vals.items():
  x={'stringId':int(sid),'languageId':'sv-SE','text':text}
  if cat!='text':x['pluralCategoryName']=cat
  payload.append(x)
token=next(i.get_secret().decode() for i in search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
def request(path,data=None):
 h={'Authorization':'Bearer '+token,'Accept':'application/json'}
 if data is not None:h['Content-Type']='application/json'
 req=urllib.request.Request('https://api.crowdin.com/api/v2'+path,data=json.dumps(data,ensure_ascii=False).encode() if data is not None else None,headers=h,method='POST' if data is not None else 'GET')
 for n in range(8):
  try:
   with urllib.request.urlopen(req,timeout=90) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:
    time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'{path} HTTP {e.code}: '+e.read().decode(errors='replace')[:500])
 raise RuntimeError('retry limit '+path)
result=request(f'/projects/{PID}/translations/validate-qa-checks',payload)
(P/'qa-changed-payload.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(P/'qa-changed-results.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'forms':len(payload),'response':result},ensure_ascii=False,indent=2))
