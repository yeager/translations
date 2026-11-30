import json,os,time,urllib.request
from pathlib import Path
API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN'];base=Path('reviews/jira-main/2026-11-29');props=json.load(open(base/'proposed-translations.json'))
def get(path):
 q=urllib.request.Request(API+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
verified=[]
for p in props:
 rows=get(f"/projects/159/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[]);rows=[x.get('data',x) for x in rows];hits=[x for x in rows if x.get('text')==p['translation']]
 if not hits:raise SystemExit('missing live text '+str(p['stringId']))
 verified.append({'stringId':p['stringId'],'fileId':p['fileId'],'text':p['translation'],'translationId':hits[-1]['id'],'kind':p['decision']});time.sleep(.2)
(base/'verified-translations.json').write_text(json.dumps(verified,ensure_ascii=False,indent=2)+'\n')
qa=[]
for fid in [853,855]:qa+=get(f'/projects/159/qa-checks?languageIds=sv&fileId={fid}&limit=500').get('data',[])
qa=[x.get('data',x) for x in qa];(base/'post-upload-qa.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2)+'\n')
print('exactly verified',len(verified),'QA',len(qa))
for x in qa:print(x.get('stringId'),x.get('category'),x.get('text'))
