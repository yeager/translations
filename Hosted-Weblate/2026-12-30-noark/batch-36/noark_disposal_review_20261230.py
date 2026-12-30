from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-disposal-review-20261230';out.mkdir(exist_ok=True)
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
238793357:"6.1.10",
238793358:"Det ska gå att ange att arv av metadata om bevarande och kassation också ska omfatta registrering och dokumentbeskrivning.",
238793359:"6.1.11",
238793360:"Metadata om bevarande och kassation som ärvs från ett arkivobjekt till alla underordnade arkivobjekt ska kunna skrivas över.",
238793361:"Kassation av dokumenttyper",
238793362:"Ett exempel är reklambilagor som följer med inlämnade anbud.",
238793363:'Utgångspunkten är alltså att bevarande och kassation knyts till metadata som ärvs från klassen eller eventuellt arkivdelen till alla underordnade mappar. Det ska också gå att genomgående kassera vissa dokumenttyper. Därför bör det vara möjligt att knyta bevarande och kassation till registreringstyper, dokumenttyper eller andra egendefinierade typer.<placeholder type="footnote" id="0"/>',
238793364:"Kassation av dokumenttyper kan införas genom att vissa registrerings- eller dokumenttyper automatiskt knyts till en arkivdel som innehåller beslutet om bevarande och kassation för den aktuella typen. Beslutet ska då ärvas av registreringen eller dokumentbeskrivningen. Funktionen kan också införas på andra sätt utan att använda en arkivdel.",
238793365:'<emphasis role="strong">Funktionella krav på kassation av dokumenttyper</emphasis>',
238793366:"6.1.12",
238793367:"Det bör finnas en tjänst eller funktion som automatiskt knyter en viss typ av registreringar eller dokumentbeskrivningar till ett beslut om bevarande och kassation.",
238793368:"6.1.13",
238793369:"Metadata om bevarande och kassation ska då ärvas av alla skapade registreringar eller dokumentbeskrivningar av samma typ.",
238793370:"Obligatoriskt om 6.1.12 uppfylls.",
238793371:"Översikt över dokument som ska kasseras eller bedömas på nytt",
238793372:"Innan kassationen genomförs ska det gå att visa en översikt över dokument som ska kasseras. Översikten ska innehålla de viktigaste metadata, inklusive alla metadata om bevarande och kassation. Från översikten ska det också gå att öppna själva dokumentet för att kontrollera innehållet. Om översikten innehåller dokument som inte ska kasseras vid detta tillfälle ska det gå att ändra metadata direkt från översikten. Översikten ska kunna begränsas till ett urval av dokument, exempelvis sådana som är knutna till en viss klass.",
238793373:"På samma sätt ska det gå att visa en översikt över dokument som ska bedömas för bevarande och kassation vid ett senare tillfälle. Detta är främst aktuellt för arkivmaterial som dokumenterar enskilda personers eller verksamheters rättigheter och där det är osäkert om dokumentationsbehovet är varaktigt. För andra typer av material är det inte önskvärt att använda möjligheten till senare bedömning. Även från denna översikt ska det gå att ändra metadata direkt.",
238793374:"En sådan funktion behövs bara när en arkivdel innehåller både information som ska kasseras och information som ska bevaras. För vanliga ärendearkivsystem är funktionen obligatorisk. Det finns tänkbara lösningar där en sådan avancerad funktion inte behövs och där det inte krävs någon funktion för att öppna dokument från presentationen av gallringsbara dokument eller för att skapa en särskild översikt över dem.",
238793375:'<emphasis role="strong">Funktionella krav på översikt över dokument som ska kasseras</emphasis>',
238793376:"6.1.14",
238793377:"Det ska gå att visa en översikt över dokument som ska kasseras efter en viss tidpunkt. Översikten ska kunna begränsas till ett mindre urval dokument.",
238793378:"6.1.15",
238793379:"Det ska gå att visa en översikt över dokument som ska bedömas på nytt för bevarande eller kassation efter en viss tidpunkt. Översikten ska kunna begränsas till ett mindre urval dokument.",
238793380:"6.1.16",
238793381:"Översikten ska innehålla dokumentens viktigaste metadata, inklusive metadata för bevarande och kassation.",
238793382:"6.1.17",
238793383:"Det bör gå att öppna ett dokument och visa dess innehåll direkt från översikten.",
238793384:"6.1.18",
238793385:"Behöriga användare bör kunna ändra metadata för bevarande och kassation för enskilda dokument direkt från översikten.",
238793386:"Radering av dokument och metadata",
238793387:'Kriteriet för att ett dokument ska få kasseras är att metadata för kassationsbeslut har värdet ”Kasseras” och att dagens datum har passerat bevarandedatumet. Lösningen bör kontrollera att prejudikatärenden aldrig får kasseras.',
238793388:"Kassation av elektroniska dokument innebär att referensen mellan metadata och dokument raderas så att dokumenten inte längre kan hämtas med hjälp av metadata. Detta sker genom att alla metadata om dokumentobjektet tas bort. Alla versioner, varianter eller format av dokumentet ska omfattas av kassationen. Om samma dokument (dokumentbeskrivning) är knutet till flera registreringar får dokumentet inte raderas från filsystemet. Om ingen sådan koppling finns ska även dokumentet raderas.",
238793389:"Kassation av dokument är alltså en kritisk funktion som många kan dra sig för att använda. Det bör därför gå att ångra en kassation och återställa kopplingen till de kasserade dokumenten, på liknande sätt som operativsystem kan återställa dokument som har kastats i papperskorgen.",
238793390:"Själva kassationsfunktionen ska kunna begränsas till utvalda dokument, exempelvis alla dokument som tillhör en viss klass. Det ska gå att utföra kassationen automatiskt, men också att begära en fråga om kassation för varje enskilt dokument.",
238793391:'Kassation av dokument innebär inte att metadata ska raderas. Arkivföreskriften innehåller ett krav på bevarande av ”journaldatabaser”. Det innebär att metadata om kasserade dokument som utgångspunkt ska bevaras och levereras till depån. Det ska ändå gå att ange att kassation också innebär radering av tillhörande metadata. Detta är särskilt aktuellt för vissa typer av verksamhetssystem eller ”enhetliga serier”. I sådana fall ska varken metadata eller dokument bevaras.',
238793392:'<emphasis role="strong">Funktionella krav på radering av dokument och metadata</emphasis>',
238793393:"6.1.19",
238793394:'Det ska finnas en funktion för att kassera alla dokument som har värdet ”Kasseras” som kassationsbeslut och vars bevarandedatum är tidigare än dagens datum. Funktionen ska kunna begränsas till ett mindre urval dokument.',
238793395:"Obligatoriskt i lösningar där kassation ska ske och där det behövs en åtskillnad mellan gallringsbara och icke gallringsbara dokument.",
238793396:"6.1.20",
238793397:'Det ska inte gå att ange kassationsbeslutet ”Kasseras” för en mapp som registrerats som prejudikatärende.',
238793398:"6.1.21",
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
