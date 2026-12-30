from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-filorganisering-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238900163: 'Grupperad efter känd tillhörighet i en blandad katalog: {{owner}}', 238900168: 'Tillhörigheten är tydlig, men katalogen innehåller blandat material, namnet är otydligt eller sökvägen är för lång. Lämnas på plats.', 238900178: 'Sökvägarnas tillstånd stämmer inte överens vid återställningen', 238900180: 'Katalogen som behövs för återställningen hittades inte', 238900182: 'Målfilerna från den bekräftade omgången hittades inte', 238900184: 'Databasen ändrades även på andra sätt sedan omgången avbröts', 238900189: 'Kataloger som är symboliska länkar godtas inte', 238900201: 'Den mellanliggande sökvägen vid sammanföring av kataloger behöver granskas separat', 238900202: 'Den mellanliggande sökvägen vid namnbyte inom samma överordnade katalog krockar eller ligger utanför tillåtet område', 238900203: 'Databasändringarna har bekräftats, men kvittot kunde inte sparas. Filerna lämnas där de är för kontroll vid nästa körning.', 238900205: 'Kontrollen av antalet databasposter eller databasens integritet misslyckades efter katalogåtgärderna', 238900211: 'Omgången som ska ångras omfattar åtgärder på {{locations}}, där namnbyten på monteringen inte kan verifieras i molnet. Ångra PikPak via den officiella kanalen med --location pikpak --pikpak-webdav.'}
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
