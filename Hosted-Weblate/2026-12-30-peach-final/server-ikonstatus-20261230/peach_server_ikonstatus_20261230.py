from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-server-ikonstatus-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238907686: 'Byte av binärfil misslyckades. Det gamla ikonprogrammet öppnades oförändrat: {{error}}', 238907687: 'Byte av binärfil misslyckades och det gamla ikonprogrammet kunde inte öppnas igen: {{error}}', 238907689: 'Omstart nekad: inget entydigt källkodsbaserat ikonprogramsfönster med matchande kommandorad hittades', 238907691: 'Omstart nekad: ingen tjänstestartpunkt finns bredvid det källkodsbaserade ikonprogrammet: {{path}}', 238907692: 'Det källkodsbaserade ikonprogrammet startades om normalt och hanterar åter HTTP/HTTPS-tjänsterna', 238907702: 'Det här är inget paketerat ikonprogram. Källkoden är redan aktuell.', 238907703: 'Fristående testbyggen bygger inte om ikonprogrammet. Hämta den nya versionen och ersätt programkatalogen med alla uppackade filer.', 238907704: 'Ikonprogramsbygget matchar utcheckningen ({{build}}).', 238907705: 'Utcheckningen är nyare än ikonprogramsbygget, men ändringarna är inte paketerade och programmet behöver därför inte byggas om.', 238907718: 'Koden snabbspolades framåt, men de fullständiga testerna misslyckades. Tjänsterna och ikonprogrammet startades inte om. Kontrollera loggarna.', 238907719: 'Koden snabbspolades framåt, men de fullständiga testerna blev inte klara i tid och stoppades. Tjänsterna och ikonprogrammet startades inte om. Kontrollera loggarna.', 238907721: 'Koden och de fullständiga testerna godkändes. Det här är inget paketerat ikonprogram, så öppna processen manuellt igen.', 238907723: 'Koden och testerna godkändes, men bygget av det nya ikonprogrammet misslyckades. Det gamla programmet och tjänsterna fortsätter köra.', 238907724: 'Det nya ikonprogrammet klarade inte kontrollen av de paketerade migreringsresurserna. Det gamla programmet och tjänsterna fortsätter köra.', 238907725: 'Det nya ikonprogrammet är byggt, men ersättningshjälpen är ofullständig. Det gamla programmet och tjänsterna fortsätter köra.', 238907710: '{{result}}, men {{problems}}.', 238907712: '{{message}}{{result}}'}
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
