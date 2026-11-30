import json,os,time,urllib.request,glob
from pathlib import Path
b=Path('reviews/new-topic-button-main/2026-11-29');props=json.load(open(b/'proposed-translations.json'));latest=Path(sorted(glob.glob('original/batches/new-topic-button-preupload-current-*'))[-1]);src={x['id']:x for x in json.load(open(latest/'file-1088-strings.json'))};api='https://discourse.api.crowdin.com/api/v2';tok=os.environ['CROWDIN_TOKEN']
def get(path):
 q=urllib.request.Request(api+path,headers={'Authorization':'Bearer '+tok,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=40) as r:return json.load(r)
for p in props:
 s=get(f"/projects/220/strings/{p['stringId']}")['data']
 if s['text']!=src[p['stringId']]['text']:raise SystemExit('source changed '+str(p['stringId']))
 if get(f"/projects/220/translations?languageId=sv&stringId={p['stringId']}&limit=100").get('data'):raise SystemExit('string no longer missing '+str(p['stringId']))
 time.sleep(.3)
body=[{k:p[k] for k in ('stringId','languageId','text')} for p in props];q=urllib.request.Request(api+'/projects/220/translations/validate-qa-checks',data=json.dumps(body,ensure_ascii=False).encode(),method='POST',headers={'Authorization':'Bearer '+tok,'Accept':'application/json','Content-Type':'application/json'})
with urllib.request.urlopen(q,timeout=45) as r:res=json.load(r)
(b/'crowdin-qa-preflight.json').write_text(json.dumps(res,ensure_ascii=False,indent=2)+'\n');print('fresh',len(props),'qa',json.dumps(res,ensure_ascii=False,indent=2))
