from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-externally-managed-review-20261229';out.mkdir(exist_ok=True)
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
214746986:"Förkortning av ”distribution”, en samling olika slags programvara som helst har utformats för att fungera tillsammans. I sammanhang som är relevanta för det här dokumentet ingår själva Python-tolken, programvara skriven i Python och programvara skriven på andra språk. Det är alltså den betydelse som används i uttryck som ”Linux-distro” eller ”Berkeley Software Distribution”.",
214746987:"En distribution kan vara ett eget operativsystem, som Debian, Fedora eller FreeBSD. Den kan också vara en överlagrad distribution som installeras ovanpå ett befintligt operativsystem, som Homebrew eller MacPorts.",
214746989:"Den som tillhandahåller en distribution, alltså teamet eller företaget som samlar in och publicerar programvaran och gör nödvändiga ändringar, är dess **distributör**.",
214746990:"paket",
214746991:"En enhet programvara som kan installeras och användas i Python. Det syftar alltså på det som Python-specifika paketeringsverktyg brukar kalla ett :term:`distributionspaket <distribution package>` eller helt enkelt en ”distribution”. Den vardagliga förkortningen ”paket” används i den betydelse som Python Package Index avser.",
214746992:"Det här dokumentet använder inte ”paket” i betydelsen ett importbart namn som innehåller Python-moduler, även om ett distributionspaket ofta består av ett enda importbart paket med samma namn.",
214746993:"Dokumentet använder i allmänhet inte termen ”paket” för installationsenheter i en distributions pakethanterare, såsom ``.deb``- eller ``.rpm``-filer. Vid behov används formuleringar som ”ett paket i en distribution”. (Ofta levereras ett Python-paket inuti ett distributionspaket med ett namn som består av ``python-`` följt av Python-paketets namn.)",
214746994:"Python-specifik pakethanterare",
214746997:"(Conda_ är ett specialfall, eftersom kommandot ``conda`` kan installera mycket mer än bara Python-paket och därför i vissa avseenden liknar en distributions pakethanterare. Eftersom ``conda`` i allmänhet bara arbetar med miljöer som Conda skapat gäller de flesta av farhågorna i dokumentet inte när ``conda`` fungerar som Python-specifik pakethanterare.)",
214746998:"distributionens pakethanterare",
214746999:"Ett verktyg för att installera, uppgradera och/eller ta bort en distributions paket i en installerad instans av distributionen. Det kan installera både Python-paket och andra paket och har därför i allmänhet en egen databas över installerad programvara, fristående från :ref:`databasen över installerade distributioner <recording-installed-packages>`. Exempel är ``apt``, ``dpkg``, ``dnf``, ``rpm``, ``pacman`` och ``brew``. Det viktiga är att om ett paket installerats av distributionens pakethanterare kommer en borttagning eller uppgradering som en Python-specifik pakethanterare kräver i allmänhet att lämna distributionens pakethanterare i ett inkonsekvent tillstånd.",
214747000:"Dokumentet använder också uttryck som ”extern pakethanterare” eller ”systemets pakethanterare” för att i vissa sammanhang syfta på distributionens pakethanterare.",
214747001:"skugga",
214747002:"Att skugga ett installerat Python-paket innebär att ett annat paket prioriteras vid import utan att några filer tas bort från det skuggade paketet. Det kräver flera poster i ``sys.path``: om paket A 2.0 installerar modulen ``a.py`` i en post i ``sys.path`` och paket A 1.0 installerar modulen ``a.py`` i en senare post, returnerar ``import a`` modulen från det förra paketet. Då säger vi att A 2.0 skuggar A 1.0.",
214747003:"Specifikationen har två delar.",
214747004:"För det första beskriver den **ett sätt för distributörer av en Python-tolk att markera att dess paket hanteras utanför Python**. Python-specifika verktyg som pip bör då inte på något sätt ändra de installerade paketen i tolkens globala ``sys.path`` genom att lägga till, uppgradera, nedgradera eller ta bort dem, såvida regeln inte uttryckligen åsidosätts. Den ger också distributören ett sätt att visa hur en virtuell miljö kan användas som alternativ.",
214747005:"Mekanismen måste aktiveras uttryckligen: en Python-tolk som kompilerats från uppströmskällkoden markeras som standard inte på detta sätt. Att köra ``pip install`` med en egenkompilerad tolk eller med en distribution som inte uttryckligen markerat sin tolk fungerar därför som tidigare.",
214747006:"För det andra anger den att **Python-specifika pakethanterare bara bör ändra eller ta bort filer inom de kataloger i sysconfig-schemat där de skulle skapa filer** när de installerar paket i en tolks globala sammanhang, antingen för en omarkerad tolk eller när markeringen åsidosätts. En distributör av en Python-tolk kan då skapa två kataloger, en för paket som distributören hanterar och en för paket som slutanvändaren installerar och som distributören inte hanterar. Då kan installation av de senare paketen inte ta bort eller skriva över filer som den externa pakethanteraren äger.",
214747007:"Markera en tolk som hanterad av en extern pakethanterare",
214747008:"Innan ett Python-specifikt installationsprogram för paket, alltså ett verktyg som pip, installerar ett paket i en viss Python-miljö bör det som standard göra följande kontroller:",
214747009:"Körs det utanför en virtuell miljö? Det kan avgöras genom att kontrollera om ``sys.prefix == sys.base_prefix``.",
214747010:"Finns en fil med namnet ``EXTERNALLY-MANAGED`` i katalogen som identifieras av ``sysconfig.get_path(\"stdlib\", sysconfig.get_default_scheme())``?",
214747011:"Om båda villkoren är sanna bör installationsprogrammet avslutas med ett felmeddelande som anger att paketinstallation i den här Python-tolkens katalog är inaktiverad utanför en virtuell miljö.",
214747012:"Installationsprogrammet bör låta användaren åsidosätta reglerna, till exempel med kommandoradsflaggan ``--break-system-packages``. Alternativet bör vara avstängt som standard och signalera att det är riskabelt att använda.",
214747013:"Filen ``EXTERNALLY-MANAGED`` är en metadatafil i INI-format som ska kunna läsas av standardbibliotekets configparser_-modul. Om filen kan tolkas med ``configparser.ConfigParser(interpolation=None)`` med UTF-8-kodning och innehåller avsnittet ``[externally-managed]``, bör installationsprogrammet söka efter ett felmeddelande i filen och skriva ut det som en del av sitt felmeddelande. Om det första elementet i tupeln från ``locale.getlocale(locale.LC_MESSAGES)``, alltså språkkoden, inte är ``None``, bör det söka efter meddelandet i en nyckel med namnet ``Error-`` följt av språkkoden. Om nyckeln saknas och språkkoden innehåller ett understreck eller bindestreck bör det söka efter en nyckel med namnet ``Error-`` följt av delen före understrecket eller bindestrecket. Om ingen av dessa finns, eller om språkkoden är ``None``, bör det söka efter nyckeln ``Error``.",
214747014:"Om installationsprogrammet inte hittar något felmeddelande i filen, antingen för att filen inte kan tolkas eller för att en lämplig felnyckel saknas, bör det använda ett eget fördefinierat felmeddelande som föreslår att användaren skapar en virtuell miljö för att installera paket.",
214747015:"Programvarudistributörer som har en icke Python-specifik pakethanterare som hanterar bibliotek i sin Python-distributions ``sys.path`` bör i allmänhet leverera en fil med namnet ``EXTERNALLY-MANAGED`` i standardbibliotekets katalog. Debian kan till exempel leverera filen ``/usr/lib/python3.9/EXTERNALLY-MANAGED`` med ett innehåll i stil med",
214747016:"vilket ger användaren användbar information som är relevant för distributionen vid försök att installera ett paket. Översättningar kan vid behov anges i samma fil:",
214747017:"I vissa sammanhang, till exempel behållaravbilder för ett enda program som inte uppdateras efter att de skapats, kan distributören välja att utelämna filen ``EXTERNALLY-MANAGED``. Då kan användare installera vad de vill, som i dag, utan att manuellt åsidosätta regeln.",
214747018:"Skrivning enbart till det avsedda ``sysconfig``-schemat",
214747019:"Ett installationsprogram för Python-paket installerar vanligtvis i kataloger i ett schema som returneras av standardbibliotekets paket ``sysconfig``. Normalt är det schemat från ``sysconfig.get_default_scheme()``, men beroende på konfigurationen, till exempel ``pip install --user``, kan ett annat schema användas.",
214747020:"När installationsprogrammet installerar enligt ett ``sysconfig``-schema anger specifikationen att programmet aldrig bör ändra eller ta bort filer utanför schemat. Om det till exempel uppgraderar ett paket som redan installerats i en katalog utanför schemat, kanske i ett annat schemas katalog, bör det lämna de befintliga filerna orörda.",
214747021:"Om installationsprogrammet trots detta skuggar en befintlig installation vid en uppgradering rekommenderar vi att det ger en varning när körningen avslutas.",
214747022:"Om installationsprogrammet installerar på en plats utanför ett ``sysconfig``-schema, till exempel med ``pip install --target``, gäller inte det här underavsnittet.",
214747023:"Rekommendationer för distributioner",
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
