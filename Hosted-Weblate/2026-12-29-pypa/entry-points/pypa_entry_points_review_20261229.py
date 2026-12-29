from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-entry-points-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
s.mount('https://',HTTPAdapter(max_retries=Retry(total=8,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
def units(query=None):
 url='https://hosted.weblate.org/api/translations/pypa/packaging-python-org/sv/units/?page_size=100'
 if query:url+='&q='+query
 found={}
 while url:
  r=s.get(url,timeout=60);r.raise_for_status();j=r.json()
  found.update({u['id']:u for u in j['results']})
  url=j['next']
  if set(wanted)<=found.keys():break
 return found
translations={
214746950:"Januari 2023: Lade till nyckeln ``archive_info.hashes`` (`diskussion <archive-info-hashes_>`_).",
214746951:"Specifikation för ingångspunkter",
214746952:"*Ingångspunkter* är en mekanism som låter en installerad distribution tillkännage komponenter som den tillhandahåller, så att annan kod kan upptäcka och använda dem. Till exempel:",
214746953:"Distributioner kan ange ingångspunkter i ``console_scripts``, där var och en hänvisar till en funktion. När *pip* eller något annat installationsprogram med stöd för console_scripts installerar distributionen skapar det ett startprogram för kommandoraden för varje ingångspunkt.",
214746954:"Program kan använda ingångspunkter för att läsa in insticksmoduler. Pygments, ett verktyg för syntaxfärgning, kan till exempel använda ytterligare lexikalanalysatorer och stilar från separat installerade paket. Mer information finns i :doc:`/guides/creating-and-discovering-plugins`.",
214746956:"Datamodell",
214746957:"Begreppsmässigt definieras en ingångspunkt av tre obligatoriska egenskaper:",
214746958:"Den **grupp** som en ingångspunkt tillhör anger vilken sorts objekt den tillhandahåller. Gruppen ``console_scripts`` är till exempel till för ingångspunkter som hänvisar till funktioner som kan användas som kommandon, medan ``pygments.styles`` är gruppen för klasser som definierar pygments-stilar. Det är vanligtvis mottagaren som definierar det förväntade gränssnittet. För att undvika namnkonflikter bör mottagare som definierar en ny grupp använda namn som börjar med ett PyPI-namn som mottagarprojektet äger, följt av ``.``. Gruppnamn måste bestå av en eller flera grupper av bokstäver, siffror och understreck, åtskilda med punkter (reguljärt uttryck ``^\\w+(\\.\\w+)*$``).",
214746959:"**Namnet** identifierar ingångspunkten inom dess grupp. Mottagaren avgör den exakta innebörden. För konsolskript är ingångspunktens namn kommandot som används för att starta det. Inom en distribution bör ingångspunkternas namn vara unika. Om olika distributioner tillhandahåller samma namn avgör mottagaren hur sådana konflikter ska hanteras. Namnet får innehålla alla tecken utom ``=``, men får varken börja eller sluta med blanktecken eller börja med ``[``. För nya ingångspunkter rekommenderas enbart bokstäver, siffror, understreck, punkter och bindestreck (reguljärt uttryck ``[\\w.-]+``).",
214746960:"**Objektreferensen** pekar på ett Python-objekt. Den har antingen formen ``importable.module`` eller ``importable.module:object.attr``. Varje del som avgränsas av punkter och kolon är en giltig Python-identifierare. Den är avsedd att slås upp så här::",
214746961:"Vissa verktyg kallar denna sorts objektreferens i sig för en ”ingångspunkt”, i brist på en bättre term, särskilt när den pekar på en funktion som startar ett program.",
214746962:"Det finns också en valfri egenskap. **extras** är en mängd strängar som identifierar valfria funktioner i distributionen som tillhandahåller ingångspunkten. Om de anges kräver ingångspunkten beroendena för dessa funktioner. Se metadatafältet :ref:`metadata_provides_extra`.",
214746963:"Det rekommenderas inte längre att använda extras för en ingångspunkt. Mottagare bör kunna tolka dem från befintliga distributioner men får sedan ignorera dem. Nya publiceringsverktyg behöver inte stödja att extras anges. Hanteringen av extras var knuten till setuptools modell för att hantera ”egg”-paket, medan nyare verktyg som pip och virtualenv använder en annan modell.",
214746964:"Filformat",
214746965:"Ingångspunkter definieras i filen :file:`entry_points.txt` i distributionens katalog :file:`*.dist-info`. För installerade distributioner beskrivs katalogen i :ref:`recording-installed-packages` och för wheel-filer i :ref:`binary-distribution-format`. Filen använder teckenkodningen UTF-8.",
214746966:"Filens innehåll har INI-format och kan läsas av Pythons modul :mod:`configparser`. Configparser behandlar dock som standard namn utan hänsyn till skiftläge, medan ingångspunkternas namn är skiftlägeskänsliga. En skiftlägeskänslig konfigurationstolk kan skapas så här::",
214746967:"Filen med ingångspunkter måste alltid använda ``=`` för att skilja namn från värden, medan configparser även tillåter ``:``.",
214746968:"Konfigurationsfilens avsnitt motsvarar grupper av ingångspunkter, namnen är namn på ingångspunkterna och värdena kodar både objektreferensen och valfria extras. Om extras används anges de som en kommaseparerad lista inom hakparenteser.",
214746969:"I ett värde måste läsare acceptera och ignorera blanksteg, även flera i följd, före eller efter kolon, mellan objektreferensen och den inledande hakparentesen, mellan namnen på extras och de hakparenteser och kolon som avgränsar dem samt efter den avslutande hakparentesen. Syntaxen för extras specificeras formellt i :ref:`dependency-specifiers`. Verktyg som skriver filen rekommenderas att bara infoga ett blanksteg mellan objektreferensen och den inledande hakparentesen.",
214746970:"Användning för skript",
214746971:"Två grupper av ingångspunkter har särskild betydelse vid paketering: ``console_scripts`` och ``gui_scripts``. I båda grupperna bör ingångspunktens namn kunna användas som ett kommando i ett systemskal när paketet har installerats. Objektreferensen pekar på en funktion som anropas utan argument när kommandot körs. Funktionen får returnera ett heltal som används som processens avslutningskod, och att returnera ``None`` motsvarar att returnera ``0``.",
214746972:"Ingångspunkten ``mycmd = mymod:main`` skulle till exempel skapa kommandot ``mycmd`` som startar ett skript av följande slag::",
214746973:"Skillnaden mellan ``console_scripts`` och ``gui_scripts`` påverkar bara Windows. För ``console_scripts`` skapas ett körbart konsolprogram som är kopplat till en konsol och kan använda :py:data:`sys.stdin`, :py:data:`sys.stdout` och :py:data:`sys.stderr` för in- och utmatning. För ``gui_scripts`` skapas ett körbart grafiskt program som kan startas utan konsol men inte kan använda standardströmmarna om inte programkoden omdirigerar dem. Andra plattformar har inte samma åtskillnad.",
214746974:"Installationsverktyg förväntas skapa startprogram för både ``console_scripts`` och ``gui_scripts`` i installationsschemats skriptkatalog. De ansvarar inte för att lägga till katalogen i miljövariabeln ``PATH``, som anger var kommandoradsverktyg söks.",
214746975:"Eftersom filer skapas utifrån namnen och vissa filsystem är skiftlägesokänsliga bör paket undvika namn i dessa grupper som bara skiljer sig åt i skiftläge. Installationsverktygens beteende när namn bara skiljer sig åt i skiftläge är odefinierat.",
214746976:"Oktober 2017: Specifikationen skrevs för att formalisera setuptools befintliga funktion för ingångspunkter (discussion_).",
214746977:"Januari 2026: Ersatte föråldrade direkta referenser till :pep:`508` och :pep:`685` med en hänvisning till :ref:`dependency-specifiers`.",
214746978:"Externt hanterade miljöer",
214746979:"Vissa Python-installationer hanteras helt av användaren som installerade Python. Andra kan tillhandahållas och hanteras på annat sätt, till exempel av operativsystemets pakethanterare i en Linux-distribution eller som en medföljande Python-miljö i ett program med ett särskilt installationsprogram.",
214746980:"Försök att ändra sådana miljöer med vanliga verktyg för Python-paketering kan i bästa fall skapa förvirring och i värsta fall slå ut hela det underliggande operativsystemet. Dokumentation och vägledningar för samverkan räcker bara en bit på vägen för att lösa sådana problem.",
214746981:"Den här specifikationen definierar en markörfil ``EXTERNALLY-MANAGED`` som låter en Python-installation ange för Python-specifika verktyg som ``pip`` att de varken ska installera eller ta bort paket i tolkens standardmiljö för installationer. Verktygen bör i stället vägleda användaren till att använda :ref:`virtual-environments`.",
214746982:"Den standardiserar också en tolkning av ``sysconfig``-schemana så att en Python-specifik pakethanterare som ska installera ett paket för hela tolken kan göra det utan att hamna i konflikt med den externa pakethanteraren och med mindre risk för att skada programvara som den externa pakethanteraren tillhandahåller.",
214746983:"Terminologi",
214746984:"Några termer i den här specifikationen har flera betydelser i de sammanhang som den omfattar. För tydlighetens skull används följande termer i särskilda betydelser:",
214746985:"distro",
}
wanted=set(translations);current=units('state:empty')
translations={i:t for i,t in translations.items() if i in current}
wanted=set(translations)
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if i in (214744586,214744594,214744597):t+=':'
 if 214744511<=i<=214744520:t=t.replace(' ``',': ``',1)
 if i==214744530:t+=':'
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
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
fresh=units('state:empty')
for x in audit:
 u=fresh[x['id']]
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.15)
time.sleep(2)
wanted={x['id'] for x in audit}
checked=units('state:translated')
for x in audit:
 assert checked[x['id']]['target']==[x['after']],x['id']
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
