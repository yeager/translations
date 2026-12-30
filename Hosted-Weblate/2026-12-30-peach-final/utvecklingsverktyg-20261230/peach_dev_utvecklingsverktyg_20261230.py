from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-utvecklingsverktyg-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901071: 'Tillhörighetssträng att återställa, exakt som den registrerades vid skrivningen', 238901075: ' - verifierat byte {{key}} återställer {{restores}}, redan ändrade {{changed}}', 238901083: ' - ny profil {{name}} {{sources}} källor {{batch}}', 238901084: ' - påstående {{entity}} {{facet}}={{value}} {{source}}', 238901092: ' - person med förvanskat namn {{table}} {{id}} {{label}} {{batch}}', 238901669: 'Leverera genom att pusha arbetsgrenen, öppna en leverans-PR och kontrollera CI för aktuell incheckning. När den är redo kör samordnaren integrate.', 238901681: 'Kör --all-open --apply igen. Redan övertagna PR:er hoppas över.', 238901682: 'Efter push till master, slutför var och en:', 238901693: 'Ta in Dependabot-uppgraderingar av manifest i en lokal gren och bygg om härledda artefakter. Som standard listas bara planen. --apply checkar in ändringarna.', 238901100: 'Återställ en hel omgång automatiskt inskrivna resultat (ADR-0052).\n\nVilka skrivningar som känns igen, hur de återställs och vad som lämnas orört finns i `peach.auto_landing_revert` och används även av\ngranskningssidans ”Automatiskt skrivna metadata” (ADR-0141). Skriptet\nhanterar bara kommandoradsargument, utskrift av planen och säkerhetskopior.\n\n    revert_auto_landing.py --source auto:follow-creator\n    revert_auto_landing.py --source auto:performer-alias\n    revert_auto_landing.py --source auto:performer-alias --batch auto:performer-alias@812\n    revert_auto_landing.py --source auto:performer-profile\n    revert_auto_landing.py --source script:creator-identity-wiki\n    revert_auto_landing.py --source auto:sample-images\n    revert_auto_landing.py --source auto:seed --batch auto:seed@2026-09-25\n    revert_auto_landing.py --source adr-0079-fc2-descriptive-performer\n    revert_auto_landing.py --source auto:metadata-tags\n    revert_auto_landing.py --source adr-0139-official-replaces-verified\n    revert_auto_landing.py --source auto:vanished-reattach --batch auto:vanished-reattach@3\n    revert_auto_landing.py --source auto:want-acquired\n    revert_auto_landing.py --source auto:western-artwork --batch auto:western-artwork@20261008T000000Z\n    revert_auto_landing.py --source upgrade:garbled-performers\n    revert_auto_landing.py --source upgrade:javdb-actor-records\n    revert_auto_landing.py --source upgrade:source-resolution-tags\n\nSom standard listas bara planen. `--apply` kräver även `--backup`,\noch filerna raderas efter databasposterna under samma körning.\n'}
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
