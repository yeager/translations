from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-system-deps-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744252:'Internetanslutningen kan vara instabil, till exempel på grund av dålig mottagning, eller drabbas av tillfälliga problem som får processen att misslyckas eller hänga sig.',
214744253:'Fjärrresurserna kan bli tillfälligt eller till och med permanent otillgängliga, så att bygget inte längre går att genomföra. Det är särskilt problematiskt när någon behöver bygga en äldre version av paketet.',
214744254:'Fjärrresurserna kan ändras, vilket gör att bygget inte går att reproducera.',
214744255:'Åtkomst till fjärrservrar medför integritetsproblem och en möjlig säkerhetsrisk eftersom information om systemet som bygger paketet avslöjas.',
214744256:'Användaren kan ha en tjänst med en begränsad datamängd, där okontrollerad internetåtkomst kan leda till extra avgifter eller andra olägenheter.',
214744257:'Om paketet har egna byggåtgärder i sin *backend* som använder internet, till exempel genom att automatiskt hämta medföljande beroenden eller Git-undermoduler, bör källdistributionen antingen innehålla alla dessa filer eller låta dem tillhandahållas externt. Internet får inte användas om filerna redan finns.',
214744258:'Observera att detta inte gäller Python-beroenden som anges i paketets metadata och hämtas under bygg- och installationsprocessen av *frontend*-verktyg, till exempel :ref:`build` eller :ref:`pip`. Nedströmsprojekten använder frontend-verktyg som tillhandahåller Python-beroendena lokalt.',
214744259:'Idealiskt bör egna byggskript inte ens försöka ansluta till internet om det inte uttryckligen begärs. Om resurser saknas och måste hämtas bör skripten först be användaren om tillåtelse. Om det inte är genomförbart är det näst bästa att erbjuda en inställning för att stänga av all internetåtkomst. Det kan till exempel göras genom att kontrollera om miljövariabeln ``NO_NETWORK`` har ett värde som inte är tomt.',
214744260:'Eftersom nedströmsprojekten ofta också kör tester och bygger dokumentation bör ovanstående helst gälla även dessa processer.',
214744261:'Kom också ihåg att om du hämtar fjärrresurser måste du *verifiera deras äkthet*, vanligtvis med en kontrollsumma, så att ingen angripare kan byta ut filen.',
214744263:'Vissa Python-projekt har beroenden som inte är skrivna i Python, till exempel bibliotek i C eller C++. Att försöka använda systemversionerna av dessa beroenden vid uppströmspaketering kan orsaka flera problem för slutanvändarna:',
214744264:'De publicerade wheel-filerna kräver att en binärkompatibel version av biblioteket finns på användarens system. Om biblioteket saknas eller om en inkompatibel version är installerad kan Python-paketet misslyckas med felmeddelanden som är otydliga för ovana användare, eller till och med fungera felaktigt under körning.',
214744265:'För att bygga från en källdistribution krävs en källkodskompatibel version av beroendet, tillsammans med dess huvudfiler för utveckling och andra stödfiler som vissa system paketerar separat från själva biblioteket.',
214744266:'Även för en erfaren användare kan det vara svårt att installera en kompatibel version av ett beroende. Linux-distributionen som används kanske till exempel saknar den version som krävs, eller så kan något annat paket kräva en inkompatibel version.',
214744267:'Paketeringssystemet registrerar inte länkningen mellan Python-paketet och dess systemberoende. Nästa systemuppdatering kan uppgradera biblioteket till en nyare version som bryter den binära kompatibiliteten med Python-paketet och kräver att användaren ingriper för att åtgärda problemet.',
214744268:'Av dessa skäl kan det vara rimligt att antingen länka beroendena statiskt eller tillhandahålla lokala kopior i det installerade paketet. Du kan också inkludera beroendet i källdistributionen. Ibland ompaketeras dessa beroenden även på PyPI och kan anges som projektberoenden precis som andra Python-paket.',
214744269:'Dessa problem gäller dock inte nedströmspaketering, och nedströmsprojekten har goda skäl att föredra dynamisk länkning till systemets beroenden. I synnerhet gäller följande:',
214744270:'I många fall är det en stor del av *syftet* med ett nedströmssystem för paketering att på ett tillförlitligt sätt dela dynamiska beroenden mellan komponenter. Stöd för detta gör det lättare för användare av dessa system att använda uppströmsprojekten i önskat format.',
214744271:'Statisk länkning och medföljande kopior döljer användningen av externa beroenden, vilket gör det svårare att granska källkoden.',
214744272:'Dynamisk länkning gör det möjligt att snabbt och systematiskt byta ut biblioteken i ett helt nedströmssystem för paketering. Det kan vara särskilt viktigt om de visar sig innehålla en säkerhetssårbarhet eller ett kritiskt fel.',
214744273:'När paketet använder systemets beroenden kan det dra nytta av nedströmsanpassningar som förbättrar användarupplevelsen på en viss plattform. Nedströmsunderhållarna behöver då inte tillämpa samma korrigeringar på de beroenden som varje paket har inkluderat. Det kan till exempel handla om förbättrad kompatibilitet och härdning av säkerheten.',
214744274:'Statisk länkning och medföljande kopior kan leda till att flera olika versioner av samma bibliotek laddas i samma process, till exempel när två Python-paket som länkar till olika versioner av samma bibliotek importeras. Ibland fungerar det utan problem, men det kan också leda till allt från fel vid biblioteksinläsning och svårupptäckta körningsfel till katastrofala följder, som plötsliga krascher och dataförlust.',
214744275:'Slutligen leder statisk länkning och medföljande kopior till duplicering och kan öka användningen av både diskutrymme och minne.',
214744276:'En bra kompromiss mellan båda parters behov är att erbjuda ett val mellan medföljande beroenden och systemberoenden. Om paketet har flera medföljande beroenden bör det helst finnas både separata val för varje beroende och ett övergripande val som styr standardvärdet för dem, till exempel via miljövariabeln ``USE_SYSTEM_DEPS``.',
214744277:'Om användaren begär systemberoenden och ett visst beroende saknas eller är inkompatibelt bör bygget misslyckas med ett förklarande meddelande i stället för att falla tillbaka på en medföljande version. Då kan paketeraren upptäcka sitt misstag och medvetet välja hur det ska lösas.',
214744278:'Det är rimligt att uppströmsprojekten överlåter *testningen* av byggen med systemberoenden till sina nedströmspaketerare. Syftet med riktlinjerna är att underlätta ett effektivare samarbete mellan uppströmsprojekt och nedströmspaketerare, inte att uppmana uppströmsprojekten att ta på sig uppgifter som nedströmspaketerarna har bättre förutsättningar att utföra.',
214744280:'Flera nedströmsprojekt testar Python-paketen de paketerar i någon utsträckning. Beroende på fallet kan det röra sig om allt från enkla röktester till omfattande körningar av hela testsviten. Det kan finnas flera skäl till detta, till exempel följande:',
214744281:'Att verifiera att nedströmspaketeringen inte införde några fel.',
214744282:'Att testa på ytterligare plattformar som inte omfattas av uppströmsprojektets tester.',
214744283:'Att hitta svårupptäckta fel som bara går att återskapa med viss maskinvara, vissa versioner av systempaket och liknande.',
}
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json()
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
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
time.sleep(2)
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
