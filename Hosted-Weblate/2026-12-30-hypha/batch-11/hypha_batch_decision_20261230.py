from pathlib import Path
import requests,json,polib,subprocess
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
p=Path('hypha-batch-decision-review-20261230');p.mkdir(exist_ok=True)
u='https://hosted.weblate.org/api/units/238790220/'
r=s.get(u,timeout=60);r.raise_for_status();x=r.json()
target=['Avgör %(submission_count)s ansökan som ”%(action_name)s”','Avgör %(submission_count)s ansökningar som ”%(action_name)s”']
q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);'}
q.append(polib.POEntry(msgid=x['source'][0],msgid_plural=x['source'][1],msgstr_plural={0:target[0],1:target[1]}))
q.save(str(p/'delta.po'))
subprocess.run(['msgfmt','--check-format','-o','/dev/null',str(p/'delta.po')],check=True)
v=subprocess.run(['l10n-lint','--format','json',str(p/'delta.po')],capture_output=True,text=True)
(p/'lint.out').write_text(v.stdout);assert json.loads(v.stdout)['errors']==0
for name,cmd in {'svlang':['svlang','--json','check','--text',*target],'hunspell':['hunspell','-d','sv_SE','-l']}.items():
 v=subprocess.run(cmd,input='\n'.join(target) if name=='hunspell' else None,text=True,capture_output=True)
 (p/(name+'.out')).write_text(v.stdout)
assert x['state']==0 and not any(x['target'])
r=s.patch(u,json={'target':target,'state':20},timeout=60);r.raise_for_status()
r=s.get(u,timeout=60);r.raise_for_status();y=r.json();assert y['target']==target and y['state']==20,(y['target'],target)
(p/'verification.json').write_text(json.dumps({'source':x['source'],'target':y['target'],'verified':True},ensure_ascii=False,indent=2)+'\n')
print('Plural verified')
