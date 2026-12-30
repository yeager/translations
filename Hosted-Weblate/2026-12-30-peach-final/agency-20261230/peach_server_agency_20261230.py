from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-agency-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901314: '{{candidate}} pekar på ”{{shown}}” (production={{found}}), inte på den här byrån', 238901323: '{{agency}} hittades inte: {{note}}', 238901325: 'Samla bara in dessa byråer, angivna med canonical_name', 238901326: 'Registrera även varje namn i medlemslistan som saknas i databasen i granskningsfilen', 238901327: 'Högsta antal kända medlemmar att fråga vid uppslagning av webbplatsens ID', 238901332: 'Fyll i byråmedlemskap från minnano-av:s byrålistor. Vem som tillhör en byrå, inte bara vilken byrå en person tillhör.\n\nAlla 200 medlemskap i databasen kommer från raden 「所属事務所」\npå skådespelerskornas sidor, som hämtats en person i taget. Den\nvägen når bara personer som redan tillfrågats. `harvest_performer_links.py` använder som standard `--min-assets 3`,\nså bara 200 av 559 medverkande har tillfrågats. Resten saknar ännu medlemskap. Byråsidans lista över medverkande\nmåste besvara den omvända frågan. Just nu visar den bara de tillfrågade, så en byrå kan se ut att ha tre personer.\n\nListsidan besvarar den omvända frågan. `actress_list.php?production=<id>` listar 30 personer per sida och dess JSON-LD innehåller byråns totala\nantal (マインズ: 249, uppmätt 2026-09-05). Att hämta en byrå i taget kräver ungefär hundra gånger färre anrop än att fråga person för person.\n\n**ID:t kan bara hämtas via en person.** Webbplatsen saknar byråindex. ID:t finns bara i den interna länken i cellen 「所属事務所」 på\nen skådespelerskas sida. Därför söks först kända medlemmar upp,\nderas sidor öppnas, ID:t läses och namnet i cellen kontrolleras\nmot byrån. En koppling enbart utifrån ett nummer skulle göra ett fel osynligt i granskningsfilen. Om det inte kan bekräftas\nregistreras 「未取得」 (inte hämtat). Ingen gissning görs. ID:t skrivs\ntill `entity_external_ref` så att nästa körning slipper fråga igen.\n\n**Namnen i listan måste matchas mot databasen.** En medverkandes huvudnamn kan vara på förenklad kinesiska\n(`凉森玲梦`) och den japanska stavningen finnas i `entity_alias` (`涼森れむ`). Därför måste även alias matchas.\nNamn utan träff registreras som 「不在库」 (saknas i biblioteket). Det är personer byrån har men vi saknar och\ninget fel. En stavning som matchar två personer\nregistreras som 「重名」 (dubbelt namn) för manuell bedömning.\n\n**Personer som redan har medlemskap lämnas orörda.** Primärnyckeln i `entity_membership`\nligger på medlemssidan, så en person har bara ett aktuellt medlemskap. Om listan anger\nA och databasen B är det antingen en övergång eller ett hämtningsfel. Båda kräver mänsklig\nbedömning. Det registreras som 「另有归属」 (annat medlemskap) och `--apply` rör det inte.\n\nSom standard görs en provkörning som bara skapar gransknings-CSV:n.\n`--apply` kräver även `--backup` eftersom databasen skrivs.\n'}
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
