from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-dev-sprakkontroll-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
replacements={238900313: [('Dela en aliasscell med flera artistnamn till en person med flera namn.', 'Dela upp ett aliasfält med flera artistnamn i flera namn för samma person.')], 238902273: [('Det eller de två koder, prefix eller taggar som själva problemet behöver är okej.', 'Det går bra att ange ett eller två nummer, prefix eller taggar som behövs för själva problemet.')], 238900110: [("sammandragningar med apostrof ('Couldn't', 'Year's')", "sammandragningar med apostrof (`Couldn't`, `Year's`)"), ("förkortningar med versaler ('POV', 'CIM')", 'förkortningar med versaler (`POV`, `CIM`)'), ("('SPANKPH6', 'ASMR4K')", '(`SPANKPH6`, `ASMR4K`)'), ("('xvideos.com_abcdefgh')", '(`xvideos.com_abcdefgh`)'), ("('ph5f8a9bcdef12345')", '(`ph5f8a9bcdef12345`)'), ("('withсum')", '(`withсum`)'), ('--recompute-batch', '`--recompute-batch`'), ('--apply --review-csv', '`--apply --review-csv`')]}
fix={}
for i,pairs in replacements.items():
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status()
 t=r.json()['target'][0]
 for old,new in pairs:
  assert old in t,(i,old)
  t=t.replace(old,new)
 fix[i]=t
import re
fix[238902273]=fix[238902273].replace('<reason>','<理由>')
t=fix[238902273]
t,n=re.subn(r'(?<!\n)\n(?=[A-Za-zÅÄÖåäö])',' ',t,count=4)
assert n==4
fix[238902273]=t
t=fix[238900110]
for old,new in [('Följande delas','\nFöljande delas'),('webbdomäner och','\nwebbdomäner och'),('Ord med kyrilliska','\nOrd med kyrilliska'),('Varje ursprungligt namn','\nVarje ursprungligt namn')]:
 assert old in t
 t=t.replace(old,new,1)
fix[238900110]=t
a=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in fix.items():
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json();assert u['state']==20
 a.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,url=u['url'],state=u['state']))
 q.append(polib.POEntry(msgctxt=str(i),msgid=u['source'][0],msgstr=t))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in a))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['before']]
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
 time.sleep(.15)
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(a),checks=codes),indent=2)+'\n')
print('Verified',len(a),codes)
