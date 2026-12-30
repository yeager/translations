from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-install-review-20261229';out.mkdir(exist_ok=True)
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
214748474:"Eller mer allmänt, tänk om du vill installera ett program och sedan låta det vara? Om ett program fungerar kan varje ändring av dess bibliotek eller bibliotekens versioner få programmet att sluta fungera.",
214748475:"Och tänk om du inte kan installera :term:`paket <Distribution Package>` i den globala katalogen site-packages, till exempel på en delad värd?",
214748476:"I alla dessa fall kan virtuella miljöer hjälpa dig. De har egna installationskataloger och delar inte bibliotek med andra virtuella miljöer.",
214748477:"Det finns för närvarande två vanliga verktyg för att skapa virtuella Python-miljöer:",
214748478:":doc:`venv <python:library/venv>` är tillgängligt som standard i Python 3.3 och senare och installerar :ref:`pip` i skapade virtuella miljöer i Python 3.4 och senare. Python-versioner före 3.12 installerade även :ref:`setuptools`.",
214748479:":ref:`virtualenv` måste installeras separat men stöder Python 2.7+ och Python 3.3+. Som standard installeras :ref:`pip`, :ref:`setuptools` och :ref:`wheel` i skapade virtuella miljöer. Observera att ``setuptools`` inte längre ingår som standard från Python 3.12 och att ``virtualenv`` följer samma beteende.",
214748480:"Grundläggande användning ser ut så här:",
214748481:"Med :doc:`venv <python:library/venv>`:",
214748482:"Med :ref:`virtualenv`:",
214748483:"Mer information finns i dokumentationen för :doc:`venv <python:library/venv>` eller :doc:`virtualenv <virtualenv:index>`.",
214748484:"Kommandot :command:`source` i Unix-skal säkerställer att den virtuella miljöns variabler ställs in i det aktuella skalet och inte i en underprocess som sedan försvinner utan någon användbar effekt.",
214748485:"I båda fallen ovan bör Windows-användare *inte* använda kommandot :command:`source` utan i stället köra skriptet :command:`activate` direkt från kommandoskalet så här:",
214748486:"Det kan bli omständligt att hantera flera virtuella miljöer direkt. Därför introducerar :ref:`handledningen om beroendehantering <managing-dependencies>` verktyget :ref:`Pipenv`, som automatiskt hanterar en separat virtuell miljö för varje projekt och program du arbetar med.",
214748487:"Installera med pip",
214748488:":ref:`pip` är det rekommenderade installationsprogrammet. Nedan går vi igenom de vanligaste användningsfallen. Mer information finns i :doc:`dokumentationen för pip <pip:index>`, som innehåller en fullständig :doc:`referensguide <pip:cli/index>`.",
214748489:"Installera från PyPI",
214748490:"Det vanligaste sättet att använda :ref:`pip` är att installera från :term:`Python Package Index <Python Package Index (PyPI)>` med en :term:`kravspecifikation <Requirement Specifier>`. En kravspecifikation består vanligen av ett projektnamn följt av en valfri :term:`versionsangivelse <Version Specifier>`. En fullständig beskrivning av de angivelser som stöds finns i :ref:`specifikationen för versionsangivelser <version-specifiers>`. Här följer några exempel.",
214748491:"För att installera den senaste versionen av ”SomeProject”:",
214748492:"För att installera en viss version:",
214748493:"För att installera en version som är större än eller lika med en version och mindre än en annan:",
214748494:"För att installera en version som är :ref:`kompatibel <version-specifiers-compatible-release>` med en viss version: [4]_",
214748495:"I det här fallet innebär det att installera en version som matchar ”==1.4.*” och samtidigt är ”>=1.4.2”.",
214748496:"Källdistributioner och wheel-arkiv",
214748497:":ref:`pip` kan installera från både :term:`källdistributioner (sdist) <Source Distribution (or \"sdist\")>` och :term:`wheel-arkiv <Wheel>`. Om båda finns på PyPI föredrar pip dock ett kompatibelt :term:`wheel-arkiv <Wheel>`. Du kan åsidosätta pips standardbeteende genom att till exempel använda alternativet :ref:`--no-binary <pip:install_--no-binary>`.",
214748498:":term:`Wheel-arkiv <Wheel>` är ett förbyggt :term:`distributionsformat <Distribution Package>` som ger snabbare installation än :term:`källdistributioner (sdist) <Source Distribution (or \"sdist\")>`, särskilt när ett projekt innehåller kompilerade tillägg.",
214748499:"Om :ref:`pip` inte hittar något wheel-arkiv att installera bygger det ett lokalt och lagrar det i cachen för framtida installationer, så att källdistributionen inte behöver byggas om senare.",
214748500:"Uppgradera ett redan installerat ``SomeProject`` till den senaste versionen från PyPI.",
214748501:"Installera i användarens katalog",
214748502:"För att installera :term:`paket <Distribution Package>` enbart för den aktuella användaren, använd flaggan ``--user``:",
214748503:"Mer information finns i avsnittet `User Installs <https://pip.pypa.io/en/latest/user_guide/#user-installs>`_ i pips dokumentation.",
214748504:"Observera att flaggan ``--user`` inte har någon effekt i en virtuell miljö. Alla installationskommandon påverkar den virtuella miljön.",
214748505:"Om ``SomeProject`` definierar kommandoradsskript eller konsolstartpunkter gör ``--user`` att de installeras i binärkatalogen under `user base`_, som kanske redan finns i skalets :envvar:`PATH`. Från version 10 visar pip en varning när skript installeras i en katalog utanför :envvar:`PATH`. Om skripten inte är tillgängliga i skalet efter installationen behöver du lägga till katalogen i :envvar:`PATH`:",
214748506:"I Linux och macOS kan du hitta användarbasens binärkatalog genom att köra ``python -m site --user-base`` och lägga till ``bin`` sist. Detta skriver exempelvis vanligen ut ``~/.local``, där ``~`` ersätts med den absoluta sökvägen till hemkatalogen. Lägg då till ``~/.local/bin`` i ``PATH``. Du kan ställa in ``PATH`` permanent genom att `ändra ~/.profile <modifying ~/.profile_>`__.",
214748507:"I Windows kan du hitta användarbasens binärkatalog genom att köra ``py -m site --user-site`` och ersätta ``site-packages`` med ``Scripts``. Ett exempel på utdata är ``C:\\Users\\Username\\AppData\\Roaming\\Python36\\site-packages``, och då behöver du lägga till ``C:\\Users\\Username\\AppData\\Roaming\\Python36\\Scripts`` i ``PATH``. Du kan ändra ditt ``PATH`` permanent i `Kontrollpanelen <Control Panel_>`_. Du kan behöva logga ut för att ändringarna i ``PATH`` ska börja gälla.",
214748508:"Installera en lista med krav som anges i en :ref:`kravfil <pip:Requirements Files>`.",
}
wanted=set(translations);current=units('state:empty')
translations={i:t for i,t in translations.items() if i in current}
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
