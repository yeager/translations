from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-retention-review-20261230';out.mkdir(exist_ok=True)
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
238793315:"Riksarkivaren har befogenhet att fatta beslut om bevarande och kassation för offentliga arkiv. Det innebär att offentliga arkivbildare inte fritt får kassera sina dokument efter eget önskemål. Ett bevarandebeslut innebär att det aktuella arkivmaterialet ska bevaras för all framtid och måste överföras eller <emphasis>levereras</emphasis> till en arkivdepå.",
238793316:"Kassation är lika aktuell i elektroniska som i fysiska arkiv. Långtidsförvaring och administration av stora mängder elektroniska dokument, till exempel konvertering till nya format, kan medföra minst lika stora kostnader som långtidsförvaring av fysiska dokument. Ekonomin är dock inte det enda skälet att fortlöpande och systematiskt kassera alla dokument som saknar bevarandevärde för både arkivbildaren och arkivmyndigheterna. Informationsmängden i dagens samhälle är överväldigande, och ju mer onödig information som bevaras, desto svårare kan det bli att söka fram och hitta den information man verkligen behöver.",
238793317:"Metoder för bevarande och kassation beskrivs i Bevaringsutvalgets rapport (2002).",
238793318:"Kassation innebär inte att man måste bedöma bevarandevärdet för varje enskilt dokument. För att kassation av elektroniska dokument ska vara praktiskt genomförbar måste kriterier för bevarande och kassation fastställas på en övergripande nivå, det vill säga makronivå. Internationell arkivteori argumenterar för <emphasis>funktionsbaserad makrokassation</emphasis>. Det innebär att arkivhandlingarnas bevarandevärde beror på den funktion eller aktivitet som skapade dokumentet och inte på dokumentets innehåll. Även i Norge råder det enighet om att funktionsbaserad kassation på makronivå kan vara en viktig metod, även om dokumentens innehåll traditionellt har tillmätts stor betydelse.<placeholder type=\"footnote\" id=\"0\"/>",
238793319:'<emphasis role="strong">Begreppsmässig modell för *kassation*</emphasis>',
238793320:'<imageobject> <imagedata fileref="./media/uml-kassasjon-diagram.png" width="100.0%"/> </imageobject>',
238793321:"Övergripande kassationsbestämmelser kan anges på arkiv- och klassnivå och ska då ärvas nedåt i arkivstrukturen till mapp, registrering och dokumentbeskrivning. Ärva värden ska kunna åsidosättas. Vid deponering eller leverans ska endast kassationsbeslut som innebär kassation ingå. Uppgifter om kassation ska alltså inte knytas till arkivenheter där alla tilldelade dokument ska bevaras. Kassation kan därmed knytas en gång till arkivdel, klass, mapp, registrering och dokumentbeskrivning.",
238793322:"Ett <emphasis>beslut om bevarande och kassation</emphasis> anger vad som ska hända med dokumenten när <emphasis>bevarandetiden</emphasis> har löpt ut. Obligatoriska värden är ”Bevaras”, ”Kasseras” och ”Bedöms senare”. Bevarandetiden kan exempelvis vara 5, 10 eller 30 år. <emphasis>Kassationsdatumet</emphasis> beräknas automatiskt utifrån bevarandetiden. Bevarandetiden ska börja löpa när en ärendemapp avslutas, men det ska också gå att fastställa andra regler för beräkning av kassationsdatum.",
238793323:"Funktionsbaserad kassation förutsätter att klassificeringssystemet beskriver verksamhetens funktioner och aktiviteter. I Noark 5 ska det gå att ange beslut om bevarande och kassation för de enskilda klasserna i ett klassificeringssystem. Besluten ska då automatiskt kunna ärvas av alla mappar som tilldelas klassen.",
238793324:"Det ska också gå att ange beslut om bevarande och kassation för en arkivdel. Det innebär att alla mappar i arkivdelen ärver samma beslut. Om arvet sker från arkivdelen ska arv från klasserna inte samtidigt vara möjligt. Beslut om bevarande och kassation för en hel arkivdel är främst aktuella för vissa verksamhetssystem som producerar så kallade enhetliga serier.",
238793325:"Ett exempel är ett anställningsärende där man vill kassera alla ansökningar från dem som inte fick anställningen.",
238793326:"Arvet ska kunna fortsätta ned till registrerings- och dokumentbeskrivningsnivån. Även om kassation ofta omfattar hela mappar ska det gå att bevara en eller flera registreringar i mappen och kassera resten.<placeholder type=\"footnote\" id=\"0\"/>",
238793327:'<emphasis role="strong">Funktionella krav på bevarande och kassation</emphasis>',
238793328:"Funktionella krav på bevarande och kassation",
238793329:"6.1.1",
238793330:"Metadata om bevarande och kassation på en <emphasis>klass</emphasis> ska kunna ärvas av <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> och <emphasis>dokumentbeskrivning</emphasis>.",
238793331:"Obligatoriskt om kassation är aktuellt.",
238793332:"6.1.2",
238793333:"Metadata om bevarande och kassation på en <emphasis>arkivdel</emphasis> ska kunna ärvas av <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> och <emphasis>dokumentbeskrivning</emphasis>.",
238793334:"6.1.3",
238793335:"Om metadata om bevarande och kassation ska ärvas från arkivdelen ska detta åsidosätta arvet av metadata från klasserna.",
238793336:"6.1.4",
238793337:"Det ska finnas en tjänst eller funktion för att registrera ett kassationsbeslut för en <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> eller <emphasis>dokumentbeskrivning</emphasis>.",
238793338:"Kassationsbeslutet ska bestå av följande obligatoriska värden.",
238793339:"Bevaras",
238793340:"Kasseras",
238793341:"Bedöms senare",
238793342:"Andra värden kan läggas till.",
238793343:"Obligatoriskt för tilldelning av kassationsbeslut utöver arkivdel och klass.",
238793344:"6.1.5",
238793345:"Det ska gå att manuellt registrera kassationsbeslut, kassationsgrund och bevarandetid för en <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> eller <emphasis>dokumentbeskrivning</emphasis>.",
238793346:"Obligatoriskt om 6.1.4 uppfylls",
238793347:"6.1.6",
238793348:"Bevarandedatumet för en <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> eller <emphasis>dokumentbeskrivning</emphasis> ska kunna beräknas automatiskt utifrån bevarandetiden och datumet då mappen avslutades.",
238793349:"Obligatoriskt om 6.1.4 uppfylls.",
238793350:"6.1.7",
238793351:"Andra regler för beräkning av bevarandedatum bör kunna användas.",
238793352:"6.1.8",
238793353:"Bevarandedatum för en <emphasis>mapp</emphasis>, <emphasis>registrering</emphasis> eller <emphasis>dokumentbeskrivning</emphasis> ska också kunna registreras manuellt. Bevarandetid är då inte obligatorisk.",
238793354:"6.1.9",
238793355:"Det ska gå att stänga av funktionen för arv från klasser och arkivdelar så att metadata om bevarande och kassation inte ärvs av underordnade mappar.",
238793356:"Obligatoriskt för funktionen för arv av kassationskod.",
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
