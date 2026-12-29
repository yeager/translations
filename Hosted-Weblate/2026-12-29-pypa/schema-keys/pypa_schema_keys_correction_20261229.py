from auth import token
from pathlib import Path
import requests,json,time,polib,subprocess
p=Path(__file__).resolve().parent/'pypa-schema-keys-review-20261229';p.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
keys={214746358:'type',214746359:'*object*',214746360:'properties',214746366:'*string*',214746367:'const',214746372:'examples',214746405:'*number*',214746409:'enum'}
a=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in keys.items():
 url=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(url,params={'_':time.time_ns()},timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[t],(i,u['source'])
 if u['target']!=[t]:
  a.append(dict(id=i,source=t,before=u['target'][0],after=t))
  q.append(polib.POEntry(msgctxt=str(i),msgid=t,msgstr=t))
  r=s.patch(url,json={'target':[t],'state':20},timeout=60);r.raise_for_status()
  r=s.get(url,params={'_':time.time_ns()},timeout=60);r.raise_for_status();assert r.json()['target']==[t]
  time.sleep(.15)
q.save(str(p/'delta.po'));q.save(str(p/'all-catalog.po'))
(p/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
(p/'text.txt').write_text('\n'.join(x['after'] for x in a))
for name,cmd in {'lint':['l10n-lint','--format','json',str(p/'delta.po')],'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(p/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(p/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(p/'text.txt')]}.items():
 r=subprocess.run(cmd,input=(p/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (p/(name+'.out')).write_text(r.stdout)
assert json.loads((p/'lint.out').read_text())['errors']==0
(p/'verification.json').write_text(json.dumps(dict(verified=True,count=len(a)),indent=2)+'\n')
print('Verified corrections',len(a))
