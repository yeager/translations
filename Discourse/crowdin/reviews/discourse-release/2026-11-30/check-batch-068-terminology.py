import json,os,time,urllib.request
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path('reviews/discourse-release/2026-11-30')
def req(path):
 q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
def rows(path):
 out=[];off=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');z=[x.get('data',x) for x in d.get('data',[])];out+=z
  if len(z)<100:return out
  off+=100
src={x['id']:x for x in json.load(open('original/discourse-tm-raw/project-4-branch-244-strings.json'))['strings']};old=json.load(open('reviews/discourse-release/2026-11-29/branch-244-sv-translations.json'));terms={'Review queue','Make Personal Message','New personal message draft','Deleted via review queue','Post revision not found','User Directory'};pairs=[]
for t in old:
 s=src.get(t['stringId'],{});v=s.get('text')
 if isinstance(v,str) and v in terms and t.get('text') and not t.get('isPreTranslated'):pairs.append((v,t['stringId']))
result={}
for term,sid in pairs:
 if term in result:continue
 fresh=req(f'/projects/4/strings/{sid}')['data'];tr=rows(f'/projects/4/translations?languageId=sv&stringId={sid}')
 result[term]={'stringId':sid,'source':fresh.get('text'),'translations':[x['text'] for x in tr if x.get('text') and not x.get('isPreTranslated')]};time.sleep(.1)
(B/'batch-068-live-terminology-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(json.dumps(result,ensure_ascii=False,indent=2))
