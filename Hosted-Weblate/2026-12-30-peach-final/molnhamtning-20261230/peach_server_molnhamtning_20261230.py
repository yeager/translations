from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-molnhamtning-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238906079: 'CloudDrive2-token ger bara åtkomst till {{root}} och {{path}} ligger utanför den katalogen. Välj en målkatalog under den.', 238906083: 'Ingen CloudDrive2-adress är angiven ännu. Använd Kontrollera i Inställningar för att identifiera porten på enheten och spara sedan.', 238906087: 'Fjärrtjänsten avvisade uppgiften. 115 rapporterade att molnhämtningen misslyckades, troligen för att ingen delar filen eller för att resursen nekades.', 238906525: 'Bildens fullständiga storlek stämde inte med förhandskontrollen: {{count}}', 238906526: 'Fullständiga hämtningar misslyckades: {{count}}', 238906529: 'Förfrågningar om bildhuvuden misslyckades: {{count}}', 238906532: 'Automatisk sökning efter Instagram-avatarer behöver fortfarande verifieras i en separat inloggad session', 238906535: 'Omslaget på enheten är {{localWidth}} × {{localHeight}} och det bästa omslaget från källorna är {{width}} × {{height}}. Det lokala omslaget behålls eftersom inget större eller bättre hittades.', 238906536: 'Omslaget på enheten är {{localWidth}} × {{localHeight}} och det bästa omslaget från källorna är {{width}} × {{height}}. Det lokala omslaget behölls. Vissa källor kunde inte nås, så jämförelsen blev inte fullständig.'}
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
