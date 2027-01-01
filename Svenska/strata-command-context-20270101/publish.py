import subprocess,json,base64,re
from pathlib import Path
p=Path(__file__).parent
repo='yeager/Strata'; branch='l10n/swedish-focused-9200'; path='app/host/src/locales/sv.json'
head='1bca27508caca49d170d4e9dfe6ad1c30f2e3d21'
def gh(*args,input=None):
 return subprocess.check_output(['gh',*args],input=input)
pr=json.loads(gh('pr','view','10838','-R','Niko1221/Strata','--json','headRefOid,state,headRefName'))
assert pr['state']=='OPEN' and pr['headRefOid']==head and pr['headRefName']==branch
obj=json.loads(gh('api',f'repos/{repo}/contents/{path}?ref={head}'))
raw=base64.b64decode(obj['content']).decode()
before=json.loads(raw); changes=json.loads((p/'changes.json').read_text())
for c in changes:
 k=c['key']; assert before[k]==c['before']
 pattern=r'(?m)^  '+re.escape(json.dumps(k,ensure_ascii=False))+r': .*?(,?)$'
 line='  '+json.dumps(k,ensure_ascii=False)+': '+json.dumps(c['after'],ensure_ascii=False)+','
 raw,n=re.subn(pattern,lambda _:line,raw); assert n==1,k
after=json.loads(raw)
assert {k for k in before if before[k]!=after[k]}=={c['key'] for c in changes}
assert after==json.loads((p/'candidate.json').read_text())
payload={'message':'Preserve Swedish example filenames and clarify command input','content':base64.b64encode(raw.encode()).decode(),'sha':obj['sha'],'branch':branch}
res=json.loads(gh('api','--method','PUT',f'repos/{repo}/contents/{path}','--input','-',input=json.dumps(payload).encode()))
(p/'publication.json').write_text(json.dumps({'commit':res['commit']['sha'],'blob':res['content']['sha'],'branch':branch},indent=2)+'\n')
print('Published',res['commit']['sha'])
