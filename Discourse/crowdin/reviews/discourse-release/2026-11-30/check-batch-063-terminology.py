import json,os,time,urllib.request,urllib.error
from pathlib import Path
B=Path('reviews/discourse-release/2026-11-30');A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN']
def req(path):
 q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=45) as r:return json.load(r)
def rows(path):
 out=[];off=0
 while 1:
  d=req(path+('&' if '?' in path else '?')+f'limit=100&offset={off}');z=[x.get('data',x) for x in d.get('data',[])];out+=z
  if len(z)<100:return out
  off+=100
src={x['id']:x for x in json.load(open('original/discourse-tm-raw/project-4-branch-244-strings.json'))['strings']};old=json.load(open('reviews/discourse-release/2026-11-29/branch-244-sv-translations.json'));need={'Topics','Tags','Likes','Participants','Sort by','Category'};ids=[]
for t in old:
 s=src.get(t['stringId'],{});v=s.get('text')
 if isinstance(v,str) and v in need and t.get('text') and not t.get('isPreTranslated'):ids.append((v,t['stringId']))
found={}
for term,sid in ids:
 if term in found:continue
 fresh=req(f'/projects/4/strings/{sid}')['data'];trs=rows(f'/projects/4/translations?languageId=sv&stringId={sid}')
 humans=[x for x in trs if x.get('text') and not x.get('isPreTranslated')]
 if humans:found[term]={'stringId':sid,'source':fresh['text'],'translations':[{'text':x['text'],'isPreTranslated':x.get('isPreTranslated')} for x in humans]}
 time.sleep(.12)
(B/'batch-063-live-terminology-check.json').write_text(json.dumps(found,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(found,ensure_ascii=False,indent=2))
