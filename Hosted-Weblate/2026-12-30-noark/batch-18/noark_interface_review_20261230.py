from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-interface-review-20261230';out.mkdir(exist_ok=True)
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
238792611:"3.1.9",
238792612:"Det ska inte finnas någon begränsning av antalet dokument som kan arkiveras i lösningen.",
238792613:"3.1.10",
238792614:"Det ska finnas funktioner som säkerställer att alla komponenter i ett sammansatt dokument fångas in.",
238792615:"3.1.11",
238792616:"Det ska finnas funktioner som säkerställer att ett sammansatt elektroniskt dokument hanteras som en enhet och att relationerna mellan komponenterna och dokumentets inre struktur bevaras.",
238792617:"Obligatoriskt om lösningen hanterar sammansatta dokument.",
238792618:"Kryptering och elektronisk signatur",
238792619:"Vid elektronisk kommunikation måste det gå att ange säkerhetskrav. Detta omfattar krav på kryptering och elektronisk signatur samt dokumentation av säkerheten för dokument som har skickats eller tagits emot elektroniskt. Säkerhetskrav måste också kunna anges på olika nivåer i arkivstrukturen.",
238792620:'<emphasis role="strong">Krav på metadata för dokument som tagits emot eller skickats med elektronisk signatur</emphasis>',
238792621:"Krav på metadata för dokument som tagits emot eller skickats med elektronisk signatur",
238792622:"3.1.12",
238792623:"Elektroniska dokument som tas emot i krypterad form ska dekrypteras vid mottagandet. Metadata om säkerhetsnivå och verifiering av oavvislighet ska lagras med <emphasis>registreringen</emphasis> eller <emphasis>dokumentbeskrivningen</emphasis>.",
238792624:"Obligatoriskt för arkiv som tar emot krypterade dokument.",
238792625:"3.1.13",
238792626:"När ett elektroniskt dokument skickas från organet i krypterad form ska metadata om säkerhetsnivå och verifiering av oavvislighet lagras med registreringen.",
238792627:"Obligatoriskt för arkiv som skickar krypterade dokument.",
238792628:"3.1.14",
238792629:"På följande nivåer i arkivstrukturen bör arkivadministratören kunna ange vilken säkerhetsnivå som ska krävas och om elektronisk signatur ska krävas för inkommande dokument:",
238792630:"3.1.15",
238792631:"På följande nivåer i arkivstrukturen bör arkivadministratören kunna ange vilken säkerhetsnivå som ska användas och om elektronisk signatur ska användas när dokument skickas elektroniskt:",
238792632:"3.1.16",
238792633:"Noark 5-lösningen ska kunna konfigureras så att alla dokument som skickas eller tas emot krypterade lagras i okrypterad form i arkivet.",
238792634:"Obligatoriskt för arkiv som tar emot eller skickar krypterade dokument.",
238792635:"3.1.17",
238792636:"Noark 5-lösningen bör kunna konfigureras så att dokument som skickas eller tas emot krypterade också lagras krypterade i arkivet.",
238792637:"3.1.18",
238792638:"Om lösningen tillåter att dokument lagras i krypterad form måste tillräckliga metadata lagras för att en behörig användare ska kunna dekryptera dokumentet vid behov.",
238792639:"Obligatoriskt för lösningar som tillåter lagring av krypterade dokument.",
238792640:"Tjänstegränssnitt",
238792641:"Kraven i Noark 5 kan realiseras som en kärnmodul, det vill säga ett minimisystem som endast uppfyller kärnkraven och måste integreras med andra system. Det innebär att data utbyts mellan ett verksamhetssystem och en Noark 5-kärna, vilket kräver ett standardiserat gränssnitt (API). Det specificerar både de operationer som kan utföras och formatet på de data som utbyts.",
238792642:"Det finns två olika standarder för tjänstegränssnitt som är anpassade till Noark 5.",
238792643:'<ulink url="https://geointegrasjon.no/">https://geointegrasjon.no/</ulink>',
238792644:'GeoIntegrasjon-standarden betonar integrationer med verksamhetssystem i kommunsektorn och förvaltas gemensamt av Kartverket och KS.<placeholder type="footnote" id="0"/> Utgångspunkten är verksamhetssystem med kartdata och geografisk information, men standarden kan också användas för andra typer av integrationer.',
238792645:'<ulink url="https://www.arkivverket.no/forvaltning-og-utvikling/noark-standarden/noark-5/tjenestegrensesnitt-noark5">https://www.arkivverket.no/forvaltning-og-utvikling/noark-standarden/noark-5/tjenestegrensesnitt-noark5</ulink>',
238792646:'Tjänstegränssnittet för Noark 5 definierar tjänster som omfattar alla arkivenheter och objekt i Noark 5 och kan därmed användas vid integration med alla typer av verksamhetssystem, även sådana som inte innehåller ärendedokument som omfattas av journalföringsskyldighet, oavsett om de används i kommunal eller statlig sektor. Tjänstegränssnittet för Noark 5 förvaltas av Arkivverket.<placeholder type="footnote" id="0"/>',
238792647:"Tjänstegränssnittet definierar vilka tjänster Noark 5-systemet kan utföra och hur klientsystemet kan få tjänsterna utförda. En tjänsteorienterad arkitektur är i princip teknikoberoende, men i dag är det främst aktuellt att realisera tjänster som <emphasis>web services</emphasis>. Tjänstegränssnittet realiseras genom ett REST-gränssnitt (Representational State Transfer), medan GeoIntegrasjon-standarden har realiserats med SOAP (Simple Object Access Protocol) och WSDL (Web Services Description Language).",
238792648:"Standarderna för tjänstegränssnitt specificerar tjänster som täcker krav och metadataelement som definieras i Noark-standarden. Många specialiserade system har funktioner och informationselement som inte definieras i Noark men som ändå omfattas av krav på, eller behov av, att informationen bevaras i anslutning till dokumentationen i Noark-kärnan. Verksamhetsspecifik information i sådana lösningar kan vara strukturerat eller ostrukturerat innehåll eller strukturerade metadata som kan knytas till objekt i datamodellen. Vid utveckling av integrationslösningar är det därför viktigt att kartlägga vad standarden täcker och vad den inte täcker samt ta ställning till hur informationselementen från verksamhetssystemen ska tas om hand i anslutning till arkivstrukturen. Metadata som inte definieras i Noark men kan knytas till objekt i arkivstrukturen kan överföras som verksamhetsspecifika metadata, se kapitel 6.4.8.",
238792649:'<emphasis role="strong">Krav på tjänstegränssnitt</emphasis>',
238792650:"Krav på tjänstegränssnitt",
238792651:"3.1.19",
238792652:"För lösningar där Noark-kärnan ska integreras med ett verksamhetssystem med förenklad ärendearkivfunktionalitet kan GeoIntegrasjon-standarden väljas som tjänstegränssnitt.",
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
