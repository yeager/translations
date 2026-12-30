from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-helpguide-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238907790: 'Lägg till en katalog som enheten där Peach körs kan läsa under Inställningar → Mediebibliotek och import. Med Docker använder du sökvägen i behållaren. Öppna sedan Hantera → Datahantering → Skanning och hämtning. Välj ”Synkronisera nya filer” för nya medier.', 238907801: 'Kontrollera den faktiska datakatalogen under Inställningar → Underhåll → Diskanvändning. Behåll katalogen vid uppgradering och använd Peachs migreringsfunktion när du flyttar den. I Docker ska du bevara den beständiga volymen /data. Mediamonteringen på /media är separat. Vid byte till en ny enhet ska du bevara hela datakatalogen, inklusive databasen.', 238907802: 'Montera molnlagringen som en katalog som Peach kan läsa, exempelvis med CloudDrive2. Lägg sedan till den som mediekatalog i Peach och välj dess lagring. Peach kan också ansluta till SMB-delningar. I Docker anger du sökvägen i behållaren och kontrollerar värddatorns krav för monteringspropagering med CloudDrive2.', 238907804: 'Använd Feedback längst ned till höger för att rapportera ett problem. Ange Peach-version, installationsmetod, steg för att återskapa problemet och hela felmeddelandet. Exportera en diagnostikrapport om fler detaljer behövs. Ta bort token, kakor, databaser och signerade privata länkar innan du delar något offentligt.', 238907805: 'Om förstagångsinställningen är tom ska du öppna Peach igen på datorn där Peach körs och försöka igen. Spara eventuella felmeddelanden och anteckna hur du installerade Peach. Om du öppnade konfigurationen från en annan enhet ska du först slutföra den på datorn där Peach körs.'}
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
