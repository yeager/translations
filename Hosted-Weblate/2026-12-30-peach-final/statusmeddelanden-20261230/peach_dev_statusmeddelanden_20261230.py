from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-statusmeddelanden-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901975: '<!-- Skapad av scripts/job_status.py. Redigera inte manuellt. Siffrorna beräknas från databasen och artefakterna -->', 238901977: '- Senaste automatiska överlämning: tillståndsfilen kan inte läsas. Antalen i databasen beräknades ändå om.', 238901979: '- Väntar på bildruteextraktion (klara / saknar längd, behöver mätas / totalt):', 238902259: 'Texten som ska publiceras på GitHub listar biblioteksdetaljer från det lokala registret ({{findings}}). Enligt peach-issue-delivery ska du beskriva vad en regel gör genom typ och kvalitativt resultat och bara behålla ett eller två exempel som problemet behöver.', 238902263: 'Läs JSON-data för en PreToolUse-hook från standardindata', 238901980: '  Referens för dataåtgång vid bildruteextraktion (uppmätt 2026-08-15): PikPak via proxyn, 9 bildrutor 163 MB / 13,7 s. Direkt 30,5 MB / 64,2 s, cirka 4,7 gånger långsammare men cirka 5 gånger mindre data och ingen proxybudget. Full extraktion är cirka 773 GB via proxy. Stickprov på 88 kontaktkartor fördelade efter kreatör är cirka 2,7 GB med direktanslutning. En kontaktkarta från 115 med direktanslutning är cirka 285 MB.', 238902273: 'Kontrollera två saker innan texten publiceras. Den får inte innehålla uppräkningar av samlingsdetaljer eller interna termer som externa läsare inte kan förstå.\n\nPR:er, ärenden, kommentarer och incheckningsmeddelanden är offentliga på GitHub och äldre versioner finns kvar i redigeringshistoriken. Det går bra att ange ett eller två nummer, prefix eller taggar som behövs för själva problemet. Strängar med uppräknade koder, personnamn eller titelfragment från databasen blockeras. Kontrollen läser bara den lokala databasen (SQLite `mode=ro`).\nKodförrådet innehåller inga samlingsdata och datorer utan databas, exempelvis CI och andra bidragsgivare, godkänns alltid.\n\nLäsare av PR:er, ärenden och kommentarer är bidragsgivare och användare.\nObjektnummer från återkopplingssammanfattningar, omgångsnummer,\nrundor, relativa uttryck som inte säger vad de syftar på, exempelvis ”återstående moduler” eller ”översta PR:n”, och lokala\nleveransuttryck (arbetskatalog, `ready`-utdata och liknande) betyder\ninget för dem. Se `insider_terms`. Den här delen läser inte databasen\noch kontrollerar inte heller incheckningsmeddelanden. Incheckningar som ändrar skript för arbetskataloger måste naturligt nämna dem.\n\nNär det verkligen behövs, skriv en rad `peach-public-text: <skäl>` i brödtexten för att släppa igenom texten.\n\nAnvändning:\n    python scripts/check_public_text.py FILE...      # kontrollera filer, `-` läser standardindata\n    python scripts/check_public_text.py --hook-event # Claudes PreToolUse-hook, blockerar gh-publicering\n'}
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
