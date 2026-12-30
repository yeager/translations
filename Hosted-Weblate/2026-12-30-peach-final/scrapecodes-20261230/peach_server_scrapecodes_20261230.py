from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-scrapecodes-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901258: 'Katalog med råa ögonblicksbilder. Som standard används katalogen med tidigare ögonblicksbilder, som läses både vid återanvändning utan nätverk och vid omslagshämtning.', 238901261: 'chain: följ den officiella källkedjan efter kodens innehållstyp (standard). seesaa: fråga bara Seesaa-katalogtabellerna.', 238901263: 'Lista över genrer utan mappning. Utan filen utelämnas källornas värden utan varning.', 238901266: 'Minsta lediga utrymme i GiB på systemenheten. Kontrolleras regelbundet under körning.', 238901269: 'Tak för HTTP-anrop per wiki i omgången. Varje anrop omfattar högst 4 MiB och wikier på samma värd delar ett intervall på minst 2 sekunder.'}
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
lint=json.loads((out/'lint.out').read_text())
assert codes['msgfmt']==0 and all(i['rule']=='escaped-chars-mismatch' for i in lint['issues'] if i['severity']=='error'),codes
import re
for x in a:
 for pattern in [r'\{\{[^}]+\}\}',r'--[a-z][a-z-]+']:
  assert sorted(re.findall(pattern,x['source']))==sorted(re.findall(pattern,x['after'])),x['id']

for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['before']]
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
 time.sleep(.15)
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(a),checks=codes),indent=2)+'\n')
print('Verified',len(a),codes)
