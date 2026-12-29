from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-project-summaries-part5-review-20261229';out.mkdir(exist_ok=True)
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
214745928:"`Dokumentation <https://pyscaffold.org>`__ | `GitHub <https://github.com/pyscaffold/pyscaffold>`__ | `PyPI <https://pypi.org/project/pyscaffold/>`__",
214745929:"PyScaffold är en projektgenerator som skapar grunden till Python-paket som är redo att delas på PyPI och kan installeras med :ref:`pip`. Det använder välvalda standardkonfigurationer för etablerade verktyg, exempelvis :ref:`setuptools`, pytest_ och Sphinx_, för att ge utvecklare en produktiv miljö där de kan börja koda direkt. PyScaffold kan också användas med befintliga projekt för att förenkla paketeringen.",
214745930:"pywharf",
214745931:":gh:`GitHub <pywharf/pywharf>` | `PyPI <https://pypi.org/project/pywharf>`__",
214745932:"pywharf är en server för ett :term:`paketindex <Package Index>` som tillhandahåller filer lokalt eller från `GitHub <https://github.com/>`_.",
214745933:"scikit-build",
214745934:"`Dokumentation <https://scikit-build.readthedocs.io/en/latest/>`__ | `GitHub <https://github.com/scikit-build/scikit-build/>`__ | `PyPI <https://pypi.org/project/scikit-build>`__",
214745935:"Scikit-build är ett omslag kring :ref:`setuptools` för CPython som bygger tilläggsmoduler i C, C++, Fortran och Cython. Det använder `cmake <https://pypi.org/project/cmake>`__ (som finns på PyPI) för att ge bättre stöd för ytterligare kompilatorer, byggsystem, korskompilering och lokalisering av beroenden och deras byggkrav. För att snabba upp och parallellisera byggen av stora projekt kan du installera `ninja <https://pypi.org/project/ninja>`__ (också tillgängligt på PyPI).",
214745936:"scikit-build-core",
214745937:"`Dokumentation <https://scikit-build-core.readthedocs.io/en/latest/>`__ | `GitHub <https://github.com/scikit-build/scikit-build-core/>`__ | `PyPI <https://pypi.org/project/scikit-build-core>`__",
214745938:"Scikit-build-core är en byggmotor för tilläggsmoduler i C, C++, Fortran och Cython för CPython. Det gör att du kan skriva tilläggsmoduler med `cmake <https://pypi.org/project/cmake>`__ (som finns på PyPI) för att få bättre stöd för ytterligare kompilatorer, byggsystem, korskompilering och lokalisering av beroenden och deras byggkrav. CMake och Ninja laddas automatiskt ned från PyPI om de inte finns på systemet.",
214745939:"shiv",
214745940:"`Dokumentation <https://shiv.readthedocs.io/en/latest/>`__ | `GitHub <https://github.com/linkedin/shiv>`__ | `PyPI <https://pypi.org/project/shiv/>`__",
214745941:"shiv är ett kommandoradsverktyg för att bygga helt fristående Python-zipappar enligt :pep:`441`, med alla beroenden inkluderade. Huvudmålet är att göra det snabbt och enkelt att distribuera Python-applikationer och kommandoradsverktyg.",
214745942:"simpleindex",
214745943:":gh:`GitHub <uranusjr/simpleindex>` | `PyPI <https://pypi.org/project/simpleindex/>`__",
214745944:"simpleindex är ett :term:`paketindex <Package Index>` som dirigerar webbadresser till flera paketindex, däribland PyPI, tillhandahåller lokala paketkataloger eller kataloger i molnet, exempelvis `AWS S3`_ via ett anpassat insticksprogram, och stöder anpassade insticksprogram.",
214745945:":doc:`Dokumentation <spack:index>` | `GitHub <https://github.com/spack/spack>`__ | `Artikel <https://www.computer.org/csdl/proceedings-article/sc/2015/2807623/12OmNBf94Xq>`__ | `Bilder <https://tgamblin.github.io/files/Gamblin-Spack-SC15-Talk.pdf>`__",
214745946:"En flexibel pakethanterare som har utformats för att stödja flera versioner, konfigurationer, plattformar och kompilatorer. Spack liknar Homebrew, men paketen skrivs i Python och parametriseras så att det är enkelt att byta kompilatorer, biblioteksversioner, byggalternativ med mera. Godtyckligt många versioner av paket kan samexistera på samma system. Spack utformades för att snabbt bygga högpresterande vetenskapliga applikationer på kluster och superdatorer.",
214745947:"Spack finns ännu inte på PyPI, men kräver ingen installation och kan användas direkt efter att du klonat det från GitHub.",
214745948:"uv",
214745949:"`Dokumentation <https://docs.astral.sh/uv/>`__ | `GitHub <https://github.com/astral-sh/uv>`__ | `PyPI <https://pypi.org/project/uv/>`__",
214745950:"En paket- och projekthanterare för Python, skriven i Rust för hög prestanda. Den stöder skapande och hantering av virtuella miljöer, installation av paket, låsning av beroenden och hantering av Python-versioner och projekt.",
214745951:"zest.releaser",
214745952:"`Dokumentation <https://zestreleaser.readthedocs.io/en/latest/>`__ | `GitHub <https://github.com/zestsoftware/zest.releaser/>`__ | `PyPI <https://pypi.org/project/zest.releaser/>`__",
214745953:"``zest.releaser`` är ett verktyg för utgivning av Python-paket som tillhandahåller ett abstraktionslager ovanpå :ref:`twine`. Python-utvecklare använder ``zest.releaser`` för att automatisera höjning av paketens versionsnummer, uppdatering av ändringsloggar, taggning av utgåvor i versionshanteringen och uppladdning av nya paket till PyPI.",
214745954:"Projekt i standardbiblioteket",
214745955:"ensurepip",
214745956:"`Dokumentation <https://docs.python.org/3/library/ensurepip.html>`__ | `Ärenden <https://bugs.python.org/>`__",
214745957:"Ett paket i Pythons standardbibliotek som ger stöd för att installera :ref:`pip` i en befintlig Python-installation eller virtuell miljö. I de flesta fall använder slutanvändarna inte den här modulen själva, utan den används när Python-distributionen byggs.",
214745958:"http.server",
214745959:":doc:`Dokumentation <python:library/http.server>` | :gh:`Ärenden <python/cpython/issues>`",
214745960:"Ett paket med ett kommandoradsgränssnitt som kan publicera en katalog som en webbplats, exempelvis som ett :term:`paketindex <Package Index>` (se :ref:`Driva ett eget enkelt paketförråd <Hosting your Own Simple Repository>`).",
214745961:"venv",
214745962:"`Dokumentation <https://docs.python.org/3/library/venv.html>`__ | `Ärenden <https://github.com/python/cpython/issues>`__",
214745963:"Ett paket i Pythons standardbibliotek, från och med Python 3.3, för att skapa :term:`virtuella miljöer <Virtual Environment>`. Mer information finns i avsnittet om :ref:`skapa och använda virtuella miljöer <Creating and using Virtual Environments>`.",
214746108:"Översikt över Python-paketering",
214746109:"Python är ett allmänt programmeringsspråk som är avsett att användas på många sätt. Du kan bygga webbplatser, industrirobotar eller ett spel som dina vänner kan spela, och mycket annat, med samma grundteknik.",
214746110:"Pythons flexibilitet gör att det första steget i varje Python-projekt måste vara att fundera på projektets målgrupp och den miljö där det ska köras. Det kan verka märkligt att tänka på paketering innan du skriver kod, men det hjälper mycket för att undvika framtida problem.",
214746111:"Den här översikten ger ett allmänt beslutsträd för att resonera om Pythons många paketeringsalternativ. Läs vidare för att välja den teknik som passar ditt nästa projekt bäst.",
214746112:"Fundera på driftsättningen",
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
