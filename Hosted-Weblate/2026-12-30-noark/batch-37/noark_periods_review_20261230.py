from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-periods-review-20261230';out.mkdir(exist_ok=True)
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
238793399:"Kassationen ska kunna utföras automatiskt för hela dokumenturvalet, men det ska också gå att välja att få frågan om kassation ska utföras för varje enskilt dokument.",
238793400:"Obligatoriskt när 6.1.19 uppfylls.",
238793401:"6.1.22",
238793402:"Endast behöriga användare får starta en funktion för kassation av dokument.",
238793403:"6.1.23",
238793404:"Alla versioner, varianter och format av dokumentet ska omfattas av kassationen.",
238793405:"6.1.24",
238793406:"Kassation ska innebära att alla metadata om dokumentobjektet raderas. Själva dokumentet ska raderas från filsystemet om dokumentet (dokumentbeskrivningen) inte är knutet till andra registreringar.",
238793407:"6.1.25",
238793408:"Kassationsfunktionen bör ha två steg så att de kasserade dokumenten till en början kan återställas. Slutlig radering av dokumentobjekt och dokument ska kunna ske vid ett senare tillfälle.",
238793409:"6.1.26",
238793410:"Metadata om dokumentet ned till dokumentbeskrivningsnivån ska som utgångspunkt inte raderas även om dokumentet kasseras.",
238793411:"6.1.27",
238793412:"För varje dokument som kasseras ska datum för kassationen och vem som utförde den loggas på dokumentbeskrivningsnivå.",
238793413:"Kassationslista",
238793414:"Rapporten <emphasis>Kassationslista</emphasis> har två syften. Den ska både vara ett stöd i själva kassationsarbetet och ge en översikt över vilka ärenden som har kasserats.",
238793415:'<emphasis role="strong">Krav på rapporten Kassationslista</emphasis>',
238793416:"Krav på rapporten <emphasis>Kassationslista</emphasis>",
238793417:"6.1.28",
238793418:"Det ska gå att göra urval i rapporten utifrån följande metadataelement i <emphasis>Ärendemapp</emphasis>:",
238793419:"<emphasis>kassasjonsdato</emphasis> (ett intervall ska kunna anges)",
238793420:"<emphasis>kassasjonsvedtak</emphasis>",
238793421:"<emphasis>administrativEnhet</emphasis> (här ska det gå att ange om underordnade enheter ska ingå)",
238793422:"<emphasis>journalenhet</emphasis>.",
238793423:"<emphasis>arkivperiodeStartDato</emphasis> och <emphasis>arkivperiodeSluttDato</emphasis> från arkivdelen",
238793424:"Obligatoriskt för lösningar som ska möjliggöra kassation.",
238793425:"6.1.29",
238793426:"<emphasis>opprettetDato</emphasis>",
238793427:"<emphasis>kassasjonsdato</emphasis>",
238793428:"Från <emphasis>arkivdel:</emphasis>",
238793429:"<emphasis>referanseForelder</emphasis>",
238793430:"<emphasis>arkivperiodeStartDato</emphasis>",
238793431:"<emphasis>arkivperiodeSluttDato</emphasis>",
238793432:"Periodisering (kontrollerad tidsindelning)",
238793433:"Vid fysisk arkivering har det ofta varit önskvärt att skilja ut det äldsta och minst aktuella materialet från det som används aktivt. Det placerades gärna på en plats där lagringskostnaderna var lägre än där det aktiva arkivet förvarades. Den traditionella termen för detta är <emphasis>avställning.</emphasis> Arkiv som har ställts av finns fortfarande hos arkivbildaren. Sådana arkiv befinner sig i ett mellanstadium. Organet behöver fortfarande kunna återsöka dokument från avställningsarkivet, men behovet uppstår mer sällan.",
238793434:"Det rekommenderas att avställning knyts till fasta, tidsavgränsade perioder som kallas <emphasis>arkivperioder</emphasis>. En arkivperiod kan exempelvis vara fem år, men både kortare och längre perioder är fullt möjliga. Vid fysisk arkivering innebär <emphasis>periodisering</emphasis> både att dokument flyttas från en förvaringsplats till en annan och att flyttningen framgår av arkivstrukturen och de metadata som är knutna till dokumenten.",
238793435:"Periodisering är ofta lämplig även i ett elektroniskt arkiv. Det avgörande är då behovet av överblick och snabb återsökning, snarare än fysisk förvaringsplats. När antalet mappar växer blir det allt mer opraktiskt att ha äldre avslutade mappar tillsammans med dem som fortfarande är öppna eller nyss avslutats. Även vid elektronisk arkivering kan arkivet därför med fördel organiseras i en <emphasis>aktiv</emphasis> period och en eller flera <emphasis>avslutade</emphasis> perioder. Indelningen omfattar både de elektroniska dokumenten och tillhörande metadata.",
238793436:"Principerna för periodisering som infördes i Noark-4 förs vidare i Noark 5. Här skiljer man mellan två huvudtyper av periodisering, skarpt periodskifte och skifte med överlappningsperiod.",
238793437:"<emphasis>Skarpt periodskifte</emphasis> innebär att alla öppna mappar (pågående ärenden) i en avslutad period måste stängas och sedan skapas på nytt i en ny period (efterföljaren) vid nästa registrering. Dokument som hör samman kommer därmed att finnas i två olika mappar som tillhör var sin period. Dessa mappar måste därför bindas samman med en referens. Skarpt periodskifte rekommenderas inte för elektroniska arkiv.",
238793438:"Periodisering med <emphasis>överlappningsperiod</emphasis> (också kallad ”mjuk” periodgräns) innebär att en mapp som inte har avslutats vid periodens slut ska flyttas i sin helhet, med alla tidigare registreringar, till en ny aktiv period vid nästa registrering. Flyttningen ska ske automatiskt så länge överlappningsperioden varar. När överlappningsperioden är slut har de flesta aktiva ärendena överförts till den nya perioden.",
238793439:"Vid periodisering har <emphasis>arkivdel</emphasis> en central roll. Arkivdelarna representerar olika perioder, och mapparnas tillhörighet till en arkivdel avgör vilken period de ingår i. En arkivperiod kan representeras av flera arkivdelar som då täcker samma period eller tidsrymd. Arkivdelens <emphasis>arkivstatus</emphasis> anger om det rör sig om en aktiv period, en överlappningsperiod eller en avslutad period. Arkivdelarna måste också ha en inbördes referens så att föregångaren och efterföljaren kan knytas samman.",
238793440:"Dokument som ska periodiseras enligt olika principer, exempelvis funktionsordnade ärendemappar som periodiseras med överlappningsperiod och personalmappar som fortlöpande periodiseras när de inte längre är aktuella, måste tillhöra var sin arkivdel. Flera arkivdelar kan alltså vara aktiva samtidigt, och de inaktuella perioderna kan utgöra flera ”generationer” av arkivperioder.",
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
