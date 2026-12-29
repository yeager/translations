from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-testpypi-config-review-20261229';out.mkdir(exist_ok=True)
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
214745590:"Virtuella miljöer",
214745591:"Standardverktygen för att manuellt skapa och använda virtuella miljöer är :ref:`virtualenv` (ett PyPA-projekt) och :doc:`venv <python:library/venv>` (som ingår i Pythons standardbibliotek men saknar vissa funktioner i virtualenv).",
214745593:":ref:`Pip` är standardverktyget för att installera paket från :term:`PyPI <Python Package Index (PyPI)>`. Du kan läsa pips rekommendationer för :doc:`säkra installationer <pip:topics/secure-installs>`. Pip är som standard tillgängligt i de flesta Python-installationer genom paketet :doc:`ensurepip <python:library/ensurepip>` i standardbiblioteket.",
214745594:"Överväg alternativt :ref:`pipx` för att installera Python-applikationer som distribueras via PyPI och körs från kommandoraden. Pipx bygger på pip och venv och installerar varje applikation i en egen virtuell miljö. Det undviker konflikter mellan olika applikationers beroenden och med systemomfattande applikationer som använder samma Python-tolk, särskilt på Linux.",
214745595:"För just vetenskaplig programvara kan du överväga :ref:`Conda` eller :ref:`Spack`.",
214745596:"Skriv en jämförelse mellan pip och Conda här eller i en ny diskussion.",
214745598:"Låsfiler",
214745599:":ref:`pip-tools` och :ref:`Pipenv` är två erkända verktyg för att skapa låsfiler. Filerna innehåller de exakta versionerna av alla paket som installerats i en miljö för att göra installationen reproducerbar.",
214745600:"Byggmotorer",
214745601:"Kom ihåg att dokumentet inte försöker styra läsaren mot ett visst verktyg, utan bara räknar upp vanliga verktyg. Olika användningsfall kräver ofta specialanpassade arbetsflöden.",
214745602:"Populära :term:`byggmotorer <build backend>` för rena Python-paket är, i alfabetisk ordning:",
214745603:":ref:`Flit`,",
214745604:":ref:`Hatch`,",
214745605:":doc:`nox <nox:index>`,",
214745606:":ref:`PDM`,",
214745607:":ref:`Pipenv`,",
214745608:":ref:`Poetry`,",
214745609:":doc:`tox <tox:index>`.",
214745643:"``TestPyPI`` är en separat instans av :term:`Python Package Index (PyPI)` där du kan prova distributionsverktygen och processen utan att riskera att påverka det riktiga indexet. TestPyPI finns på `test.pypi.org <https://test.pypi.org>`_",
214745644:"Registrera ditt konto",
214745645:"Eftersom TestPyPI har en separat databas från det ordinarie PyPI behöver du ett särskilt användarkonto för TestPyPI. Gå till https://test.pypi.org/account/register/ för att registrera ditt konto.",
214745646:"Databasen för TestPyPI kan rensas med jämna mellanrum, så det är inte ovanligt att användarkonton tas bort.",
214745647:"Använda TestPyPI med Twine",
214745648:"Du kan ladda upp dina distributioner till TestPyPI med :ref:`twine` genom att ange flaggan ``--repository``:",
214745649:"Du kan se om paketet har laddats upp genom att gå till adressen ``https://test.pypi.org/project/<sampleproject>``, där ``sampleproject`` är namnet på projektet du laddade upp. Det kan ta en minut eller två innan projektet visas på webbplatsen.",
214745650:"Använda TestPyPI med pip",
214745651:"Du kan be :ref:`pip` ladda ned paket från TestPyPI i stället för PyPI genom att ange flaggan ``--index-url``:",
214745652:"Om du vill tillåta att pip även laddar ned paket från PyPI kan du ange ``--extra-index-url`` så att den pekar på PyPI. Det är användbart när paketet du testar har beroenden:",
214745653:"Konfigurera TestPyPI i :file:`.pypirc`",
214745654:"Om du vill slippa ange användarnamn och lösenord varje gång kan du konfigurera TestPyPI i :file:`$HOME/.pypirc`:",
214745655:"Skriva din ``pyproject.toml``",
214745656:"``pyproject.toml`` är en konfigurationsfil som används av paketeringsverktyg och andra verktyg, exempelvis kodgranskare och typkontrollverktyg. Det finns tre möjliga TOML-tabeller i filen.",
214745657:"Tabellen ``[build-system]`` rekommenderas **starkt**. Där kan du ange vilken :term:`byggmotor <build backend>` du använder och vilka andra beroenden som behövs för att bygga projektet.",
214745658:"Tabellen ``[project]`` är det format som de flesta byggmotorer använder för att ange projektets grundläggande metadata, exempelvis beroenden och ditt namn.",
214745659:"Tabellen ``[tool]`` har verktygsspecifika undertabeller, exempelvis ``[tool.hatch]``, ``[tool.black]`` och ``[tool.mypy]``. Här berör vi bara tabellen kort eftersom varje verktyg definierar dess innehåll. Se respektive verktygs dokumentation för vad den kan innehålla.",
214745660:"Tabellen ``[build-system]`` bör alltid finnas med, oavsett vilken byggmotor du använder (``[build-system]`` *definierar* byggverktyget du använder).",
214745661:"Tabellen ``[project]`` förstås däremot av *de flesta* byggmotorer, men vissa använder ett annat format.",
214745662:"Ett tydligt undantag är Poetry_, som före version 2.0 (utgiven den 5 januari 2025) använde tabellen ``[tool.poetry]`` i stället för ``[project]``. Från och med version 2.0 stöds båda. Byggmotorn setuptools_ stöder också både tabellen ``[project]`` och det äldre formatet i ``setup.cfg`` eller ``setup.py``.",
214745663:"För nya projekt bör du använda tabellen ``[project]`` och bara behålla ``setup.py`` om viss programmatisk konfiguration behövs, exempelvis för att bygga C-tillägg. Formaten med ``setup.cfg`` och ``setup.py`` är dock fortfarande giltiga. Se :ref:`setup-py-deprecated`.",
214745664:"Ange byggmotorn",
214745665:"Tabellen ``[build-system]`` innehåller en nyckel ``build-backend`` som anger vilken byggmotor som ska användas. Den innehåller också nyckeln ``requires``, en lista över beroenden som behövs för att bygga projektet. Vanligtvis räcker själva byggmotorpaketet, men listan kan även innehålla ytterligare beroenden. Du kan också begränsa versionerna, exempelvis ``requires = [\"setuptools >= 61.0\"]``.",
214745666:"Vanligtvis kopierar du bara det som dokumentationen för byggmotorn föreslår (efter att du :ref:`valt byggmotor <choosing-build-backend>`). Här är värdena för några vanliga byggmotorer:",
214745667:"Statiska och dynamiska metadata",
214745668:"Resten av guiden ägnas åt tabellen ``[project]``.",
214745669:"Oftast skriver du värdet för ett fält i ``[project]`` direkt. Exempelvis ``requires-python = \">= 3.8\"`` eller ``version = \"1.0\"``.",
214745670:"I vissa fall är det dock användbart att låta byggmotorn beräkna metadatan åt dig. Många byggmotorer kan till exempel läsa versionen från ett ``__version__``-attribut i koden, en Git-tagg eller liknande. Då bör du markera fältet som dynamiskt, till exempel så här:",
214745671:"När ett fält är dynamiskt ansvarar byggmotorn för att fylla i det. Se dokumentationen för byggmotorn för att lära dig hur det går till.",
214745672:"Grundläggande information",
214745673:"``name``",
214745674:"Ange projektets namn på PyPI. Fältet är obligatoriskt och är det enda fält som inte kan markeras som dynamiskt.",
214745675:"Projektnamnet måste bestå av ASCII-bokstäver, siffror, understreck \"``_``\", bindestreck \"``-``\" och punkter \"``.``\". Det får inte börja eller sluta med understreck, bindestreck eller punkt.",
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
