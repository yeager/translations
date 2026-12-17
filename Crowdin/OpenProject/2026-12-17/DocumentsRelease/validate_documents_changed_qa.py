#!/usr/bin/env python3
import json,urllib.request,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223
entries=json.loads((P/'reviewed-delta.json').read_text())
payload=[{'stringId':x['stringId'],'languageId':'sv-SE','text':x['translation'],'addToTm':False} for x in entries]
T=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
req=urllib.request.Request(f'https://api.crowdin.com/api/v2/projects/{PID}/translations/validate-qa-checks',data=json.dumps(payload,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=90) as r:res=json.load(r)
rows=res.get('data',[]) if isinstance(res,dict) else res
issues=[x.get('data',x) if isinstance(x,dict) else x for x in rows if x]
(P/'qa-changed-payload.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(P/'qa-changed-results.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'forms':len(payload),'issues':len(issues),'details':issues},ensure_ascii=False,indent=2))
