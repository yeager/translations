from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-upload-review-20261229';out.mkdir(exist_ok=True)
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
214748615:"Nu när du har registrerat dig kan du använda :ref:`twine` för att ladda upp distributionspaketen. Du behöver installera Twine:",
214748616:"När det är installerat kör du Twine för att ladda upp alla arkiv i :file:`dist`:",
214748617:"Du blir ombedd att ange en API-token. Använd tokenvärdet inklusive prefixet ``pypi-``. Inmatningen döljs, så se till att du klistrar in rätt värde.",
214748618:"När kommandot är klart bör du se utdata som liknar detta:",
214748619:"När paketet har laddats upp bör det gå att visa på TestPyPI, till exempel på ``https://test.pypi.org/project/example_package_YOUR_USERNAME_HERE``.",
214748620:"Installera ditt nyss uppladdade paket",
214748621:"Du kan använda :ref:`pip` för att installera paketet och kontrollera att det fungerar. Skapa en :ref:`virtuell miljö <Creating and using Virtual Environments>` och installera paketet från TestPyPI:",
214748622:"Se till att ange ditt användarnamn i paketnamnet!",
214748623:"Pip bör installera paketet från TestPyPI och utdata bör se ut ungefär så här:",
214748624:"Detta exempel använder flaggan ``--index-url`` för att ange TestPyPI i stället för det riktiga PyPI. Dessutom anges ``--no-deps``. Eftersom TestPyPI inte har samma paket som det riktiga PyPI kan försök att installera beroenden misslyckas eller installera något oväntat. Exempelpaketet har inga beroenden, men det är lämpligt att undvika att installera beroenden när du använder TestPyPI.",
214748625:"Du kan testa att installationen lyckades genom att importera paketet. Kontrollera att du fortfarande är i din virtuella miljö och kör sedan Python:",
214748626:"och importera paketet:",
214748627:"**Grattis, du har paketerat och distribuerat ett Python-projekt!** ✨ 🍰 ✨",
214748628:"Tänk på att självstudien visade hur du laddar upp paketet till TestPyPI, som inte är ett permanent lager. Testsystemet tar ibland bort paket och konton. Använd helst TestPyPI för tester och experiment som denna självstudie.",
214748629:"När du är redo att ladda upp ett riktigt paket till Python Package Index kan du göra ungefär som i självstudien, med följande viktiga skillnader:",
214748630:"Välj ett minnesvärt och unikt namn för paketet. Du behöver inte lägga till ditt användarnamn som i självstudien, men du får inte använda ett befintligt namn.",
214748631:"Registrera ett konto på https://pypi.org. Observera att detta är två separata servrar och att inloggningsuppgifterna från testservern inte delas med huvudservern.",
214748633:"Installera paketet från det riktiga PyPI med ``python3 -m pip install [your-package]``.",
214748634:"Om du nu vill läsa mer om paketering av Python-bibliotek kan du göra följande:",
214748635:"Läs om avancerad konfiguration för den byggbackend du valt, exempelvis `Hatchling <hatchling-config_>`_, :doc:`setuptools <setuptools:userguide/pyproject_config>`, :doc:`Flit <flit:pyproject_toml>` eller `PDM <pdm-config_>`_.",
214748636:"Läs webbplatsens :doc:`handledningar </guides/index>` för mer avancerad praktisk information eller dess :doc:`diskussioner </discussions/index>` för förklaringar och bakgrund till särskilda ämnen.",
214748637:"Överväg paketeringsverktyg som erbjuder ett enda kommandoradsgränssnitt för projekthantering och paketering, till exempel :ref:`hatch`, :ref:`flit`, :ref:`pdm` och :ref:`poetry`.",
214748638:"Anteckningar",
214748639:"Tekniskt sett kan du också skapa Python-paket utan en fil ``__init__.py``, men de kallas :doc:`namnrymdspaket </guides/packaging-namespace-packages>` och räknas som ett **avancerat ämne** som inte behandlas i denna självstudie. Om du precis har börjat med Python-paketering rekommenderas *vanliga paket* och ``__init__.py``, även om filen är tom.",
218361057:"Se :ref:`well-known-labels` för en lista över etiketter som PyPI och andra paketeringsverktyg känner till, och `PyPI:s dokumentation om projektmetadata <https://docs.pypi.org/project_metadata/#project-links>`_ för PyPI-specifik URL-hantering.",
218394044:"Tabellen ``[build-system]`` lagrar byggrelaterade data. Inledningsvis är bara en nyckel i tabellen giltig och obligatorisk, ``requires``. Nyckelns värde måste vara en lista med strängar som anger de beroenden som krävs för att köra byggsystemet. Strängarna i listan följer :ref:`specifikationen för beroendeangivelser <dependency-specifiers>`.",
218396381:"När processen är klar finns HTML-utdata i katalogen ``./build/html``. Du kan öppna filen ``index.html`` för att visa guiden i en webbläsare, men det rekommenderas att du serverar guiden med en HTTP-server.",
218396469:"För projekt som publiceras via en plattform för kontinuerlig integration och leverans som stöds rekommenderar vi :ref:`betrodd publicering <trusted-publishing>` i stället för att lagra en långlivad API-token. Den länkade guiden visar hur du konfigurerar detta med GitHub Actions.",
218396470:"Vid manuell uppladdning använder du ``twine upload dist/*`` för att ladda upp paketet och anger inloggningsuppgifterna för kontot du registrerade på det riktiga PyPI. När du laddar upp till produktion behöver du inte ange ``--repository``. Paketet laddas som standard upp till https://pypi.org/.",
218402199:"Så fungerar binära tilläggsmoduler",
218402200:"C-API:et (Application Programming Interface) är kontraktet på källkodsnivå som används när kod kompileras. Det definierar funktioner, typer, konstanter och hur anroparen använder dem. C-ABI:t (Application Binary Interface) är motsvarande kontrakt på binärnivå för redan kompilerad kod och omfattar bland annat exporterade symboler, anropskonventioner och datalayout.",
218402201:"CPython tillhandahåller ett omfattande C-API, men tillägg som byggs mot hela API:et är normalt bundna till den CPython-funktionsversion och plattform som de kompilerades för, eftersom hela ABI:t inte är stabilt mellan funktionsversioner. Tillägg som bara använder CPythons begränsade API kan i stället rikta sig mot :ref:`det stabila ABI:t <cpython-stable-abi>`, vilket låter ett enda ``abi3``-wheel-arkiv fungera med flera Python 3-funktionsversioner på samma plattform.",
218402202:"Binära tillägg låter Python-program använda befintliga plattformsbibliotek. Att underhålla handkodade omslagsmoduler är dock mödosamt, så alternativa arbetssätt bör övervägas.",
218421992:"Python 3.14. Våra byggskript testas vanligen bara med Python 3.14. Se :doc:`installationsanvisningarna i Hitchhiker’s Guide to Python <python-guide:starting/installation>` för att installera Python 3.14 på ditt operativsystem.",
218421993:"Klicka här för att visa hela definitionen av GitHubs arbetsflöde för CI/CD",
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
