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
source={x['id']:x for x in json.load(open('original/discourse-tm-raw/project-4-branch-244-strings.json'))['strings']};prior=json.load(open('reviews/discourse-release/2026-11-29/branch-244-sv-translations.json'))
target={'Posts','Whisper','this post is a private whisper for moderators','Whispers'};ids=[]
for t in prior:
 s=source.get(t['stringId'],{});txt=s.get('text')
 if isinstance(txt,str) and txt in target and t.get('text') and not t.get('isPreTranslated'):ids.append((txt,t['stringId']))
result={}
for term,sid in ids:
 if term in result:continue
 s=req(f'/projects/4/strings/{sid}')['data'];tr=rows(f'/projects/4/translations?languageId=sv&stringId={sid}')
 result[term]={'stringId':sid,'source':s.get('text'),'humanTranslations':[{'text':x['text'],'isPreTranslated':x.get('isPreTranslated')} for x in tr if x.get('text') and not x.get('isPreTranslated')]}
 time.sleep(.12)
(B/'batch-064-live-terminology-check.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
