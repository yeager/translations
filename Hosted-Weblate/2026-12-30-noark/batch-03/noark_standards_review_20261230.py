from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-standards-review-20261230';out.mkdir(exist_ok=True)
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
238792094:"I arbetet med Noark 5 har man utgått från relevanta internationella standarder, både när standarden först utarbetades och när den senare bearbetades vidare.",
238792095:"Följande har varit och är de mest relevanta:",
238792096:"ISO 15489:2016 Information and documentation - Records Management. Detta är en internationell standard för dokumentationsförvaltning.",
238792097:"MoReq - Modular Requirements for Records Systems (EU-kommissionen 2002). Detta är en EU-standard för dokumentationsförvaltning som bygger på ISO 15489. MoReq2010 kom 2011.",
238792098:"ISO 16175 Information and documentation — Principles and functional requirements for records in electronic office environments. Standarden finns i tre delar och ställer funktionella krav på dokumentationsförvaltningssystem och verksamhetssystem som ska hantera dokumentation.",
238792099:"NS/ISO 30300-serien (30300:2011 och 30301:2011 Information och dokumentation – Ledningssystem för dokumentation – Grunder och terminologi samt 30301 Krav). Detta är standarder för ledningssystem i samma ”familj” som serierna ISO 27000, 14000 och 9000.",
238792100:"ISO 23081-1: 2004 Information and Documentation - Records Management Processes - Metadata for Records. Detta är en internationell standard för metadata.",
238792101:"ISO 14721: 2002 Reference Model for an Open Archival Information System (OAIS). Detta är en ISO-standard för bevarande av arkiv.",
238792102:"Data Dictionary for Preservation Metadata: Final Report of the PREMIS Working Group (OCLC och RLG 2005). PREMIS står för Preservation Metadata: Implementation Strategies. PREMIS Working Group beskriver en modell, en kärna av metadata, som kan användas för allt digitalt bevarande oavsett dokumenttyp eller bevarandestrategi.",
238792103:"De internationella standarderna för dokumenthantering och arkivdepåer är direkt knutna till Noark 5. Där kraven i standarderna har haft stor relevans för norska förhållanden har vi använt dem i närmast direkt översättning. Där relevansen har varit mindre har vi sett till att kraven i Noark 5 tar hänsyn till dem så långt det varit möjligt med hänsyn till de särskilda förhållandena inom norsk förvaltningspraxis och rätt.",
238792104:"Noark 5 i dokumentationsförvaltningen",
238792105:"Det norska ordet dokumentasjonsforvaltning har valts som översättning av <emphasis>records management</emphasis> i internationella standarder som ISO 15489, ISO 30300-serien och MoReq2010. Det motsvarar det som man i norsk tradition tidigare kallade arkivdanning, arkivbildning.",
238792106:"Enligt dessa internationella standarder ska dokumentationsförvaltningen i en verksamhet säkerställa effektiv och systematisk kontroll över skapande, mottagande, underhåll, användning och avveckling av <emphasis>dokumentation</emphasis>. Detta omfattar processer för att fånga in och bevara bevis på och information om verksamhetsaktiviteter och transaktioner i form av <emphasis>dokumentation</emphasis>.",
238792107:"<emphasis>Dokumentasjon</emphasis> är den norska översättningen av det engelska ordet <emphasis>record</emphasis> så som det används i dessa standarder. Noark 5 utvecklades innan standarderna översattes till norska och tog därför inte hänsyn till dessa översättningar. I Noark 5 valdes <emphasis>registrering</emphasis> som norsk översättning av record. Det är därför det begreppet som används i den fortsatta texten.",
238792108:"En <emphasis>registrering</emphasis> betecknar information som en organisation eller person skapar, tar emot och underhåller som bevis och tillgång, som ett led i att uppfylla rättsliga skyldigheter eller i en affärstransaktion. Bevis innebär att det finns dokumentation av en transaktion, medan en tillgång är allt som har värde för verksamheten.",
238792109:"<emphasis>Registreringar</emphasis> är med andra ord de informationsobjekt som har ett värde för verksamheten och är tillräckligt viktiga för att verksamheten vill bevara dem under kortare eller längre tid så att de kan användas för att bevisa något. En <emphasis>registrering</emphasis> blir därmed bevarandeobjektet i ett system som innehåller arkivinformation och definieras efter en logisk funktions- eller informationstyp. En registrering består av ett informationsinnehåll och metadata som beskriver sammanhang, innehåll och struktur.",
238792110:"Enligt ISO 30300 ska en <emphasis>registrering</emphasis> ha följande fyra grundläggande egenskaper:",
238792111:"<emphasis role=\"strong\">Tillförlitlighet</emphasis> – en tillförlitlig <emphasis>registrering</emphasis> har ett innehåll som man kan lita på är en fullständig och korrekt återgivning av de transaktioner, aktiviteter och fakta som ska dokumenteras. Den ska kunna ligga till grund för efterföljande transaktioner och aktiviteter.",
238792112:"<emphasis role=\"strong\">Autenticitet</emphasis> – <emphasis>registreringen</emphasis> är vad den utger sig för att vara, har skapats av den som uppges ha skapat den och har skapats vid den tidpunkt som anges.",
238792113:"<emphasis role=\"strong\">Integritet</emphasis> – innebär att <emphasis>registreringen</emphasis> är fullständig och oförändrad, det vill säga skyddad mot ändringar.",
238792114:"<emphasis role=\"strong\">Användbarhet</emphasis> – innebär att <emphasis>registreringen</emphasis> kan återfinnas, hämtas fram, presenteras och tolkas. I efterhand bör den kunna presenteras i direkt samband med den verksamhetsaktivitet eller transaktion som gav upphov till den.",
238792115:"Dokumentationsförvaltning innebär alltså att verksamheten ska kunna dokumentera att en handling användes vid en viss tidpunkt och i ett visst sammanhang. Metadata som stöder autenticitet ska styrka handlingens äkthet och trovärdighet, bland annat genom att ge mottagaren uppgifter som kan användas för att kontrollera handlingens innehåll och avsändare. Utan sådana metadata saknar handlingen värde som arkivhandling, det vill säga som dokumentation.",
238792116:"Dokumentationsförvaltning skiljer sig därmed från en något enklare hantering av dokument på följande sätt:",
238792117:'<emphasis role="strong">Lösningar för dokumenthantering jämfört med dokumentationsförvaltning</emphasis>',
238792118:"Lösningar för dokumenthantering",
238792119:"Lösningar för dokumentationsförvaltning",
238792120:"Kan tillåta att dokument ändras och/eller finns i flera versioner utan kontroll av vilken version som är den slutliga.",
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
