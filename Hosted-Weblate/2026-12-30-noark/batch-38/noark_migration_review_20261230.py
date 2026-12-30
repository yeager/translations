from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-migration-review-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
s.mount('https://',HTTPAdapter(max_retries=Retry(total=8,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
def units(query=None):
 found={}
 url='https://hosted.weblate.org/api/translations/noark/noark5/sv/units/?page_size=100'
 while url:
  r=s.get(url,timeout=60);r.raise_for_status();j=r.json()
  found.update({u['id']:u for u in j['results'] if u['id'] in wanted})
  if set(wanted)<=found.keys():break
  url=j['next']
 assert set(wanted)<=found.keys()
 return found
translations={
238793441:'<emphasis role="strong">Strukturella krav på periodisering</emphasis>',
238793442:"Strukturella krav på periodisering",
238793443:"6.2.1",
238793444:"En arkivdel ska kunna innehålla en beskrivning i text av vilka principer som ska användas för dess periodisering.",
238793445:"6.2.2",
238793446:"En arkivdel ska innehålla referenser till eventuella föregångare och efterföljare.",
238793447:"En arkivdel som innehåller en <emphasis>aktiv period</emphasis> är öppen för all registrering. Nya mappar ska kunna knytas till arkivdelen allteftersom de skapas.",
238793448:"En arkivdel som innehåller en <emphasis>avslutad period</emphasis> är stängd för nya mappar, och befintliga mappar ska vara avslutade. En avslutad arkivdel är alltså ”låst” för nya mappar och dokument och i stort sett även för ändringar av metadata.",
238793449:"En arkivdel som innehåller en <emphasis>överlappningsperiod</emphasis> befinner sig i ett mellanstadium. Nya mappar kan inte knytas till den, men befintliga mappar kan fortfarande vara öppna. En ny registrering får läggas till en mapp i överlappningsperioden. Lösningen ska då <emphasis>automatiskt</emphasis> överföra hela mappen till den arkivdel som är efterföljare. Hela mappen med alla registreringar och tillhörande dokument byter alltså automatiskt tillhörighet från en arkivdel till en annan. Innan överlappningsperiodens status sätts till avslutad måste man kontrollera att inga öppna mappar återstår. Om det finns sådana mappar måste de antingen avslutas eller överföras manuellt till efterföljaren. Det ska gå att överföra alla öppna mappar i en samlad, automatiserad process.",
238793450:"Även om nya mappar inte får knytas till en avslutad arkivdel ska det gå att flytta avslutade mappar till en sådan arkivdel. Om ingen överlappningsperiod används, exempelvis vid periodisering av personalmappar, kan det vara lämpligt att skapa en tom arkivdel med status som avslutad period. Personalmapparna kan då flyttas dit fortlöpande när de inte längre är aktuella.",
238793451:"Flyttning av mappar till en avslutad arkivdel kan ske manuellt genom att ändra tillhörigheten till arkivdel för varje enskild mapp. Det bör också finnas en funktion för att flytta en grupp mappar till en avslutad arkivdel på en gång. Detta kan exempelvis göras för alla mappar som hittats enligt vissa kriterier.",
238793452:"Periodisering, särskilt med överlappningsperiod, är inte aktuell för alla typer av lösningar. För vanliga ärendearkivsystem är sådan funktionalitet däremot obligatorisk. För vissa räcker det med skarpa periodskiften. I sådana fall bortfaller alla krav på överlappningsperiod.",
238793453:'<emphasis role="strong">Funktionella krav på periodisering</emphasis>',
238793454:"Funktionella krav på periodisering",
238793455:"6.2.3",
238793456:"Det ska gå att knyta nyskapade mappar till en arkivdel som innehåller en aktiv arkivperiod.",
238793457:"6.2.4",
238793458:"En arkivdel som innehåller en överlappningsperiod ska vara spärrad för tillägg av nyskapade mappar. Befintliga mappar i en överlappningsperiod ska däremot vara öppna för nya registreringar.",
238793459:"6.2.5",
238793460:"Om en ny registrering läggs till en mapp som tillhör en arkivdel i en överlappningsperiod ska mappen automatiskt överföras till arkivdelens efterföljare.",
238793461:"6.2.6",
238793462:"En arkivdel som innehåller en avslutad arkivperiod ska vara spärrad för tillägg av nya mappar. Alla mappar ska vara stängda så att inte heller registreringar och dokument kan läggas till.",
238793463:"6.2.7",
238793464:"Det ska vara omöjligt att avsluta en arkivdel i en överlappningsperiod om den fortfarande innehåller öppna mappar.",
238793465:"6.2.8",
238793466:"Det ska gå att få en översikt över mappar som fortfarande är öppna i en överlappningsperiod.",
238793467:"6.2.9",
238793468:"Det ska gå att överföra öppna mappar från en arkivdel i en överlappningsperiod till arkivdelens efterföljare.",
238793469:"6.2.10",
238793470:"Det bör gå att överföra öppna mappar från en arkivdel i en samlad, automatiserad process.",
238793471:"6.2.11",
238793472:"Det ska gå att flytta avslutade mappar till en arkivdel som innehåller en avslutad period.",
238793473:"Obligatoriskt för funktionen för periodisering.",
238793474:"6.2.12",
238793475:"Om dokumenten i en arkivdel är icke-elektroniska (fysiska) ska det också gå att registrera förvaringsplatsen.",
238793476:"Migrering mellan Noark-lösningar",
238793477:"Med <emphasis>migrering</emphasis> avses i detta sammanhang flyttning av fullständiga datamängder från en teknisk plattform till en annan, en ny version eller en ny lösning, där uppgifterna så långt som möjligt ska vara oförändrade efter flyttningen.",
238793478:"Informationen som lagras i en Noark 5-lösning ska kunna exporteras eller tas ut i ett systemoberoende format. Exporten ska omfatta både arkivstrukturen, metadata och eventuellt tillhörande elektroniska dokument. Två varianter av export skiljs åt, migreringsuttag och arkivuttag.",
238793479:"Migreringsuttag ska kunna användas för migrering av data vid uppgradering till en ny version av samma lösning eller vid övergång till en annan Noark-lösning. Det bör också gå att överföra aktiva arkivdelar från ett system till ett annat, exempelvis vid organisationsförändringar. En Noark-lösning måste alltså även kunna importera data från ett migreringsuttag.",
238793480:"Migrering av data innebär att en Noark-lösning måste kunna hantera både export och import. Sådan migrering kan vara aktuell vid uppgradering till en ny version. En användare som går över till en ny Noark-lösning från en annan leverantör ska kunna överföra sina gamla data till den nya lösningen utan problem. Det bör också gå att importera delar av data från en lösning till en annan som redan används. Det kan vara aktuellt vid omorganisationer där exempelvis delar av ett organs ansvarsområde överförs till ett annat organ.",
238793481:"Om en eller flera arkivdelar flyttas från en lösning till en annan behövs ett avtal som reglerar det faktiska innehållet i migreringsuttaget, med hänsyn till eventuella skillnader mellan lösningarna.",
238793482:'<emphasis role="strong">Krav på migrering mellan Noark-lösningar</emphasis>',
}
wanted=set(translations);current=units()
translations={i:t for i,t in translations.items() if i in current and current[i]['state']==0 and not any(current[i]['target'])}
wanted=set(translations)
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 u=current[i]
 assert len(u['source'])==len(u['target'])==1
 if u['target']==[t]:continue
 audit.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,state=u['state'],url=u['url']))
 q.append(polib.POEntry(msgctxt=str(i),msgid=u['source'][0],msgstr=t))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
print('Prepared',len(audit),codes,flush=True)
if '--submit' not in sys.argv:sys.exit()
fresh=units()
for x in audit:
 u=fresh[x['id']]
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.15)
time.sleep(2)
wanted={x['id'] for x in audit}
checked=units()
for x in audit:
 assert checked[x['id']]['target']==[x['after']],x['id']
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
