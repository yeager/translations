from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-classification-review-20261230';out.mkdir(exist_ok=True)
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
238792261:"Enligt ISO 15489 och 30300 är klassifikation systematisk identifiering och ordning av verksamhetsaktiviteter och/eller registreringar (informationsobjekt) i kategorier enligt logiskt strukturerade konventioner, metoder och procedurregler som framställs i ett klassificeringssystem.",
238792262:"Alla verksamheter utövar ett visst antal <emphasis>funktioner</emphasis>. Dessa är ofta stabila över tid, men funktioner kan överföras från en verksamhet till en annan. Funktioner och underfunktioner består av olika processer eller grupper av processer, som i sin tur kan delas in i <emphasis>aktiviteter</emphasis>. Till skillnad från en funktion har en process en början och ett slut. En process har ofta också deltagare och leder till ett resultat. Alla dokument som produceras när en process utförs ska normalt tillhöra samma (ärende)mapp. Processer kan delas upp i olika aktiviteter eller <emphasis>transaktioner</emphasis>. Det är transaktioner som skapar arkivhandlingar (records). Typiska transaktioner är mottagandet av en ansökan i form av en inkommande handling och beslutet i form av en utgående handling.",
238792263:"Denna hierarki av funktioner, processer och aktiviteter ska återspeglas i ett funktionsbaserat klassificeringssystem. I stort sett kan detta motsvara det som kallas ”ämnesbaserad” klassifikation. Det är dock något missvisande att tala om ämne i stället för funktion. Ett ämne säger något om <emphasis>vad ett objekt innehåller</emphasis> eller <emphasis>handlar om</emphasis>, medan en funktion säger något om <emphasis>varför ett objekt har tillkommit</emphasis>.",
238792264:"Det finns många skäl att organisera ett arkiv enligt ett funktionsbaserat klassificeringssystem.",
238792265:"Dokument som har tillkommit som resultat av aktiviteter som hör samman (processerna) knyts samman. Detta tillför dokumenten viktig kontextuell information.",
238792266:"Återsökning av mappar och dokument förenklas.",
238792267:"Kan styra åtkomsten till dokumenten. Vissa klasser kan till exempel innehålla dokument som måste avskärmas.",
238792268:"Kan vara en utgångspunkt för bevarande och kassation. Det är i dag allmänt vedertaget att kassationsbeslut bör grundas på verksamhetens funktioner, processer och aktiviteter och inte på dokumentens innehåll.",
238792269:"Den andra huvudtypen av klassificeringssystem är <emphasis>objektbaserad</emphasis> klassifikation. ”Objekten” är ofta personer, men kan också vara verksamheter, fastigheter och liknande. Till skillnad från funktionsbaserade klassificeringssystem är objektbaserade system ofta flata, det vill säga att de bara består av en nivå.",
238792270:"Funktionsbaserad och objektbaserad klassifikation tillhör oftast två olika klassificeringssystem. Det är dock tillåtet att blanda dessa två i ett och samma klassificeringssystem.",
238792271:"Vid fysisk arkivering ska klassificeringssystemet återspegla dokumentens fysiska ordning. Här fungerar klassificeringssystemet som ett hjälpmedel för att hitta i pappersdokumenten.",
238792272:"Klass",
238792273:"Ett klassificeringssystem är uppbyggt av klasser. Vid funktionsbaserad (ämnesbaserad) klassifikation ingår klasserna vanligen i en hierarki med normalt tre eller fyra nivåer. I den begreppsmässiga modellen kallas de underordnade nivåerna underklasser och framträder som en självrelation i klassen.",
238792274:"Klasserna ska ha en egen identifikation som är unik inom klassificeringssystemet. Detta motsvarar det som kallas <emphasis>ordningsvärde</emphasis> eller <emphasis>arkivkod</emphasis> i Noark-4. Identifikationer från överordnade klasser ska ärvas nedåt i hierarkin, så att det är lätt att avgöra vilken nivå man befinner sig på.",
238792275:"Vid objektbaserad klassifikation med endast en nivå kan identifikationen till exempel vara födelsenummer eller gårds- och brukningsnummer.",
238792276:"Det ska vara möjligt att klassificera en ärendemapp med mer än en klass, det vill säga med en eller flera <emphasis>sekundära klassifikationer.</emphasis> Detta möjliggör användning av sekundära arkivkoder och mångfasetterad klassifikation, till exempel K-koderna som används i många kommuner. I den begreppsmässiga modellen för mappar illustreras detta med en egen klass. Allt arv av metadata kan dock endast ske genom den <emphasis>primära klassifikationen</emphasis>.",
238792277:"Klasserna läggs ofta in innan en Noark 5-lösning tas i bruk. Det ska dock också vara möjligt för behöriga användare att skapa nya klasser. Det är särskilt aktuellt vid objektbaserad klassifikation. Klasser ska också kunna avslutas så att det inte längre är möjligt att knyta nya mappar till dem.",
238792278:'<emphasis role="strong">Begreppsmässig modell för *klassificeringssystem*</emphasis>',
238792279:'<imageobject> <imagedata fileref="./media/uml-klassifikasjonssystem-diagram.png" width="60.0%"/> </imageobject>',
238792280:"Klassificeringssystemet beskriver den övergripande strukturen för mapparna i en eller flera arkivdelar.",
238792281:"Ett klassificeringssystem är uppbyggt av klasser. En klass ska bestå av ett <emphasis>klassID,</emphasis> som anger tillåtna värden i klassificeringssystemet, och en <emphasis>klasstitel</emphasis>, som är en beskrivning av funktionen eller processen i textform.",
238792282:'<emphasis role="strong">Funktionella krav på klassificeringssystem</emphasis>',
238792283:"Funktionella krav på <emphasis>klassificeringssystem</emphasis>",
238792284:"2.4.1",
238792285:"Det ska vara möjligt att upprätta hierarkiska klassificeringssystem.",
238792286:"Obligatoriskt för ärendearkiv",
238792287:"2.4.2",
238792288:"Det ska vara möjligt att upprätta fasetterade, hierarkiska klassificeringssystem. Följande är standard:",
238792289:"K-kodsnyckeln",
238792290:"Obligatoriskt för ärendearkiv inom kommunsektorn.",
238792291:"2.4.3",
238792292:"Det ska vara möjligt att upprätta endimensionella klassificeringssystem. Följande är standard:",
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
