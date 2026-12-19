import json,urllib.request,secretstorage
from pathlib import Path
D=Path(__file__).parent;PID=158883;tok=next(secretstorage.search_items(secretstorage.dbus_init(),{'service':'crowdin'})).get_secret().decode()
r=json.loads((D/'reviewed-translations.json').read_text());body=[{'stringId':x['stringId'],'languageId':'sv-SE','text':x['translation']} for x in r]
q=urllib.request.Request(f'https://api.crowdin.com/api/v2/projects/{PID}/translations/validate-qa-checks',data=json.dumps(body,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+tok,'Content-Type':'application/json','Accept':'application/json','User-Agent':'l10n-review'})
with urllib.request.urlopen(q,timeout=60) as x: data=json.loads(x.read())
(D/'crowdin-qa-after.json').write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
issues=[v.get('data',v) for v in data.get('data',[])]
summary={}
for x in issues:summary[x.get('validation','unknown')]=summary.get(x.get('validation','unknown'),0)+1
print(json.dumps({'qaIssues':len(issues),'byRule':summary,'issues15226':[x for x in issues if x.get('stringId')==15226]},ensure_ascii=False,indent=2))
