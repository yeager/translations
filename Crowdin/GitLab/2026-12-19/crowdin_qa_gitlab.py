import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=288872;BASE='https://api.crowdin.com/api/v2';token=next(i.get_secret().decode() for i in secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
def req(body):
 for n in range(8):
  raw=json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(BASE+f'/projects/{PID}/translations/validate-qa-checks',data=raw,method='POST',headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
  try:
   with urllib.request.urlopen(q,timeout=90) as r:return json.load(r).get('data',[])
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(max(float(e.headers.get('Retry-After','1')),min(45,2**n)));continue
   raise RuntimeError(f'HTTP {e.code}: '+e.read().decode(errors='replace')[:1000])
 raise RuntimeError('retry limit')
payload=json.load(open(D/'upload-payload.json'));rows=[]
for i in range(0,len(payload),50):rows.extend(req(payload[i:i+50]));time.sleep(.2)
issues=[]
for x in rows:
 x=x.get('data',x) if isinstance(x,dict) else x
 if x:issues.append(x)
json.dump({'payloadForms':len(payload),'responseRows':len(rows),'issueCount':len(issues),'issues':issues},open(D/'crowdin-qa-preupload.json','w'),ensure_ascii=False,indent=2)
from collections import Counter
print(json.dumps({'forms':len(payload),'responseRows':len(rows),'issues':len(issues),'categories':dict(Counter(x.get('category') for x in issues))},ensure_ascii=False,indent=2))
