import json,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent; t=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
def req(path):
 r=urllib.request.Request('https://api.crowdin.com/api/v2'+path,headers={'Authorization':'Bearer '+t,'Accept':'application/json'})
 with urllib.request.urlopen(r,timeout=60) as x:return json.loads(x.read())
def page(path):
 out=[];off=0
 while True:
  x=req(path+('&' if '?' in path else '?')+f'limit=500&offset={off}')
  rows=[i.get('data',i) for i in x.get('data',[])];out+=rows
  if len(rows)<500:return out
  off+=500
review=json.loads((D/'new-batch-042-review.json').read_text()); ids=[str(x['stringId']) for x in review];got=[]
for start in range(0,len(ids),100):got+=page('/projects/158883/languages/sv-SE/translations?stringIds='+','.join(ids[start:start+100]))
by={}
for tr in got:by.setdefault(str(tr['stringId']),[]).append(tr)
report=[]
for sid in ids:
 for tr in by.get(sid,[]):
  report.append({'stringId':sid,'translationId':tr.get('id'),'text':tr.get('text'),'plurals':tr.get('plurals',[])})
Path('concurrent-translations-new-batch-042.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(report,ensure_ascii=False,indent=2))
