from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-lanktexter-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238902078: 'Versionshöjning och versionstagg. Den enda ingången för utgåvor.\n\nEn utgåva kräver två kommandon med en manuell bekräftelse däremellan:\n\n    python scripts/release_tag.py --bump auto --apply   # höj versionen, skapa avsnittets utkast\n    #  → kontrollera formuleringarna i det nya avsnittet i `CHANGELOG.md`: de enda noteringar användarna läser\n    python scripts/release_tag.py --ship --apply        # checka in, pusha, vänta på CI, tagga,\n                                                        # peka sedan om direktlänkarna i README till den nya versionen när alla artefakter finns\n\nDet finns bara en bekräftelsepunkt. Skriptet genomdriver övriga\nkontroller. `--ship` vägrar ta med andra ändringar eller tagga före\ngodkänt Test och fortsätter där det slutade om det körs om efter\nett avbrott. Personens enda beslut är om formuleringarna är rätt.\n\nVersionsnummer ändras bara här. Varje `X.Y.Z` motsvarar en hämtningsbar artefakt,\nmedan dagliga integrerade ändringar identifieras med incheckningen (ADR-0012).\n', 238901032: 'Anpassa texten på skådespelerskors officiella länkar efter\ndomänens ägare och flytta byrånamnen till sina egna fält.\n\nVid hämtning läste `harvest_performer_links.py` 「所属事務所」 från minnano-av:s profiltabell och satte sedan namnet på\nalla officiella länkar på sidan. I profiltabellen är 「所属事務所」\noch 「公式サイト」 två separata uppgifter. 白石亚子 har T-POWERS\nsom byrå, men hennes 公式サイト är en reklamsida för en exklusiv Prestige-skådespelerska. Profilsidan visade därför\nen kontroll som talade för två företag samtidigt. Texten angav T-POWERS medan ikonen och målet var Prestige.\n\nSkriptet gör två saker:\n\n1. **Länktexten anger domänens ägare** (`peach.social_links.host_owners`).\nNamnet på domänens ägare skrivs. Bara när databasen inte känner till ägaren\nbehålls det ursprungliga namnet. Facebook och Linktree saknades tidigare i\nplattformstabellen och hamnade under officiellt. De flyttas till socialt.\n2. **Byrånamn skrivs till `entity.metadata_json.agency`**, med källa och hämtningstid.\nDet är användbar information, men den hör inte hemma i ett länknamn. Ett länknamn\nbeskriver vad som visas när man öppnar länken och kan inte ange vem hon har kontrakt med.\nSkådespelerskor byter byrå, så tiden sparas och senaste värdet skriver över det gamla.\n\nÄndringen av länktexterna kan återställas eftersom originalvärdena sparas i\ngransknings-CSV:n. Det räknas ändå som en riktig skrivning.\nSom standard skapas bara gransknings-CSV:n och bara `--apply` skriver till databasen, vilket kräver `--backup`.\n'}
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
