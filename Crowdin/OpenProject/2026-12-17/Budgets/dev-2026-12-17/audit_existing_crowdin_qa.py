#!/usr/bin/env python3
"""Read-only Crowdin QA check of the selected file's existing current translations."""
import json,time,urllib.request,urllib.error,secretstorage
from pathlib import Path
P=Path(__file__).parent;PID=36223
sources=json.loads((P/'all-source-strings-api.json').read_text())
targets={x['stringId']:x for x in json.loads((P/'all-existing-swedish-translations-api.json').read_text())}
new=json.loads((P/'reviewed-translations.json').read_text())[0]
payload=[]
for s in sources:
 if s['isHidden'] or s['isDuplicate']:continue
 row=targets.get(s['id'])
 if s['id']==new['stringId']:text=new['translation'];row=None
 elif row is None:continue
 else:text=None
 if row and row['contentType']=='application/vnd.crowdin.text+plural':
  for f in row['plurals']:
   payload.append({'stringId':s['id'],'languageId':'sv-SE','text':f['text'],'pluralCategoryName':f['pluralForm'],'addToTm':False})
 else:
  payload.append({'stringId':s['id'],'languageId':'sv-SE','text':text if text is not None else row['text'],'addToTm':False})
token=next(i.get_secret().decode() for i in secretstorage.get_default_collection(secretstorage.dbus_init()).get_all_items() if i.get_attributes().get('service')=='crowdin')
url=f'https://api.crowdin.com/api/v2/projects/{PID}/translations/validate-qa-checks'
q=urllib.request.Request(url,data=json.dumps(payload,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(q,timeout=90) as r:result=json.load(r)
(P/'qa-payload-full.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
(P/'crowdin-qa-full-current.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
rows=result.get('data',[]) if isinstance(result,dict) else result;issues=[]
for x in rows:
 v=x.get('data',x) if isinstance(x,dict) else x
 if v:issues.append(v)
summary={'formsChecked':len(payload),'issueCount':len(issues),'byValidation':{},'issues':issues}
for x in issues:summary['byValidation'][x.get('validation','unknown')]=summary['byValidation'].get(x.get('validation','unknown'),0)+1
(P/'crowdin-qa-full-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'formsChecked':len(payload),'issueCount':len(issues),'byValidation':summary['byValidation'],'issues':issues[:40]},ensure_ascii=False,indent=2))
