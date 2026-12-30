from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-aliascreator-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238900685: 'Entiteten {{id}} saknas eller är inte en medverkande', 238900691: 'Lägg till en stavning för {{name}}', 238900694: 'Kommaseparerade bedömningar från CSV-kolumnen verdict. Som standard endast ok.', 238900695: 'Omgångs-ID för körningen, som skrivs in i källsträngen. En omgång kan bara återställas i sin helhet om den går att identifiera.', 238900696: 'Delen av källsträngen före @. Ange den verkliga webbplatsen när kandidaterna kommer från annat håll, exempelvis Seesaa av_name.', 238900697: '{{count}} aliasrader (bedömningar {{verdicts}}). Gransknings-CSV: {{path}}', 238900704: '  integrity_check={{integrity}}; foreign_key_check={{foreignKeys}}', 238900759: 'Användaren bekräftade att vattenstämpeln är suzuq. Filnamnen med Suzyq styrker det.', 238900761: 'Namn på en struktur- eller samlingskatalog. Det ska inte användas direkt som kreatör.', 238900767: 'Granska angivelser av kreatörer i databasen med en reparation som kan återställas', 238900768: 'Sökväg till CSV-utdata per objekt', 238900771: 'Krävs för att tillämpa reparationen: sökväg för att spara återställningsposten', 238900772: 'Återställ enligt den här reparationsposten. Kräver --apply --backup.', 238900774: 'För att tillämpa reparationen krävs --repair-plan --manifest'}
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
