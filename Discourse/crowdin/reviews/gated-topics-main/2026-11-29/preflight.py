import json,os,urllib.request,time,glob
from pathlib import Path
base=Path('reviews/gated-topics-main/2026-11-29');props=json.load(open(base/'proposed-translations.json'));batch=Path(sorted(glob.glob('original/batches/gated-topics-preupload-current-*'))[-1]);src={x['id']:x for x in json.load(open(batch/'file-1044-strings.json'))};API='https://discourse.api.crowdin.com/api/v2';tok=os.environ['CROWDIN_TOKEN']
def get(path):
 q=urllib.request.Request(API+path,headers={'Authorization':'Bearer '+tok,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=40) as r:return json.load(r)
for p in props:
 s=get(f"/projects/198/strings/{p['stringId']}")['data']
 if s['text']!=src[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 if get(f"/projects/198/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data'):raise SystemExit('string translated since fetch '+str(p['stringId']))
 time.sleep(.3)
body=[{k:p[k] for k in ('stringId','languageId','text')} for p in props];q=urllib.request.Request(API+'/projects/198/translations/validate-qa-checks',data=json.dumps(body,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+tok,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(q,timeout=45) as r:result=json.load(r)
(base/'crowdin-qa-preflight.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print('fresh rows',len(props),'QA',json.dumps(result,ensure_ascii=False,indent=2))
