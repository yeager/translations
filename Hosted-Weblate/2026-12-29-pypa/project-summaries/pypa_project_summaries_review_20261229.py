from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-project-summaries-review-20261229';out.mkdir(exist_ok=True)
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
214745796:"``cibuildwheel`` är ett Python-paket som bygger :term:`wheel-paket <Wheel>` för alla vanliga plattformar och Python-versioner på de flesta CI-system. Se även :ref:`multibuild`.",
214745797:"distlib",
214745798:":doc:`Dokumentation <distlib:index>` | `Ärenden <https://github.com/pypa/distlib/issues>`__ | `GitHub <https://github.com/pypa/distlib>`__ | `PyPI <https://pypi.org/project/distlib>`__",
214745800:"Till skillnad från det striktare projektet :ref:`packaging` nedan, som specifikt implementerar moderna standarder för samverkan inom Python-paketering, försöker ``distlib`` också erbjuda rimliga reservbeteenden för äldre paket och metadata som föregår de moderna standarderna och tillhör den grupp paket som är inkompatibla med dem.",
214745801:"distutils",
214745802:"Det ursprungliga systemet för Python-paketering lades till i standardbiblioteket i Python 2.0 och togs bort i 3.12.",
214745803:"Det är svårt att underhålla ett paketeringssystem vars funktionsuppdateringar är så nära knutna till uppdateringar av språkets körmiljö. Därför har man aktivt avrått från att använda :ref:`distutils` direkt, och :ref:`Setuptools` är den rekommenderade ersättaren. :ref:`Setuptools` erbjuder både funktioner som ren :ref:`distutils` saknar, såsom deklaration av beroenden och ingångspunkter, och ett enhetligt bygggränssnitt och en enhetlig uppsättning funktioner för alla Python-versioner som stöds.",
214745804:"Följaktligen fasades :ref:`distutils` ut i Python 3.10 genom :pep:`632` och har :doc:`tagits bort <python:whatsnew/3.12>` från standardbiblioteket i Python 3.12. Setuptools inkluderar den fristående kopian av distutils, som läses in även i Python före 3.12 om du först importerar setuptools eller använder pip.",
214745805:"flit",
214745806:"`Dokumentation <https://flit.readthedocs.io/en/latest/>`__ | `Ärenden <https://github.com/pypa/flit/issues>`__ | `PyPI <https://pypi.org/project/flit>`__",
214745807:"Flit erbjuder ett enkelt sätt att skapa och ladda upp paket och moduler i ren Python till PyPI. För paketering fokuserar det på att `göra det enkla enkelt <flit-rationale_>`_. Flit kan generera en konfigurationsfil för att snabbt sätta upp ett enkelt projekt, bygga källdistributioner och wheel-paket och ladda upp dem till PyPI.",
214745808:"Flit använder ``pyproject.toml`` för att konfigurera ett projekt. Flit behöver inte verktyg som :ref:`setuptools` för att bygga distributioner eller :ref:`twine` för att ladda upp dem till PyPI. Flit kräver Python 3, men du kan använda det för att distribuera moduler för Python 2 så länge de kan importeras i Python 3.",
214745809:"Sedan oktober 2023 har `Matthias Bussonnier <https://github.com/Carreau>`__ stöttat flit-paketet via `plattformen tidelift <https://tidelift.com/lifter/search/pypi/flit>`__. Medlen skickas till PSF och öronmärks för PyPA:s verksamhet.",
214745810:"hatch",
214745811:"`Dokumentation <https://hatch.pypa.io/latest/>`__ | `GitHub <https://github.com/pypa/hatch>`__ | `PyPI <https://pypi.org/project/hatch>`__",
214745812:"Hatch är ett samlat kommandoradsverktyg som ska göra det enkelt för Python-utvecklare att hantera beroenden och isolera miljöer. Utvecklare av Python-paket använder Hatch och dess :term:`byggmotor <Build Backend>` Hatchling för att konfigurera och versionshantera paket, ange deras beroenden och publicera dem på PyPI. Systemet för insticksprogram gör det enkelt att utöka funktionaliteten.",
214745813:"packaging",
214745814:":doc:`Dokumentation <packaging:index>` | `Ärenden <https://github.com/pypa/packaging/issues>`__ | `GitHub <https://github.com/pypa/packaging>`__ | `PyPI <https://pypi.org/project/packaging>`__",
214745815:"Centrala verktyg för Python-paketering som används av :ref:`pip` och :ref:`setuptools`.",
214745816:"De centrala verktygen i biblioteket packaging hanterar versioner, versionsangivelser, markörer, krav, taggar och liknande attribut och uppgifter för Python-paket. De flesta Python-användare är beroende av biblioteket utan att behöva anropa det uttryckligen. Utvecklare av de andra verktygen för Python-paketering, distribution och installation som listas här använder ofta dess funktioner för att tolka, hitta och på andra sätt hantera beroendeattribut.",
214745817:"Projektet fokuserar särskilt på att implementera de moderna standarder för samverkan inom Python-paketering som definieras i :ref:`packaging-specifications` och rapporterar fel för tillräckligt gamla paket som är inkompatibla med standarderna. I kontrast är projektet :ref:`distlib` ett mer tillåtande bibliotek som försöker ge en rimlig tolkning av tvetydiga metadata i fall där :ref:`packaging` i stället rapporterar ett fel.",
214745818:"pip",
214745819:"`Dokumentation <https://pip.pypa.io/>`__ | `Ärenden <https://github.com/pypa/pip/issues>`__ | `GitHub <https://github.com/pypa/pip>`__ | `PyPI <https://pypi.org/project/pip/>`__",
214745820:"Det populäraste verktyget för att installera Python-paket, och det som ingår i moderna versioner av Python.",
214745821:"Det tillhandahåller de grundläggande funktionerna för att hitta, ladda ned och installera paket från PyPI och andra Python-paketindex och kan via sitt kommandoradsgränssnitt (CLI) ingå i en mängd utvecklingsarbetsflöden.",
214745822:"Pipenv",
214745823:":doc:`Dokumentation <pipenv:index>` | `Källkod <https://github.com/pypa/pipenv>`__ | `Ärenden <https://github.com/pypa/pipenv/issues>`__ | `PyPI <https://pypi.org/project/pipenv>`__",
214745825:"Pipenv hjälper användare att hantera miljöer, beroenden och importerade paket på kommandoraden. Det fungerar också bra på Windows, som andra verktyg ofta ger sämre stöd för. Det skapar och kontrollerar filhashar för att säkerställa att hashbaserade beroendeangivelser följs och underlättar avinstallation av paket och beroenden.",
214745826:"Pipfile",
214745827:"`Källkod <https://github.com/pypa/pipfile>`__",
214745828:":file:`Pipfile` och dess motsvarighet :file:`Pipfile.lock` är ett applikationscentrerat alternativ på högre nivå till :ref:`pip`:s fil på lägre nivå, :file:`requirements.txt`.",
214745829:"pipx",
214745830:"`Dokumentation <https://pipx.pypa.io/>`__ | `GitHub <https://github.com/pypa/pipx>`__ | `PyPI <https://pypi.org/project/pipx/>`__",
214745831:"pipx är ett verktyg för att installera och köra Python-applikationer på kommandoraden utan att orsaka beroendekonflikter med andra paket som installerats på systemet.",
214745832:":doc:`Dokumentation <index>` | `Ärenden <https://github.com/pypa/packaging.python.org/issues>`__ | `GitHub <https://github.com/pypa/packaging.python.org>`__",
214745833:"Den här guiden!",
214745834:"readme_renderer",
214745835:"`GitHub och dokumentation <https://github.com/pypa/readme_renderer/>`__ | `PyPI <https://pypi.org/project/readme-renderer/>`__",
214745836:"``readme_renderer`` är ett bibliotek som paketutvecklare använder för att återge sina dokumentationsfiler för användare (README) som HTML från märkspråk som Markdown eller reStructuredText. Utvecklare anropar det fristående eller via :ref:`twine` som en del av utgivningsprocessen för att kontrollera att paketbeskrivningarna visas korrekt på PyPI.",
214745837:"Setuptools",
214745838:"`Dokumentation <https://setuptools.readthedocs.io/en/latest/>`__ | `Ärenden <https://github.com/pypa/setuptools/issues>`__ | `GitHub <https://github.com/pypa/setuptools>`__ | `PyPI <https://pypi.org/project/setuptools>`__",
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
