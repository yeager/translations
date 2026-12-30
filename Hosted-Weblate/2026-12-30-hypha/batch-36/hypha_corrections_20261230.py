from pathlib import Path
from auth import token
import requests,json,polib,subprocess
s=requests.Session();s.headers['Authorization']='Token '+token()
p=Path('hypha-corrections-review-20261230');p.mkdir(exist_ok=True)
changes=[
 (238791667,'Confirm login','Bekräfta inloggning','Bekräfta inloggningen'),
 (238791268,'Advisory council','Rådgivande råd','Rådgivande nämnd'),
]
q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
rows=[]
for i,src,old,new in changes:
 u=f'https://hosted.weblate.org/api/units/{i}/'
 r=s.get(u,timeout=60);r.raise_for_status();x=r.json()
 assert x['source']==[src] and x['target']==[old],(i,x['target'])
 q.append(polib.POEntry(msgctxt=str(i),msgid=src,msgstr=new));rows.append((u,x,new))
q.save(str(p/'delta.po'))
subprocess.run(['msgfmt','--check-format','-o','/dev/null',str(p/'delta.po')],check=True)
v=subprocess.run(['l10n-lint','--format','json',str(p/'delta.po')],capture_output=True,text=True)
(p/'lint.out').write_text(v.stdout);assert json.loads(v.stdout)['errors']==0
for name,cmd in {'svlang':['svlang','--json','check','--text',*[n for _,_,n in rows]],'hunspell':['hunspell','-d','sv_SE','-l']}.items():
 v=subprocess.run(cmd,input='\n'.join(n for _,_,n in rows) if name=='hunspell' else None,text=True,capture_output=True)
 (p/(name+'.out')).write_text(v.stdout)
report=[]
for u,x,n in rows:
 r=s.patch(u,json={'target':[n],'state':20},timeout=60);r.raise_for_status()
 r=s.get(u,timeout=60);r.raise_for_status();assert r.json()['target']==[n]
 report.append({'source':x['source'],'before':x['target'],'after':[n],'verified':True})
(p/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print('Rättelser verifierade',len(report))
