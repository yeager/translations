import json,re,subprocess,polib
from collections import Counter
d=json.load(open('abstract-current-diff-412.json'))
old={e.msgctxt:(e.msgid,e.msgstr) for e in polib.pofile('abstract-results-complete-local.po')}
u=json.load(open('abstract-new-412-manifest.json'))
sv=open('abstract-new-412-sv.txt').read().splitlines()
assert len(u)==len(sv)
trans=dict(zip(u,sv))
result={}
for k,s in d['source'].items():
 if k not in d['needed']: t=old[k][1]; assert old[k][0]==s
 elif k in d['reused']: t=d['reused'][k]
 else: t=trans[s]
 assert t and Counter(re.findall(r'\{\{[^{}]+\}\}',s))==Counter(re.findall(r'\{\{[^{}]+\}\}',t)),k
 result[k]=t
raw=json.loads(subprocess.check_output(['git','-C','/tmp/abstract-current-review-412','show','HEAD:locales/en/apresults.json']))
def localize(x,p=''):
 if isinstance(x,dict): return {k:localize(v,p+'.'+k if p else k) for k,v in x.items()}
 return result[p]
out=localize(raw)
json.dump(out,open('abstract-results-upstream-412.json','w'),ensure_ascii=False,indent=2)
po=polib.POFile(); po.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8'}
for k,s in d['source'].items(): po.append(polib.POEntry(msgctxt=k,msgid=s,msgstr=result[k]))
po.save('abstract-results-upstream-412.po')
print('verified',len(result))
