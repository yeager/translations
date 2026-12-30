from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-intro-review-20261230';out.mkdir(exist_ok=True)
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
238792041:"sv",
238792042:"Noark 5",
238792043:"version 5.0",
238792044:'<pubdate>2018-12-06</pubdate> <edition>1</edition>',
238792045:"git-utgåvan",
238792046:"Norsk arkivstandard",
238792047:"<city>Oslo</city>",
238792048:'<publisher> <publishername>Arkivverket</publishername> <placeholder type="address" id="0"/> </publisher>',
238792049:"”Lagar, föreskrifter, domstolsavgöranden och andra beslut av offentliga myndigheter omfattas inte av skydd enligt denna lag. Detsamma gäller förslag, utredningar, uttalanden och liknande som rör offentlig myndighetsutövning och som har avgetts av en offentlig myndighet, ett offentligt tillsatt råd eller en offentligt tillsatt kommitté, eller som har getts ut av det allmänna. Även officiella översättningar av sådana texter saknar skydd enligt denna lag.”",
238792050:'Den här specifikationen omfattas av undantagen i 14 § i den norska upphovsrättslagen<placeholder type="footnote" id="0"/>, och skyddas inte av upphovsrätten.',
238792051:"Vidareförmedling och användning i källformat (RST) och kompilerad form (XML, HTML, PDF, PostScript, RTF och så vidare) är tillåten både med och utan ändringar.",
238792052:"Förord till version 5.0",
238792053:"Den här versionen av Noark 5 innebär den största förändringen av standarden sedan den lanserades 2008. Kapitlen har fått en ny struktur, stora delar av texten har skrivits om och flera kapitel från tidigare versioner har tagits bort. Det är främst kapitel i det som tidigare kallades ”Komplett” som inte har förts vidare. De innehöll endast frivilliga krav som aldrig ingick i systemgodkännandet och som till stor del inte har underhållits sedan standarden först kom. Det innebär också att vi frångår begreppen ”inre kärna”, ”yttre kärna” och ”komplett” och i stället renodlar ”Noark 5-kärna” som ett begrepp, oberoende av hur kraven genomförs i en lösning eller systemarkitektur.",
238792054:"Förändringarna är så stora att standarden framstår i ny form. Det är därför viktigt att understryka att själva standardiseringen, alltså det som standardiseras (metadata, datamodell/arkivstruktur och obligatoriska krav), i stort sett förs vidare oförändrad. Det rör sig alltså om en omskrivning av Noark 5.",
238792055:"Syftet med omskrivningen har varit att förenkla standarden och tydliggöra hur den är avsedd att användas. Noark 5 definierar inget system eller någon typ av system. Standarden kan inte användas som kravspecifikation, men ska kunna ge stöd för olika typer av lösningar för arkivbildning. Målet är och har varit att undvika att standarden leder till universallösningar som används för alla typer av processer.",
238792056:"Oslo, 2018",
238792057:"Inledning",
238792058:"Noark är en norsk standard för arkivbildning och dokumenthantering som har utvecklats och underhålls av riksarkivarien. Syftet är att bidra till enklare och säkrare kontroll av hanteringen av arkivhandlingar. Standarden innehåller därför krav på infångning, förvaltning, användning och hantering av arkivhandlingar när de inte längre behövs.",
238792059:'Arkivhandlingar i vid mening härleds ur en sammanställning av arkivlagens arkivbegrepp och dokumentbegrepp, det vill säga varje logiskt avgränsad informationsmängd som skapats som ett led i ett offentligt organs verksamhet och lagrats på ett medium för senare läsning, avlyssning, visning eller överföring. Det kan vara allt från pappersdokument och digitaliserade pappersdokument till innehåll i datafält. Det centrala med arkivhandlingar är att informationen är <emphasis>logiskt</emphasis> avgränsad och att den har tillhörande metadata som beskriver i vilket sammanhang handlingen uppstod och vilken typ av aktivitet den dokumenterar eller ingår i.',
238792060:"Noark 5 anger regler för infångning och frysning av dokument och metadata och definierar och standardiserar metadata och ett uttagsformat. Detta ska stödja verksamheternas behov av att skapa och underhålla autentiska, tillförlitliga och användbara arkivhandlingar samt skydda handlingarnas integritet så länge det behövs.",
238792061:"Historik",
238792062:"Noark (Norskt arkivsystem) utarbetades ursprungligen som en kravspecifikation för elektroniska journalsystem i statsförvaltningen 1984 och etablerades snabbt som de facto-standard. Den utvecklades vidare med nya rapporter 1987 (Noark-2) och 1994 (Noark-3). Vidareutvecklingen omfattade dels modernisering i takt med den tekniska utvecklingen, dels utvidgningar av systemens informationsinnehåll och funktionalitet.",
238792063:"År 1995 utarbetades en motsvarande kravspecifikation för den kommunala sektorn. Koark byggde på samma principer som Noark men hade vissa tillägg som var särskilt anpassade till kommunernas behov, exempelvis politisk ärendehantering i en särskild modul för möten och utskott.",
238792064:"Noark-4, som kom 1999, omfattade specifikationerna i Koark och blev en gemensam standard för offentlig förvaltning. Noark-4 förde standarden ett långt steg vidare genom att specificera ett fullständigt elektroniskt arkivsystem som var integrerat med e-post och allmänna ärendehanteringssystem.",
238792065:"Den första versionen av Noark 5 kom 2008 och förkortningen ändrades till att betyda Norsk arkivstandard. Den här versionen av standarden har uppdaterats och underhållits kontinuerligt, och nya versioner har löpande publicerats på Arkivverkets webbplats. Standarden specificerar krav på en arkivkärna som är avsedd att ingå som arkivbildningskomponent i andra lösningar, ofta kallade facksystem.",
238792066:"Användningsområden för Noark 5",
238792067:"Utgångspunkten för standarden är journalföring, där kronologi är huvudprincipen för ”ordnande”. Den ska dock även kunna användas för andra typer av arkivbildning där handlingarna bäst bevaras i en logisk mappstruktur. Standarden vidareför den norska offentliga förvaltningens tradition av journalföring men har generaliserats för att även passa andra typer av dokumentation av transaktioner. Alla aktiviteter som skapar dokument som det är viktigt att bevara och återfinna i autentisk form under en kortare eller längre tid ska i princip ingå i en lösning för arkivbildning. Detta gäller oavsett om dokumenten ingår i traditionell ärendehantering, hur många år de ska bevaras eller om de ska levereras till en arkivdepå.",
238792068:"Standarden har utformats ur ett helhetsperspektiv med utgångspunkt i arkivets funktion i en elektronisk miljö. Huvudfokus har hela tiden varit att fastställa en uppsättning krav som kan säkerställa att de lösningar som utvecklas leder till en ansvarsfull hantering av elektroniska arkiv.",
238792069:"Standardens tillämpningsområde – skyldigheten att journalföra",
238792070:"Standardens formella tillämpningsområde är dokument som omfattas av skyldigheten att journalföra. I 11 § i den norska arkivförordningen anges att offentliga organ ska använda system som följer kraven i Noark-standarden för elektronisk journalföring och arkivering av dokument som omfattas av journalföringsskyldigheten.",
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
