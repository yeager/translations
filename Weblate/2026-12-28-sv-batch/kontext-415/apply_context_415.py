import requests,time,json
from pathlib import Path
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
snap={x['id']:x for x in json.load(open('context-415-snapshot.json'))}
md=snap[238852451]['target'][0]
assert '^Super^skript ~Index~text' in md
plan={
238852451:md.replace('^Super^skript ~Index~text','^Upphöjd^text ~Nedsänkt~text'),
238846970:'Knappen Lägg till infogar en namngiven referens till exakt den parameter du valt. Använd +, -, *, /, ** och parenteser. Du kan också skriva Function.parameter. Nya namn använder det valda källspektrumet. Använd ${Function name.parameter} för namn med blanksteg. Identifierade referenser behåller sin källa när väljarna ändras.',
238838155:'Har du redan lämnat tillbaka den eller vill du slippa påminnelserna? Meddela {who}:',
238841580:'Varje kvitto eller varje handbok som du taggar i Paperless blir ett nytt objekt eller kopplas till ett befintligt objekt.'
}
out=Path('context-415-readback.json');done=json.loads(out.read_text()) if out.exists() else []
def call(method,url,**kw):
 while True:
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:break
  time.sleep(int(r.headers.get('Retry-After','60'))+2)
 r.raise_for_status();time.sleep(3);return r.json()
for i,t in plan.items():
 if any(x['id']==i for x in done):continue
 url=snap[i]['url'];a=call('GET',url)
 assert a['source']==snap[i]['source'] and not a['approved']
 if a['target']!=[t]:
  assert a['target']==snap[i]['target']
  call('PATCH',url,json={'target':[t],'state':20})
 b=call('GET',url);assert b['target']==[t]
 done.append({'id':i,'source':a['source'][0],'before':a['target'][0],'after':t})
 out.write_text(json.dumps(done,ensure_ascii=False,indent=2))
 print(i,'återläst',flush=True)
