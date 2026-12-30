from pathlib import Path
import requests,json,polib,subprocess
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
p=Path('hypha-duration-review-20261230');p.mkdir(exist_ok=True)
q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv','Plural-Forms':'nplurals=2; plural=(n != 1);'}
rows=[]
for i,one,other in [(238790299,'{} dag','{} dagar'),(238790300,'{} vecka','{} veckor'),(238790301,'{} månad','{} månader')]:
 u=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(u,timeout=60);r.raise_for_status();x=r.json()
 assert x['state']==0 and not any(x['target']) and len(x['source'])==2
 q.append(polib.POEntry(msgctxt=str(i),msgid=x['source'][0],msgid_plural=x['source'][1],msgstr_plural={0:one,1:other}))
 rows.append((u,x,[one,other]))
q.save(str(p/'delta.po'))
subprocess.run(['msgfmt','--check-format','-o','/dev/null',str(p/'delta.po')],check=True)
v=subprocess.run(['l10n-lint','--format','json',str(p/'delta.po')],capture_output=True,text=True)
(p/'lint.out').write_text(v.stdout);assert json.loads(v.stdout)['errors']==0
for name,cmd in {'svlang':['svlang','--json','check','--text',*[t for _,_,ts in rows for t in ts]],'hunspell':['hunspell','-d','sv_SE','-l']}.items():
 v=subprocess.run(cmd,input='\n'.join(t for _,_,ts in rows for t in ts) if name=='hunspell' else None,text=True,capture_output=True)
 (p/(name+'.out')).write_text(v.stdout)
report=[]
for u,x,t in rows:
 r=s.patch(u,json={'target':t,'state':20},timeout=60);r.raise_for_status()
 r=s.get(u,timeout=60);r.raise_for_status();assert r.json()['target']==t
 report.append({'source':x['source'],'target':t,'verified':True})
(p/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Verified',len(report))
