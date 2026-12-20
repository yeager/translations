import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
D=Path(__file__).parent;token=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def call(method,path,body=None):
 h={'Authorization':'Bearer '+token,'Accept':'application/json'};data=None
 if body is not None:h['Content-Type']='application/json';data=json.dumps(body,ensure_ascii=False).encode()
 for n in range(8):
  try:
   with urllib.request.urlopen(urllib.request.Request('https://api.crowdin.com/api/v2'+path,data=data,headers=h,method=method),timeout=60) as r:return r.status,json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or e.code>=500:time.sleep(min(60,2**n));continue
   raise RuntimeError((e.code,e.read().decode()[:500]))

changes=[(1589651,'one','Granska det senaste inloggningsfelet'),(1589651,'other','Granska de %{count} senaste inloggningsfelen'),(1589657,None,'Senaste lyckade inloggningen: %{time}')]
receipts=[]
for sid,cat,t in changes:
 b={'stringId':sid,'languageId':'sv-SE','text':t,'addToTm':False}
 if cat:b['pluralCategoryName']=cat
 c,r=call('POST','/projects/36223/translations',b);d=r['data'];d=d[0] if isinstance(d,list) else d;tid=d['id'];time.sleep(1)
 rc,rr=call('GET',f'/projects/36223/translations/{tid}');assert rr['data']['text']==t
 receipts.append({'id':tid,'request':b,'write':c,'read':rc});time.sleep(1)
(D/'refinement-receipts.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
