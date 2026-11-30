import json,os,time,urllib.request,urllib.error
from pathlib import Path
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B=Path(__file__).parent

def req(path):
 for i in range(7):
  try:
   q=urllib.request.Request(A+path,headers={'Authorization':'Bearer '+T,'Accept':'application/json'})
   with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
  except urllib.error.HTTPError as e:
   if e.code==429 or 500<=e.code<600:time.sleep(max(float(e.headers.get('Retry-After','2')),2**i));continue
   raise RuntimeError(f'{e.code} {path}: {e.read().decode()[:600]}')
 raise RuntimeError('retry limit '+path)
def all_rows(path,limit=500):
 out=[];off=0
 while True:
  d=req(path+('&' if '?' in path else '?')+f'limit={limit}&offset={off}');page=[x.get('data',x) for x in d.get('data',[])];out.extend(page)
  if len(page)<limit:return out
  off+=limit;time.sleep(.15)
strings=all_rows('/projects/4/strings?branchId=244')
(B/'batch-122-live-branch-strings.json').write_text(json.dumps(strings,ensure_ascii=False,indent=2)+'\n')
print('source strings fetched',len(strings),flush=True)
translations=all_rows('/projects/4/translations?languageId=sv&fileId=2371')
(B/'batch-122-live-file-translations.json').write_text(json.dumps(translations,ensure_ascii=False,indent=2)+'\n')
print('translations fetched',len(translations),flush=True)
byid={}
for t in translations:byid.setdefault(t.get('stringId'),[]).append(t)
source=[s for s in strings if s.get('fileId')==2371]
missing=[s for s in source if not byid.get(s['id'])]
print(json.dumps({'fileStrings':len(source),'translationEntries':len(translations),'currentlyMissing':len(missing),'next32':[{'id':s['id'],'identifier':s.get('identifier'),'text':s.get('text'),'context':s.get('context'),'hasPlurals':s.get('hasPlurals')} for s in sorted(missing,key=lambda x:x['id'])[:32]]},ensure_ascii=False,indent=2),flush=True)
