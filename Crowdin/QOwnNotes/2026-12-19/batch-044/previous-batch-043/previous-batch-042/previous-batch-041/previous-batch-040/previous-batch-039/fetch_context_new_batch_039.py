import json,pathlib,urllib.request,time,re
D=pathlib.Path(__file__).parent; out=D/'source-context-new-batch-039';out.mkdir(exist_ok=True)
rows=json.loads((D/'preflight-source-new-batch-039.json').read_text());paths=set()
for row in rows:
 for rel in re.findall(r'\.\./([^:\n]+):\d+',row.get('context') or ''): paths.add('src/'+rel)
files={}
for path in sorted(paths):
 name=path.replace('/','__');url=f'https://raw.githubusercontent.com/pbek/QOwnNotes/v26.12.10/{path}'
 for n in range(5):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'l10n-review/1.0'}),timeout=60) as r:data=r.read()
   break
  except Exception:
   if n==4: raise
   time.sleep(2**n)
 (out/name).write_bytes(data);files[path]={'localFile':name,'url':url,'bytes':len(data)}
manifest={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'qownnotesRelease':'v26.12.10','repo':'pbek/QOwnNotes','sourceFiles':files,'fullEnglishTSDownloadedAgain':False}
(D/'source-context-source-manifest-new-batch-039.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourceFiles':len(files),'paths':list(files)},ensure_ascii=False))
