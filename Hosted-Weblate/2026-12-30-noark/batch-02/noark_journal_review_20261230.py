from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-journal-review-20261230';out.mkdir(exist_ok=True)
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
238792071:"Följande kriterier måste alla vara uppfyllda för att en handling ska omfattas av skyldigheten att journalföra den, se 9 § i den norska arkivförordningen.",
238792072:'<emphasis role="strong">Det är en ärendehandling för organet enligt definitionen i 4 § i den norska offentlighetslagen.</emphasis>',
238792073:"Ärendehandlingar är handlingar som har kommit in till eller lagts fram för organet, eller som organet självt har upprättat och som rör organets ansvarsområde eller verksamhet. Handlingen anses vara upprättad när den har skickats ut från organet eller, om detta inte sker, när den har färdigställts.",
238792074:'<emphasis role="strong">Handlingen ingår i en korrespondens, det vill säga att den har kommit in till eller skickats ut från organet.</emphasis>',
238792075:"Detta gäller i princip allt informationsutbyte mellan organet och externa parter, även information som endast har gjorts tillgänglig för organet genom exempelvis en portallösning. För interna handlingar, det vill säga information som inte har utbytts med externa parter, avgör organet självt om de ska journalföras. Vissa interna handlingar måste dock journalföras, exempelvis handlingar som innehåller det slutliga avgörandet i ett ärende, allmänna riktlinjer för organets ärendehantering och prejudikatkort. Interna handlingar kan ändå omfattas av arkiveringsskyldigheten, se nedan.",
238792076:'<emphasis role="strong">Handlingen har behandlats eller behandlas i ett ärende</emphasis>',
238792077:"I arkivförordningen från 1998 var kriteriet att handlingen skulle vara ”föremål för ärendehantering”, medan arkivförordningen från 2017 säger ”har behandlats eller behandlas i ett ärende”. Ändringen är enbart språklig och innebär ingen ändring av kravet.",
238792078:'Det finns inga förarbeten som närmare behandlar hur kriteriet för ärendehantering i arkivförordningen ska förstås, men riksarkivarien har generellt utgått från att det krävs mycket lite övervägande innan något får karaktär av ärendehantering.<placeholder type="footnote" id="0"/>',
238792079:'<emphasis role="strong">Handlingen måste ha värde som dokumentation för organet.</emphasis>',
238792080:"En handlings värde som dokumentation handlar om att den i efterhand ska kunna användas för att få fram information om och bevis för vad som har hänt. Förordningen säger ingenting om hur länge dokumentationsvärdet ska bestå. Det räcker att det finns ett dokumentationsvärde från början.",
238792081:"Journalföring infördes i den dansk-norska förvaltningen genom en kunglig resolution 1740. Syftet var att skapa bättre ordning i statens arkiv och därigenom skydda statens intressen. Kronologi var huvudprincipen, och 1814 valdes journalföring som registrerings- och arkivsystem för den norska centralförvaltningen.",
238792082:"Journalföring innebär att organet systematiskt och fortlöpande registrerar eller loggar uppgifter om inkommande och utgående handlingar i ärendehanteringen. Införandet i journalen dokumenterar bland annat när handlingen registrerades (journalföringsdatum), vilket ärende den tillhör (ärendenummer), handlingens plats i ärendet (handlingens nummer i ärendet), vem som har skickat och/eller tagit emot handlingen, uppgifter om ärendet och handlingens innehåll samt handlingens datering. Uppgifterna dokumenterar transaktionen, det vill säga mottagandet eller försändelsen. Journalen innehåller också uppgifter om klassificering, vilken verksamhetsprocess handlingen tillhör, och uppföljningen av handlingens behandling.",
238792083:"Journalföring ska därmed fungera som ett instrument för att kontrollera och styra uppföljning och arkivering av handlingar i ärenden. Journalen ger en kronologisk översikt över det som behandlades i verksamheten och dokumenterar behandlingens ordningsföljd. Den kan vara en viktig källa för granskningskommissioner och användas som bevis i rättegångar. Journalen dokumenterar när verksamheten fick information och när den förmedlade eller tillgängliggjorde information, synpunkter eller beslut.",
238792084:"En förutsättning för journalens trovärdighet är att all dokumentation som omfattas av journalföringsskyldighet rutinmässigt och systematiskt registreras och att journalen är den främsta informationskällan om verksamhetens aktiviteter. Den måste också kunna knyta handlingarna till de aktiviteter som skapade dem genom klassificeringen. De registrerade handlingarna måste skyddas mot obehöriga ändringar och raderingar i arkivsystemet.",
238792085:"Journalen är alltså ett kronologiskt register över handlingar som finns i arkivet och ett viktigt verktyg för att hitta dem. I pappersarkiv var journalen skild från arkivet. Inkommande handlingar registrerades i journalen vid mottagandet, innan de skickades för ärendehantering, och arkiverades först när ärendehanteringen hade avslutats. I digitala arkiv registreras handlingarna vanligen direkt i arkivet, det vill säga arkivsystemet. Journalen är en rapport, en transaktionslogg, som tas fram utifrån metadata i arkivsystemet.",
238792086:"Genom offentlighetslagen från 1970 infördes en rätt att ta del av förvaltningens journaler. När arkivförordningen utarbetades på 1990-talet togs utkast till bestämmelser om journalföring fram parallellt med stortingsmeddelandet om offentlighetsprincipen. När Noark-standarden först kom 1984 omfattade journalregistreringen alla arkivvärdiga handlingar som skulle ingå i den interna ärendehanteringen. Arkivförordningens bestämmelser om journalföring från 1999 knöts mer direkt till offentlighetslagens ärendehandlingar. Hänsynen bakom offentlighetsprincipen fick alltså stor vikt när kriterierna för journalföringsskyldigheten utarbetades.",
238792087:"Noark och annan information som omfattas av arkiveringsskyldighet",
238792088:"Alla handlingar som journalförs ska också arkiveras. Offentliga organ har en uttrycklig skyldighet att arkivera alla handlingar som tillkommer som ett led i organets verksamhet. Detta följer av den allmänna arkivdefinitionen i 2 § i den norska arkivlagen och organets arkivansvar enligt 6 §. Arkiveringsskyldigheten är därmed mer omfattande än journalföringsskyldigheten.",
238792089:"Handlingar som omfattas av arkiveringsskyldighet ska säkras som informationskällor för nutid och framtid. Det innebär först och främst att verksamheten måste veta vad som är arkivinformation. Verksamheten ska också ha kontroll över skapande, mottagande, utbyte, underhåll och användning av arkivinformation. Det betyder kontroll över vem som får göra vad med arkivinformationen, alltså användaradministration och behörigheter, samt loggning som visar vem som har gjort vad i arkivet. Informationsinnehållet ska dessutom skyddas mot obehöriga ändringar och raderingar och vara tillgängligt för användning. När det inte längre finns grund eller behov att bevara arkivinformationen ska den avvecklas, antingen genom överföring till en arkivdepå eller genom kassation.",
238792090:"Undantagna från arkiveringsskyldigheten är de handlingar som omfattas av bestämmelserna om <emphasis>arkivbegränsning</emphasis>. Med arkivbegränsning avses att handlingar som varken har behandlats eller behandlas i ett ärende och som inte heller har dokumentationsvärde hålls utanför eller avlägsnas från arkivet. Varje organ ska fortlöpande genomföra arkivbegränsning.",
238792091:"Det är inte obligatoriskt att använda Noark-godkända system för handlingar som enbart omfattas av arkiveringsskyldighet och inte samtidigt av journalföringsskyldighet. Det kan ofta vara mindre lämpligt att använda system som bygger på tidigare versioner av Noark för att arkivera handlingar som inte måste journalföras. Noark 5 har dock specificerats så att det ska gå att hitta lämpliga lösningar även för sådan arkivering.",
238792092:"Noark 5 kan därför användas för arkivering och förvaltning av alla typer av handlingar, eller informationsobjekt, som passar i en logisk mappstruktur. Standarden är däremot mindre lämplig som utgångspunkt för rena registerlösningar, där spårning av transaktioner och bevarande av informationsobjekt i ett sammanhang inte är en väsentlig del av lösningen.",
238792093:"Förhållandet till internationella standarder",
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
