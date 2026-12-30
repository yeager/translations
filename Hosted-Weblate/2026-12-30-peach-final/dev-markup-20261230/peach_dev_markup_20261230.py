from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-dev-markup-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901889: 'Krävs när licensfilen ändrats: den nya SPDX-identifieraren, eller `NONE` om ingen finns', 238901897: '{{id}} saknar licenspost. Skriv `NOASSERTION` om den inte kan verifieras eller `NONE` om kodförrådet saknar licensfil.', 238901003: 'Granska `entity_link` i hela databasen och skapa en plan för rättningar som kan bekräftas.\n\nPå en skådespelerskas profilsida öppnade användaren en officiell länk som ledde till byråns fullständiga modellista. Länken gav 200, hade bilder och tillhörde verkligen byrån. Inget såg fel ut från servern. Begäran var\n”kontrollera alla och rätta dem”, så skriptet väljer inte enskilda länkar utan granskar hela databasen efter form.\n\n## Fyra slags problem, som hanteras olika\n\n- **Katalogsidor**: länken leder till nivån ”vilka finns här?”. Rättningen är att hitta personens egen sida i webbplatsens index.\n- **Söksidor**: de lämnar åt webbplatsens sökning att gissa vem personen är. Bara när databasen har webbplatsens ID ersätts länken med direktlänken. Utan ID markeras den\n`保留检索页` för användaren, och **ingen direkt-URL byggs från namnet**. En konstruerad URL som ger 404 är det bättre fallet. En som öppnar någon annan är det verkliga problemet.\n- **Vanlig http**: uppgraderas när webbplatsen erbjuder https.\n- **Oavkodade HTML-entiteter**: `model.php?alias=x&amp;id=176` kom från sidkällan tillsammans med `&amp;`, så servern får en parameter som heter `amp;id` och `id` går förlorat.\n\nFlera länkar till samma webbplats för samma entitet rapporteras bara. De kan vara två konton för samma person\neller så kan en tillhöra någon annan. En människa måste\ntitta och skriptet ska inte välja vilken som raderas.\n\n## Kontrollen som varje ny URL måste klara\n\nDen nya URL:en måste ge 200 **och** sidtiteln måste identifiera personen. Titelkontrollen får inte hoppas över.\nListsidor ger också 200 och annars skulle en omgång personer kunna\nskrivas om till samma list-URL som alla ”öppnas utan problem”.\n\nVid enbart protokollbyte eller avkodning av entiteter är gamla och nya sidan samma, och\ntiteln kanske inte innehåller personens namn (bloggtitlar är ofta avsnittsnamn). Då blir\nkontrollen ”den nya URL:ens titel är exakt samma som den gamla”, vilket är starkare underlag\nför samma sida än ett namn. Om inget stämmer skrivs `未取得` och lämnas utanför planen.\n\nAnropsbegränsning följer `peach-batch-jobs`: minst `--interval` sekunder mellan två förfrågningar till samma domän, ett tak på `--max-requests` för hela körningen och cachade hämtade\nsidor under körningen (dussintals länkar delar samma indexsida).\n'}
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
