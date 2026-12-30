from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-entitetslankar-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238900987: 'Granskningstabell för hela databasen, med en rad per problem och länk', 238901211: 'efter kanoniskt namn', 238901214: 'Finns redan. Etiketten anpassades till granskningslistan (lagrad etikett: ”{{label}}”)', 238901226: 'Med --prune-dead: kontrollera bara officiella länkar för skådespelerskor som har slutat arbeta', 238901240: '[warn] Nåbarhetskontrollen hoppades över. Onåbara adresser skrivs till databasen som de är.', 238901247: 'Etiketter ändrade', 238901251: 'Installera granskade entitetslänkar i databasens `entity_link`.\n\nSkriptet återställer en bruten del av arbetsflödet. Tabellen `entity_link`, kontraktet `links` i `q_entity`, visningen av webbplatsikoner på profilsidor och spärren mot att klicka på känsliga\nkällor infördes redan 2026-08. Det som saknades var hur granskade resultat kommer\nin i databasen. Därför hade 8 178 entiteter bara 5 länkar, och inget av de\n14 kontonamnen i `studio-x-handles.csv` som en person bekräftat genom att titta på bilder hade fått effekt. De var hämtade och granskade men saknade\ninstallationsväg. Det är fjärde gången samma mönster förekommer i kodförrådet.\n`creator_tags`, `studio_logos` och `performer_avatars` hade var sitt fall.\n\nSom standard görs en provkörning som bara skriver ut planen. `--apply` kräver även `--backup` eftersom databasen\nskrivs. Skrivningarna är idempotenta (`UNIQUE(entity_id,url)`), så en ny körning skapar inga dubbla rader.\n'}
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
