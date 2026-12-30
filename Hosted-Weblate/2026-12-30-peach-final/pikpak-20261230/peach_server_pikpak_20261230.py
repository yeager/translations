from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-pikpak-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238905421: 'PikPak returnerade ett oväntat svar (task saknas i svaret när uppgiften skickas). API:et kan ha ändrats. Tills vidare kan du kopiera magnetlänken och lägga till den manuellt', 238905423: 'PikPak returnerade ett oväntat svar (uppgiftsfas {{phase}}). API:et kan ha ändrats. Tills vidare kan du kopiera magnetlänken och lägga till den manuellt', 238905424: 'PikPak returnerade ett oväntat svar (uppgiftsfasen är tom). API:et kan ha ändrats. Tills vidare kan du kopiera magnetlänken och lägga till den manuellt', 238905427: 'PikPaks webbklient-ID är {{client}} och Peach saknar signeringskonstanter för det, så molnhämtningar kan inte skickas. Tills vidare kan du kopiera magnetlänken och lägga till den manuellt', 238905428: 'PikPak avvisade webbklientens signatur för förfrågan: {{description}} ({{code}}). Webbklientens signeringskonstanter kan ha ändrats. Tills vidare kan du kopiera magnetlänken och lägga till den manuellt', 238905431: 'PikPak nekade förnyelse av token för webbinloggningen: {{description}} ({{code}}). Klicka på Logga in med webbläsare i inställningarna för att logga in igen', 238905436: 'Otillräcklig kvot för molnhämtningar eller otillräckligt lagringsutrymme i PikPak: {{description}} ({{code}})'}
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
