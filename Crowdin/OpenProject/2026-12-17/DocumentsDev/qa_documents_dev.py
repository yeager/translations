import json,urllib.request,secretstorage
from secretstorage import search_items
from pathlib import Path
P=Path(__file__).parent;PID=36223
rows=json.loads((P/'reviewed-delta.json').read_text());payload=[]
for row in rows:
 trans=row['translation'] if isinstance(row['translation'],dict) else {'text':row['translation']}
 for form,text in trans.items():
  x={'stringId':row['stringId'],'languageId':'sv-SE','text':text}
  if isinstance(row['translation'],dict):x['pluralCategoryName']=form
  payload.append(x)
t=next(i.get_secret().decode() for i in search_items(secretstorage.dbus_init(),{'service':'crowdin'}))
req=urllib.request.Request(f'https://api.crowdin.com/api/v2/projects/{PID}/translations/validate-qa-checks',data=json.dumps(payload,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+t,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=90) as r:res=json.load(r)
rows=res.get('data',[]) if isinstance(res,dict) else res
issues=[x.get('data',x) if isinstance(x,dict) else x for x in rows if x]
(P/'qa-changed-payload.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(P/'qa-changed-results.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'forms':len(payload),'issues':len(issues),'details':issues},ensure_ascii=False,indent=2))
