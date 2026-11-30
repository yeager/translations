import json,os,time,urllib.request,glob
from pathlib import Path
base=Path('reviews/categories-tracking-toggle-main/2026-11-29');props=json.load(open(base/'proposed-translations.json'));batch=Path(sorted(glob.glob('original/batches/categories-tracking-toggle-preupload-current-*'))[-1]);src={x['id']:x for x in json.load(open(batch/'file-1002-strings.json'))};API='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
def get(path):
 q=urllib.request.Request(API+path,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=40) as r:return json.load(r)
for p in props:
 s=get(f"/projects/176/strings/{p['stringId']}")['data']
 if s['text']!=src[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 rows=get(f"/projects/176/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data',[])
 if rows:raise SystemExit('string is no longer missing '+str(p['stringId']))
 time.sleep(.3)
body=[{k:p[k] for k in ('stringId','languageId','text')} for p in props]
q=urllib.request.Request(API+'/projects/176/translations/validate-qa-checks',data=json.dumps(body,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+token,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(q,timeout=45) as r:result=json.load(r)
(base/'crowdin-qa-preflight.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('fresh strings',len(props),'qa findings',len(result.get('data',[])));print(json.dumps(result,ensure_ascii=False,indent=2))
