import json,os,time,urllib.error,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/jira-main/2026-11-29');batch=Path('original/batches/jira-main-terminology-correction-current-20261129-150600')
def req(path,method='GET',body=None):
 data=json.dumps(body,ensure_ascii=False).encode() if body is not None else None;q=urllib.request.Request(API+path,data=data,method=method,headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
 for n in range(7):
  try:
   with urllib.request.urlopen(q,timeout=45) as r:return json.load(r) if r.status!=204 else None
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(2**n,int(e.headers.get('Retry-After','2'))));continue
   raise RuntimeError(f'{e.code} {path}: '+e.read().decode()[:1000])
 raise RuntimeError('retry limit '+path)
s=json.load(open(batch/'file-855-strings.json'));s=next(x.get('data',x) for x in s if x.get('data',x)['id']==121761)
if req('/projects/159/strings/121761')['data']['text']!=s['text']:raise SystemExit('source changed')
rows=req('/projects/159/translations?languageId=sv&stringId=121761&limit=100').get('data',[]);rows=[x.get('data',x) for x in rows]
old=next((x for x in rows if x['text']=='Aktivera detaljerad loggning för Jira'),None)
if not old:raise SystemExit('current translation not found')
q=req('/projects/159/translations/validate-qa-checks','POST',[{'stringId':121761,'languageId':'sv','text':'Aktivera detaljerad loggning för Jira-insticksmodulen'}]);(base/'terminology-correction-qa.json').write_text(json.dumps(q,ensure_ascii=False,indent=2)+'\n')
try:
 req(f"/projects/159/translations/{old['id']}",'DELETE');time.sleep(.4);removed=True
except RuntimeError as e:
 if '403' not in str(e):raise
 removed=False
new=req('/projects/159/translations','POST',{'stringId':121761,'languageId':'sv','text':'Aktivera detaljerad loggning för Jira-insticksmodulen'}).get('data',{})
rows=req('/projects/159/translations?languageId=sv&stringId=121761&limit=100').get('data',[]);rows=[x.get('data',x) for x in rows]
if not any(x.get('text')=='Aktivera detaljerad loggning för Jira-insticksmodulen' for x in rows):raise SystemExit('correction was not verified')
(base/'terminology-correction-receipt.json').write_text(json.dumps({'stringId':121761,'deletedOldId':old['id'] if removed else None,'oldRetained':not removed,'newId':new.get('id'),'translation':'Aktivera detaljerad loggning för Jira-insticksmodulen'},ensure_ascii=False,indent=2)+'\n')
print('verified term correction',json.dumps({'oldRemoved':removed,'newId':new.get('id')},ensure_ascii=False))
