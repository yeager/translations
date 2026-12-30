from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-packaging-review-20261229';out.mkdir(exist_ok=True)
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
214748544:"Sedan kan du köra skriptet med ``pipenv run``:",
214748545:"Du bör få liknande utdata:",
214748546:"Med ``pipenv run`` är de installerade paketen tillgängliga för skriptet. Du kan också starta ett nytt skal med ``pipenv shell`` så att alla kommandon får tillgång till de installerade paketen.",
214748547:"Nästa steg",
214748548:"Grattis, nu vet du hur du effektivt hanterar beroenden och utvecklingsmiljöer i ett gemensamt Python-projekt! ✨ 🍰 ✨",
214748549:"Om du vill skapa och distribuera egna Python-paket, se :ref:`självstudien om paketering och distribution av paket <distributing-packages>`.",
214748550:"När ditt program innehåller definitioner av Python-källkodspaket kan de och deras beroenden läggas till i din ``pipenv``-miljö med ``pipenv install -e <relative-path-to-source-directory>``, till exempel ``pipenv install -e .`` eller ``pipenv install -e src``.",
214748551:"Andra verktyg för hantering av programberoenden",
214748552:"Om detta sätt att hantera programberoenden inte fungerar bra för dig eller ditt användningsfall kan du undersöka dessa andra verktyg och tekniker i alfabetisk ordning för att se om något passar bättre:",
214748553:"`hatch <https://github.com/pypa/hatch>`_ för rekommenderade arbetssätt i ännu fler steg av projekthanteringen, till exempel att höja versionsnummer och skapa nya projekt från mallar.",
214748554:"`micropipenv <https://github.com/thoth-station/micropipenv>`_ för ett lättviktsskal runt pip som stöder ``requirements.txt`` samt låsfiler från Pipenv och Poetry, eller konverterar dem till utdata som är kompatibla med pip-tools. Det är utformat för containerbaserade Python-program men är inte begränsat till dem.",
214748555:"`PDM <https://github.com/pdm-project/pdm>`_ för modern hantering av Python-paket med stöd i standarder som :pep:`517` och :pep:`621`.",
214748557:"`Poetry <https://github.com/python-poetry/poetry>`__ för ett verktyg med ungefär samma omfattning som Pipenv, men med större fokus på fall där projektet är ett distribuerbart Python-paket med en giltig ``pyproject.toml``-fil. Pipenv undviker däremot uttryckligen antagandet att programmet som hanteras kan distribueras som ett Python-paket som kan installeras med ``pip``.",
214748558:"`uv <https://docs.astral.sh/uv/>`__ för ett enda verktyg som täcker hela projekthanteringen, inklusive beroendehantering, paketering och publicering.",
214748559:"Paketera Python-projekt",
214748560:"Denna självstudie visar hur du paketerar ett enkelt Python-projekt. Du får se hur du lägger till de filer och den struktur som behövs för att skapa paketet, bygger det och laddar upp det till Python Package Index (PyPI).",
214748561:"Om du får problem med kommandona i denna självstudie, kopiera kommandot och dess utdata och `öppna ett ärende <open an issue_>`__ i GitHub-förrådet `packaging-problems`_. Vi gör vårt bästa för att hjälpa dig!",
214748562:"Vissa kommandon kräver en nyare version av :ref:`pip`, så börja med att kontrollera att du har den senaste versionen installerad:",
214748563:"Ett enkelt projekt",
214748564:"Denna självstudie använder ett enkelt projekt med namnet ``example_package_YOUR_USERNAME_HERE``. Om ditt användarnamn är ``me`` blir paketets namn ``example_package_me``. Då får paketet ett unikt namn som inte krockar med paket som andra deltagare laddar upp. Vi rekommenderar att du följer självstudien som den är med detta projekt innan du paketerar ditt eget.",
214748565:"Skapa följande filstruktur lokalt:",
214748566:"Katalogen som innehåller Python-filerna bör ha samma namn som projektet. Det förenklar konfigurationen och gör strukturen tydligare för dem som installerar paketet.",
214748567:"Vi rekommenderar att du skapar filen :file:`__init__.py` eftersom filen :file:`__init__.py` gör att användare kan importera katalogen som ett vanligt paket, även när :file:`__init__.py` är tom, som i denna självstudie. [#namespace-packages]_",
214748568:":file:`example.py` är ett exempel på en modul i paketet som kan innehålla paketets logik, såsom funktioner, klasser och konstanter. Öppna filen och ange följande innehåll:",
214748569:"Om du inte känner till Pythons :term:`moduler <Module>` och :term:`importpaket <Import Package>`, läs igenom `Python documentation for packages and modules`_.",
214748570:"När du har skapat strukturen bör du köra alla kommandon i självstudien i katalogen ``packaging_tutorial``.",
214748571:"Skapa paketfilerna",
214748572:"Nu ska du lägga till filer som förbereder projektet för distribution. När du är klar ser projektstrukturen ut så här:",
214748573:"Skapa en testkatalog",
214748574:":file:`tests/` är en platshållare för testfiler. Lämna den tom tills vidare.",
214748575:"Välja en byggbackend",
214748576:"Verktyg som :ref:`pip` och :ref:`build` omvandlar inte själva källkoden till ett :term:`distributionspaket <Distribution Package>`, till exempel ett wheel-arkiv. Det gör en :term:`byggbackend <Build Backend>`. Byggbackendens uppgift är att avgöra hur projektet anger sin konfiguration, inklusive metadata som projektets namn och taggarna som visas på PyPI, samt indatafiler. Byggbackend skiljer sig åt i fråga om funktioner, till exempel stöd för att bygga :term:`tilläggsmoduler <Extension Module>`. Välj en som passar dina behov och önskemål.",
214748577:"Du kan välja bland flera byggbackends. Denna självstudie använder :ref:`Hatchling <hatch>` som standard, men fungerar likadant med :ref:`setuptools`, :ref:`Flit <flit>`, :ref:`PDM <pdm>` och andra som stöder tabellen ``[project]`` för :ref:`metadata <configuring metadata>`.",
214748578:"Vissa byggbackends ingår i större verktyg med ett kommandoradsgränssnitt och funktioner för att initiera projekt, hantera versioner samt bygga, ladda upp och installera paket. Denna självstudie använder verktyg med ett enda syfte som fungerar oberoende av varandra.",
214748579:"Filen :file:`pyproject.toml` anger för verktyg som :ref:`pip` och :ref:`build`, vilka är :term:`byggfrontends <Build Frontend>`, vilken byggbackend projektet ska använda. Nedan följer några exempel på vanliga byggbackends. Läs även dokumentationen för den backend du väljer.",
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
