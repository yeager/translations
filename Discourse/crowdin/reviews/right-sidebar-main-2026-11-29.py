import os,json,time,urllib.request
p='https://discourse.api.crowdin.com/api/v2';token=os.environ['CROWDIN_TOKEN']
for r in json.load(open('original/batches/right-sidebar-current-20261129-122831/file-691-strings.json')):
 url=f"{p}/projects/151/translations?languageId=sv&stringId={r['id']}&limit=100"
 q=urllib.request.Request(url,headers={'Authorization':'Bearer '+token,'Accept':'application/json'})
 with urllib.request.urlopen(q,timeout=30) as x:rows=json.load(x).get('data',[])
 print(r['id'],r['identifier'],[(y.get('id'),y.get('text')) for z in rows for y in [z.get('data',z)]])
 time.sleep(.25)
