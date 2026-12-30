from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-authentication-review-20261230';out.mkdir(exist_ok=True)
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
238792979:"4.3.3",
238792980:"En användare som inte längre ska ha åtkomst till enheter i kärnan ska fortfarande vara identifierad i kärnan, men med en status som anger att användaren är ”passiv”.",
238792981:"4.3.4",
238792982:"Det ska finnas en översikt över de tidsperioder då varje användare har varit aktiv.",
238792983:"Identifiering av användare",
238792984:"För alla externa lösningar som ska integreras med Noark 5-kärnan måste användarna av den externa lösningen vara individuellt och entydigt identifierade och inloggade. Inloggningen kan valideras antingen i den aktuella externa lösningen eller i en integrerad extern säkerhetslösning. För att förenkla integrationen och få en enhetlig säkerhetspolicy i verksamhetens olika it-system rekommenderas generellt säkerhetsfunktioner som möjliggör användarkataloger utanför Noark 5-lösningen.",
238792985:'<emphasis role="strong">Krav på identifiering av användare</emphasis>',
238792986:"Krav på identifiering av användare",
238792987:"4.4.1",
238792988:"Alla användare som ska ha åtkomst till Noark 5-lösningen måste vara individuellt identifierade och autentiserade i tillräcklig grad.",
238792989:"4.4.2",
238792990:"En extern katalog över identifierade användare kan användas i stället för uttrycklig inloggning i Noark 5-lösningen.",
238792991:"4.4.3",
238792992:"Användaren kan vara inloggad i en ansluten extern lösning och låta den externa lösningen hantera vilka rättigheter användaren ska ha.",
238792993:"4.4.4",
238792994:"Användaren kan vara inloggad i lösningens driftmiljö och ha åtkomsträttigheter definierade i en resurskatalog. Noark 5-lösningen kan då användas i den utsträckning de externt definierade åtkomsträttigheterna medger (”single sign-on”).",
238792995:"Lösenord har länge varit minimikravet för autentisering i it-system. Strängare autentiseringskrav blir dock allt vanligare, särskilt för system i heterogena miljöer och system som ger åtkomst åt externa användare utanför systemägarens instruktionsrätt.",
238792996:'<emphasis role="strong">Krav på autentiseringsstyrka</emphasis>',
238792997:"Krav på autentiseringsstyrka",
238792998:"4.4.5",
238792999:"Minimikravet på autentiseringsstyrka vid inloggning som ger åtkomst till Noark 5-lösningen är ett personligt lösenord för varje enskild användare.",
238793000:"4.4.6",
238793001:"Det bör gå att ange krav på lösenordets styrka, såsom komplexitet, längd och giltighetstid eller hur ofta lösenordet måste bytas.",
238793002:"4.4.7",
238793003:"4.4.8",
238793004:"Om lösningen ger <emphasis>möjlighet till</emphasis> starkare autentisering än lösenord måste det också gå att <emphasis>ställa krav på</emphasis> starkare autentisering för att inloggningen ska godtas.",
238793005:"Obligatoriskt om kravet ovan uppfylls.",
238793006:"Om en användare slutar på sin anställning ska personens åtkomsträttigheter som huvudregel återkallas. Det kan ändå finnas behov av att veta vem som hade en viss åtkomst vid en viss tidpunkt. Identifieraren bör därför inte tas bort för en person som tidigare har haft åtkomst.",
238793007:'<emphasis role="strong">Krav på hantering av historiska användaridentiteter</emphasis>',
238793008:"Krav på hantering av historiska användaridentiteter",
238793009:"4.4.9",
238793010:"En inloggningsidentifierare (”användaridentitet”) som inte längre ska ha åtkomst till lösningen bör kunna sättas till statusen ”passiv”, vilket förhindrar inloggning.",
238793011:"4.4.10",
238793012:"Det ska finnas en översikt över de tidsperioder då användaridentiteten har varit aktiv.",
238793013:"4.4.11",
238793014:"Användarens ”fullständiga namn” och eventuella initialer som används för att identifiera användaren som handläggare i dokument och skärmbilder bör kunna ändras för en viss användaridentitet. Ändring av namn och initialer för en användaridentitet är bara aktuell om samma person byter namn, utan att en tidigare använd identifierare tilldelas en annan person. Återanvändning av användarID för andra användare försvårar tolkningen av loggen.",
238793015:"4.4.12",
238793016:"Om det är tillåtet att ändra ”fullständigt namn” och/eller initialer för en viss inloggningsidentifierare måste alla namn och initialer kunna bevaras i lösningen tillsammans med uppgifter om de tidsperioder då de olika namnen eller initialerna användes.",
238793017:"Auktorisering",
238793018:"<emphasis>Auktorisering</emphasis> är urvalet av vad en enskild inloggad användare faktiskt får göra i lösningen. Det finns två principiellt olika övergripande sätt att uttrycka auktorisering, som ofta kallas ”need to know” och ”need to protect”. ”Need to know” som övergripande princip innebär att all åtkomst som utgångspunkt är stängd och att auktoriseringar ska uttryckas explicit. ”Need to protect” utgår från att allt är öppet såvida åtkomsten inte uttryckligen spärras eller avskärmas. ”Need to protect” är främst aktuellt för åtkomst till att läsa, söka i och skriva ut information. Redigeringsåtkomst i förvaltningen bör under alla omständigheter baseras på principen ”need to know”.",
238793019:"Även om ”need to know” och ”need to protect” har olika principiella utgångspunkter är det formellt möjligt att tillämpa samma tillåtelser och begränsningar inom båda principerna. I praktiken är det ändå viktigt att vara medveten om vilken princip verksamheten utgår från. Den norska offentlighetslagen, offentleglova, och skyldigheten att ge insyn i den offentliga journalen är i grunden inriktade på ”need to protect”. De flesta regelverk som mer specifikt reglerar informationssäkerhet är inriktade på ”need to know”.",
238793020:'<emphasis role="strong">Krav på grundprincip för auktorisering</emphasis>',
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
