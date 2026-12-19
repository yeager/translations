import json,pathlib,urllib.request,time,re,subprocess
D=pathlib.Path(__file__).parent;out=D/'source-context-new-batch-042';out.mkdir(exist_ok=True)
rows=json.loads((D/'preflight-source-new-batch-042.json').read_text());paths=set()
for row in rows:
 for rel in re.findall(r'\.\./([^:\n]+):\d+',row.get('context') or ''):paths.add('src/'+rel)
submods={'src/libraries/qtkeychain':('qownnotes/qtkeychain','ec71376ea09149da54cf42884d29abc6e2f30723'),'src/libraries/qmarkdowntextedit':('pbek/qmarkdowntextedit','1cf4547b33ab3dbb29f4cf76a3a0ecbf3f8e2a98')}
files={}
for path in sorted(paths):
 name=path.replace('/','__')
 root=pathlib.Path(path).parts
 repo='pbek/QOwnNotes';ref='v26.12.10';rel=path
 for prefix,(subrepo,subref) in submods.items():
  if path.startswith(prefix+'/'):
   repo=subrepo;ref=subref;rel=path[len(prefix)+1:];break
 url=f'https://raw.githubusercontent.com/{repo}/{ref}/{rel}'
 for n in range(5):
  try:
   with urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'l10n-review/1.0'}),timeout=60) as r:data=r.read()
   break
  except Exception:
   if n==4:raise
   time.sleep(2**n)
 (out/name).write_bytes(data);files[path]={'localFile':name,'url':url,'repository':repo,'revision':ref,'bytes':len(data)}
manifest={'checkedAt':time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime()),'qownnotesRelease':'v26.12.10','repo':'pbek/QOwnNotes','sourceFiles':files,'submoduleRevisions':{k:{'repo':v[0],'revision':v[1]} for k,v in submods.items()},'fullEnglishTSDownloadedAgain':False}
(D/'source-context-source-manifest-new-batch-042.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
(D/'source-context-submodules-new-batch-042.json').write_text(json.dumps(manifest['submoduleRevisions'],ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'sourceFiles':len(files),'paths':list(files)},ensure_ascii=False))
