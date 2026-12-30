from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-utgavor_20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238902031: '{{job}} (taggar: {{tags}}) har stått i kö i {{minutes}} minuter utan att starta. Alla körare med dessa taggar är frånkopplade eller pausade.', 238902032: '{{job}} (taggar: {{tags}}) har stått i kö i {{minutes}} minuter utan att starta. Det går inte att bekräfta om en aktiv körare har taggarna. Listan kräver underhållarbehörighet och kan utelämna delade körare. En frånkopplad eller ständigt upptagen körare ser likadan ut.', 238902036: 'Provkörningen inför utgåvan för versionsincheckningen misslyckades. Taggar inte: {{url}}', 238902037: '{{minutes}} minuter efter push saknas fortfarande provkörning av Release för {{sha}}. Kontrollera utlösarna i release.yml och kör --ship --apply igen när provkörningen har startat.', 238902038: 'Väntade {{minutes}} minuter och provkörningen inför utgåvan för {{sha}} saknar fortfarande resultat. Versionsincheckningen finns redan på master. Kör --ship --apply igen när provkörningen är klar.', 238902063: 'Maximalt antal sekunder som --ship väntar på Test-arbetsflödet. Standardvärde {{seconds}}.', 238902065: 'Checka in och pusha den färdiga arbetskopian, vänta på godkänt Test och skapa sedan taggen.', 238902066: 'När utgåvans artefakter för aktuell version är kompletta, ändra README:s hämtningslänkar till dem och pusha master', 238902067: 'Återuppta utgåvemeddelandet för en befintlig GitHub-utgåvetagg', 238902078: 'Versionshöjning och versionstagg. Den enda ingången för utgåvor.\n\nEn utgåva kräver två kommandon med en manuell bekräftelse däremellan:\n\n    python scripts/release_tag.py --bump auto --apply   # höj versionen, skapa avsnittets utkast\n    #  → kontrollera formuleringarna i det nya avsnittet i `CHANGELOG.md`: de enda noteringar användarna läser\n    python scripts/release_tag.py --ship --apply        # checka in, pusha, vänta på CI, tagga,\n                                                        # peka sedan om direktlänkarna i README till den nya versionen när alla artefakter finns\n\nDet finns bara en bekräftelsepunkt. Skriptet kräver att övriga\nkontroller klaras. `--ship` vägrar ta med andra ändringar eller tagga före\ngodkänt Test och fortsätter där det slutade om det körs om efter\nett avbrott. Användarens enda beslut är om formuleringarna är rätt.\n\nVersionsnummer ändras bara här. Varje `X.Y.Z` motsvarar en hämtningsbar artefakt,\nmedan dagliga integrerade ändringar identifieras med incheckningen (ADR-0012).\n'}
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
