import json,os,time,urllib.request,urllib.error
A='https://discourse.api.crowdin.com/api/v2';T=os.environ['CROWDIN_TOKEN'];B='reviews/discourse-release/2026-11-30'
def req(path,method='GET',body=None):
 data=None if body is None else json.dumps(body,ensure_ascii=False).encode();q=urllib.request.Request(A+path,data=data,method=method,headers={'Authorization':'Bearer '+T,'Accept':'application/json','Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
p=json.load(open(B+'/batch-095-proposed.json'));x=next(x for x in p if x['stringId']==201813);old=x['text'];x['text']=old.replace('de tre första','de första 3');json.dump(p,open(B+'/batch-095-proposed.json','w'),ensure_ascii=False,indent=2)
r=req('/projects/4/translations','POST',{'stringId':201813,'languageId':'sv','text':x['text']})['data'];assert r.get('id') and r['text']==x['text']
json.dump({'stringId':201813,'priorText':old,'newText':x['text'],'translationId':r['id'],'readback':r['text'],'note':'Crowdin DELETE returned 403 for prior proposal in earlier batch pattern; new corrected proposal submitted without approval.'},open(B+'/batch-095-number-correction.json','w'),ensure_ascii=False,indent=2)
# read all translations for the string
q=req('/projects/4/translations?languageId=sv&stringId=201813')
json.dump(q,open(B+'/batch-095-number-correction-readback.json','w'),ensure_ascii=False,indent=2)
print(json.dumps({'translationId':r['id'],'readback':r['text'],'translationCount':len(q.get('data',[]))},ensure_ascii=False))
