#!/usr/bin/env python3
import json,urllib.request,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223
src=json.loads((P/'all-source-strings-api.json').read_text());tr={x['stringId']:x for x in json.loads((P/'all-existing-swedish-translations-api.json').read_text())}
visible=[x for x in src if not x.get('isHidden') and not x.get('isDuplicate')]
payload=[]
for s in visible:
 r=tr.get(s['id'])
 if not r:continue
 if r['contentType']=='application/vnd.crowdin.text+plural':
  for f in r['plurals']:payload.append({'stringId':s['id'],'languageId':'sv-SE','text':f['text'],'pluralCategoryName':f['pluralForm'],'addToTm':False})
 else:payload.append({'stringId':s['id'],'languageId':'sv-SE','text':r['text'],'addToTm':False})
T=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
req=urllib.request.Request(f'https://api.crowdin.com/api/v2/projects/{PID}/translations/validate-qa-checks',data=json.dumps(payload,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=90) as r:res=json.load(r)
rows=res.get('data',[]) if isinstance(res,dict) else res
issues=[x.get('data',x) if isinstance(x,dict) else x for x in rows if x]
(P/'existing-qa-payload.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(P/'existing-qa.json').write_text(json.dumps(issues,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'forms':len(payload),'issues':issues},ensure_ascii=False,indent=2))
