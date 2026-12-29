from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-plugins-cli-review-20261229';out.mkdir(exist_ok=True)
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
214744814:'`Använda namnkonventioner <Using naming convention_>`_.',
214744815:'`Använda namnrymdspaket <Using namespace packages_>`_.',
214744816:'`Använda paketmetadata <Using package metadata_>`_.',
214744817:'Använda namnkonventioner',
214744818:'Om alla insticksprogram för din applikation följer samma namnkonvention kan du använda :func:`pkgutil.iter_modules` för att hitta alla moduler på den översta nivån som följer konventionen. Exempelvis använder `Flask`_ namnkonventionen ``flask_{plugin_name}``. Om du ville hitta alla installerade Flask-insticksprogram automatiskt:',
214744819:'Om du hade både insticksprogrammen `Flask-SQLAlchemy`_ och `Flask-Talisman`_ installerade skulle ``discovered_plugins`` då vara:',
214744820:'Med namnkonventioner för insticksprogram kan du också fråga Python Package Index efter alla paket som följer din namnkonvention via dess :ref:`API för enkla paketförråd <simple-repository-api>`.',
214744821:'Använda namnrymdspaket',
214744822:':doc:`Namnrymdspaket <packaging-namespace-packages>` kan användas för att ange var insticksprogram ska placeras och ger också ett sätt att hitta dem. Om du till exempel gör underpaketet ``myapp.plugins`` till ett namnrymdspaket kan andra :term:`distributionspaket <Distribution Package>` tillhandahålla moduler och paket i den namnrymden. När de har installerats kan du använda :func:`pkgutil.iter_modules` för att hitta alla moduler och paket som installerats under namnrymden:',
214744823:'Om du anger ``myapp.plugins.__path__`` för :func:`~pkgutil.iter_modules` söker funktionen bara efter moduler direkt under den namnrymden. Om du till exempel har installerat distributioner som tillhandahåller modulerna ``myapp.plugins.a`` och ``myapp.plugins.b`` skulle ``discovered_plugins`` i detta fall vara:',
214744824:'Det här exemplet använder ett underpaket som namnrymdspaket (``myapp.plugins``), men det går också att använda ett paket på den översta nivån för detta ändamål (till exempel ``myapp_plugins``). Valet av namnrymd är en smaksak, men vi rekommenderar inte att du gör projektets huvudsakliga paket på den översta nivån (``myapp`` i detta fall) till ett namnrymdspaket för insticksprogram. Ett felaktigt insticksprogram kan då få hela namnrymden att sluta fungera, vilket i sin tur kan göra att projektet inte går att importera. För att metoden med ett underpaket som namnrymd ska fungera måste insticksprogrammens paket utelämna :file:`__init__.py` i katalogen för paketet på den översta nivån (``myapp`` i detta fall) och inkludera en :file:`__init__.py` enligt namnrymdspaketets modell i underpaketets katalog (``myapp/plugins``). Det innebär också att insticksprogrammen uttryckligen måste skicka en lista över paket till argumentet ``packages`` i :func:`setup` i stället för att förlita sig på automatisk paketidentifiering.',
214744825:'Namnrymdspaket är en komplex funktion och det finns flera sätt att skapa dem. Vi rekommenderar starkt att du läser dokumentationen om :doc:`packaging-namespace-packages` och tydligt dokumenterar vilken metod som är att föredra för insticksprogram till ditt projekt.',
214744826:'Använda paketmetadata',
214744827:'Paket kan ha metadata för insticksprogram enligt beskrivningen i :ref:`entry-points`. Genom att ange dessa meddelar ett paket att det innehåller en viss typ av insticksprogram. Ett annat paket som stöder denna typ av insticksprogram kan använda metadata för att hitta det.',
214744828:'Om du till exempel har ett paket som heter ``myapp-plugin-a`` och det innehåller följande i sin ``pyproject.toml``:',
214744829:'Sedan kan du hitta och läsa in alla registrerade ingångspunkter med :func:`importlib.metadata.entry_points` (eller bakåtporteringen backport_ ``importlib_metadata >= 3.6`` för Python 3.6–3.9):',
214744830:'I detta exempel skulle ``discovered_plugins`` vara en samling av typen :class:`importlib.metadata.EntryPoint`:',
214744831:'Nu kan du importera den modul du väljer genom att köra ``discovered_plugins[\'a\'].load()``.',
214744832:'Specifikationen ``entry_point`` i :file:`setup.py` är flexibel och har många alternativ. Vi rekommenderar att du läser hela avsnittet om :doc:`ingångspunkter <setuptools:userguide/entry_point>`.',
214744833:'Eftersom specifikationen ingår i :doc:`standardbiblioteket <python:library/importlib.metadata>` har paketeringsverktyg, däribland setuptools, stöd för att definiera ingångspunkter.',
214744834:'Skapa och paketera kommandoradsverktyg',
214744835:'Den här guiden går igenom hur du skapar och paketerar en fristående kommandoradsapplikation som kan installeras med :ref:`pipx`, ett verktyg för att skapa och hantera :term:`virtuella Python-miljöer <Virtual Environment>` och göra paketens körbara skript (och tillgängliga manualsidor) åtkomliga från kommandoraden.',
214744836:'Skapa paketet',
214744837:'Skapa först ett källkodsträd för :term:`projektet <Project>`. Som exempel ska vi bygga ett enkelt verktyg som skriver ut en hälsning (en sträng) till en person utifrån argument som anges på kommandoraden.',
214744838:'Att göra',
214744839:'Beskriv den lämpligaste strukturen för ett Python-paket i en annan guide eller diskussion och länka till den här guiden här.',
214744840:'Projektet följer :ref:`src-layout <src-layout-vs-flat-layout>` och får till slut ungefär följande filträd, med ``greetings`` som namn på katalogen och paketet på den översta nivån:',
214744841:'Själva koden som ansvarar för verktygets funktion lagras i filen :file:`greet.py`, som är uppkallad efter huvudmodulen:',
214744842:'Funktionen ovan tar emot flera nyckelordsargument som avgör hur hälsningen som ska skrivas ut sätts samman. Skapa nu kommandoradsgränssnittet som förser funktionen med dessa argument. Det görs i :file:`cli.py`:',
214744843:'Kommandoradsgränssnittet byggs med typer_, en lättanvänd kommandoradstolk baserad på Pythons typangivelser. Den ger automatisk komplettering och snyggt formaterad kommandoradshjälp direkt. Ett annat alternativ är :py:mod:`argparse`, en kommandoradstolk som ingår i Pythons standardbibliotek. Den räcker för de flesta behov men kräver mycket kod, vanligtvis i ``cli.py``, för att fungera. Alternativt gör docopt_ det möjligt att skapa kommandoradsgränssnitt enbart utifrån dokumentationssträngar. För mer avancerad användning rekommenderas click_, som ``typer`` bygger på.',
214744844:'Lägg nu till en tom :file:`__init__.py` för att definiera projektet som ett vanligt :term:`importpaket <Import Package>`.',
214744845:'Filen :file:`__main__.py` anger applikationens huvudsakliga ingångspunkt när den körs via :mod:`runpy` (alltså ``python -m greetings``, vilket fungerar direkt med en platt katalogstruktur men kräver att paketet installeras med src-struktur). Initiera därför kommandoradsgränssnittet här:',
214744846:'För att kunna anropa kommandoradsgränssnittet direkt från :term:`källkodsträdet <Project Source Tree>`, alltså som ``python src/greetings``, kan man lägga in en särskild lösning i filen. Läs mer i :ref:`running-cli-from-source-src-layout`.',
214744847:'``pyproject.toml``',
214744848:'Projektets :term:`metadata <Pyproject Metadata>` placeras i :term:`pyproject.toml`. Fälten i :term:`pyproject-metadata <Pyproject Metadata Key>` och tabellen ``[build-system]`` kan fyllas i enligt :ref:`writing-pyproject-toml`, med ett beroende till ``typer`` (den här handledningen använder version *0.12.3*).',
214744849:'För att projektet ska identifieras som ett kommandoradsverktyg behöver dessutom en :ref:`ingångspunkt <entry-points>` av typen ``console_scripts`` (se :ref:`console_scripts`) läggas till som :term:`undernyckel <Pyproject Metadata Subkey>`:',
214744850:'Nu är projektets källkodsträd redo att omvandlas till ett :term:`distributionspaket <Distribution Package>`, vilket gör det installerbart.',
214744851:'Installera paketet med ``pipx``',
214744852:'När du har installerat ``pipx`` enligt :ref:`installing-stand-alone-command-line-tools` installerar du projektet:',
214744853:'Detta gör det körbara skript som vi definierade som ingångspunkt åtkomligt och gör kommandot ``greet`` tillgängligt. Låt oss testa det:',
214744854:'Eftersom exemplet använder ``typer`` kan du nu också få en översikt över programmets användning med alternativet ``--help`` eller konfigurera kompletteringar med alternativet ``--install-completion``.',
214744855:'För att bara köra programmet utan att installera det permanent använder du ``pipx run``, som skapar en tillfällig virtuell miljö för programmet och sparar den i cachen:',
214744856:'Syntaxen är dock lite opraktisk. Eftersom namnet på ingångspunkten vi definierade ovan skiljer sig från paketnamnet måste vi uttryckligen ange vilket körbart skript som ska köras, trots att det bara finns ett.',
214744857:'Det finns dock en smidigare lösning i form av en ingångspunkt som är specifik för ``pipx run``. Den kan definieras så här i :file:`pyproject.toml`:',
214744858:'Tack vare denna ingångspunkt (som *måste* matcha paketnamnet) väljer ``pipx`` det körbara skriptet som standard och kör det, vilket gör följande kommando möjligt:',
214744859:'Slutsats',
214744860:'Nu vet du hur man paketerar en kommandoradsapplikation skriven i Python. Ett möjligt nästa steg kan vara att distribuera paketet, vilket innebär att ladda upp det till ett :term:`paketindex <Package Index>`, oftast :term:`PyPI <Python Package Index (PyPI)>`. Följ instruktionerna i :ref:`Packaging your project` för att göra det. När du är klar, glöm inte att :ref:`undersöka hur paketet tas emot <analyzing-pypi-package-downloads>`!',
214744861:'Paketera och distribuera projekt',
214744862:'Inaktuell',
}
wanted=set(translations);current=units('state:empty')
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
