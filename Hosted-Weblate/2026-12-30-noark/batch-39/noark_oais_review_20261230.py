from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-oais-review-20261230';out.mkdir(exist_ok=True)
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
238793483:"Krav på migrering mellan Noark-lösningar",
238793484:"6.3.1",
238793485:"Det ska gå att exportera alla metadata som definieras i denna standard med tillhörande dokument enligt leveransformatet.",
238793486:"6.3.2",
238793487:"Det bör gå att importera alla metadata som definieras i denna standard med tillhörande dokument enligt leveransformatet.",
238793488:"6.3.3",
238793489:"Det bör gå att exportera delar av arkivstrukturen, exempelvis en arkivdel eller en klass.",
238793490:"6.3.4",
238793491:"Det bör gå att importera delar av arkivstrukturen, exempelvis en arkivdel eller en klass.",
238793492:"6.3.5",
238793493:"En logg ska skapas över alla metadataelement och dokument som inte kan importeras samt över andra fel som eventuellt uppstår under importen.",
238793494:"Obligatoriskt vid import.",
238793495:"6.3.6",
238793496:"När en import görs ska en loggfil skapas med information om hur importen har gått, exempelvis antalet metadataelement och dokument. Loggfilen ska också innehålla en förteckning över alla metadataelement och dokument som inte har kunnat importeras.",
238793497:"Leverans",
238793498:"En <emphasis>leverans</emphasis> innebär att arkivmaterial överförs från arkivbildaren till en arkivdepå. Offentliga organ ska leverera arkivmaterial som omfattas av ett bevarandebeslut. Huvudregeln är att arkivmaterialet ska levereras 25 år efter att det skapades, eftersom det då antas ha upphört att användas i administrationen. Vid en leverans överförs dispositionsrätten över materialet från arkivbildaren till arkivdepån. Efter leveransen ansvarar arkivdepån för att underhålla och tillgängliggöra materialet.",
238793499:"När pappersarkiv levereras flyttas arkivmaterialet från arkivbildarens lokaler till arkivdepån. Elektroniskt arkivmaterial levereras som ett <emphasis>arkivuttag</emphasis> bestående av dokumentfiler med tillhörande metadata. Arkivbildaren ansvarar för att framställa arkivuttaget och skicka en kopia till arkivdepån. Utöver arkivuttaget ska en övergripande dokumentation av uttaget enligt Riksarkivarens ADDML-standard följa med. Tillsammans utgör detta en arkivversion. Nedan beskrivs innehållet i en arkivversion närmare.",
238793500:"I de flesta fall överförs elektroniskt arkivmaterial först genom <emphasis>deponering</emphasis> och får senare status som levererat när det är 25 år gammalt. Ordningen med deponering före leverans har införts för att säkerställa att arkivuttag framställs medan lösningarna fortfarande är i drift. Sådana tidiga överföringar formaliseras inte som leveranser eftersom arkivbildaren fortfarande måste ansvara för att betjäna sig själv och sina användare. Arkivdepån kan normalt inte ta över ansvaret för betjäningen av aktiva lösningar. Arkivbildaren får alltså inte radera material som har deponerats innan det har fått status som levererat.",
238793501:"Övergången från deponering till leverans sker normalt när den yngsta delen av materialet är 25 år gammal. Om arkivuttaget består av årgångsfiler kan övergången ske successivt för varje årgång vid 25 års ålder, när förhållandena praktiskt medger det.",
238793502:"Vid övergången från deponering till leverans kan det bli aktuellt att framställa och överföra en ny arkivversion. Det gäller om informationen i produktionssystemet har korrigerats efter deponeringen, exempelvis genom genomförd kassation eller ändringar av avskärmningen av metadata eller dokument. Framställningen av ett arkivuttag förutsätts dock vara organiserad så att det endast omfattar avslutade delar eller perioder från den aktuella lösningen.",
238793503:"I detta kapitel görs ingen åtskillnad mellan deponering och leverans. När begreppet leverans används här omfattar det både deponering och leverans.",
238793504:"Övergripande krav på Riksarkivarens bestämmelser och OAIS",
238793505:"<emphasis>Föreskrift till arkivlagen av den 17 december 2017 om kompletterande tekniska och arkivfackliga bestämmelser om behandling av offentliga arkiv (riksarkivarens föreskrift), kapitel 5</emphasis> innehåller övergripande krav på elektroniskt arkivmaterial som ska levereras eller överföras som depositum till Arkivverket.",
238793506:"En deponering eller leverans från Noark 5 ska bestå av arkivhandlingar, journalrapporter, metadata till arkivhandlingarna och en ändringslogg. Detta är alltså data som exporteras från produktionssystemet, och samlingsbeteckningen är ett <emphasis>arkivuttag</emphasis>. Därutöver ska leveransen innehålla dokumentation av själva arkivuttaget. Dokumentationen utgörs av en fil som heter <emphasis role=\"strong\">arkivuttrekk.xml</emphasis> samt XML-scheman för alla XML-filer i uttaget. Riksarkivarens bestämmelser använder begreppet <emphasis>arkivversion</emphasis> för en samlad leverans som består av både arkivuttag och dokumentation.",
238793507:"Arkivhandlingarna ska levereras i giltiga <emphasis>arkivformat</emphasis>. Det är format som fastställts i § 5-17 i riksarkivarens föreskrift.",
238793508:"Återstoden av innehållet i arkivversionen utgörs av strukturerad information och ska levereras i XML-format.",
238793509:"Utöver själva leveranspaketet ska en fil med namnet <emphasis role=\"strong\">info.xml,</emphasis> också överföras separat. Den innehåller övergripande information om deponeringen eller leveransen, se § 5-31 i riksarkivarens föreskrift.",
238793510:"ISO 14721 OAIS (Open Archival Information System) är en internationell standard för långtidslagring av digitala objekt. OAIS är en referens- och begreppsmodell, inte en implementeringsmodell. Standarden beskriver vilka funktioner som måste finnas i ett elektroniskt arkiv och hur information som levereras, långtidslagras och görs tillgänglig för allmänheten ska organiseras. Centralt i OAIS är att alla objekt som ska bevaras måste utgöra självständiga och självförklarande enheter. Dessa enheter kallas <emphasis>informationspaket</emphasis> (Information Packages). Ett arkivuttag ska ingå i en huvudtyp av sådana paket, nämligen en leveranspaketstyp, SIP (Submission Information Package). OAIS definierar också andra typer av paket. För arkivering i depå beskrivs en AIP (Archival Information Package), och för tillgängliggörande definieras en DIP (Dissemination Information Package). En arkivversion enligt Riksarkivarens bestämmelser motsvarar alltså OAIS-standardens leveranspaket (SIP). I resten av kapitlet används därför begreppet <emphasis>leveranspaket</emphasis>.",
238793511:"Ett leveranspaket består av två huvudtyper av information, <emphasis>innehållsinformation</emphasis> (Content Information) och <emphasis>bevarandebeskrivande information</emphasis> (Preservation Description Information). Innehållsinformationen i ett leveranspaket enligt Noark 5 är arkivhandlingar och journalrapporter. Det är dokumenten och journalerna, och det budskap deras innehåll förmedlar, som ska bevaras.",
238793512:"Den bevarandebeskrivande informationen utgörs av de metadata och loggar som beskrivs i Noark 5. En viktig uppgift för den bevarandebeskrivande informationen är att upprätthålla själva innehållets integritet och autenticitet. Dessutom består en del av den bevarandebeskrivande informationen av en tredje typ av information, nämligen <emphasis>representationsinformation</emphasis> (Representation Information). Den kallas också tekniska metadata och behövs för att vi ska kunna tolka, förstå och använda elektronisk information. I ett leveranspaket enligt Noark 5 tillhör XML-schemana denna typ.",
238793513:"OAIS grupperar den bevarandebeskrivande informationen, det vill säga metadata, i fem typer.",
238793514:"<emphasis>Referensinformation</emphasis> (Reference Information). Alla dokument i leveranspaketet måste ha en entydig identifikation. Grupper av metadata (arkivenheter) måste också kunna identifieras entydigt genom sitt systemID.",
238793515:"<emphasis>Proveniensinformation</emphasis> (Provenance Information). Dokumentation av arkivhandlingarnas ursprung, exempelvis vem som är arkivbildare.",
238793516:"<emphasis>Kontextinformation</emphasis> (Context Information). De flesta metadata i leveranspaketet dokumenterar arkivhandlingarnas omgivning. Dokumenten måste knytas till de aktiviteter och processer som har skapat dem. Det måste framgå <emphasis>när</emphasis> dokumenten skapades, <emphasis>vem</emphasis> som skapade dem och <emphasis>vad</emphasis> de innehåller. Det är också viktigt att knyta dokumenten till andra dokument som de hör samman med, exempelvis vilka dokument som ingår i en gemensam mapp eller har uppstått när samma typ av aktivitet utförts.",
238793517:"<emphasis>Information som bevarar integritet och autenticitet</emphasis> (Fixity Information). Både dokument och filer med metadata måste förses med en kontrollsumma som ger en garanti för att integriteten och autenticiteten upprätthålls. Det innebär att dokumenten är vad de utger sig för att vara och att innehållet i dokument och metadata inte ändras efter överföringen till arkivdepån.",
238793518:"<emphasis>Åtkomstinformation</emphasis> (Access Rights Information). Vissa dokument ska vara undantagna från offentlighet eller föremål för andra insynsbegränsningar även efter överföringen till depån.",
238793519:'<emphasis role="strong">Övergripande krav på arkivuttag</emphasis>',
238793520:"Övergripande krav på arkivuttag",
238793521:"6.4.1",
238793522:"Det ska gå att framställa arkivuttag bestående av arkivhandlingar, journalrapporter, metadata, ändringslogg och XML-scheman.",
238793523:"Obligatoriskt vid leverans till arkivdepå.",
238793524:"6.4.2",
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
