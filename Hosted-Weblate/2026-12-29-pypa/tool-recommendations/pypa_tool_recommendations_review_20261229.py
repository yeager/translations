from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-tool-recommendations-review-20261229';out.mkdir(exist_ok=True)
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
214745591:"Standardverktygen för att skapa och använda virtuella miljöer manuellt är :ref:`virtualenv` (ett PyPA-projekt) och :doc:`venv <python:library/venv>` (som ingår i Pythons standardbibliotek men saknar vissa av virtualenvs funktioner).",
214745593:":ref:`Pip` är standardverktyget för att installera paket från :term:`PyPI <Python Package Index (PyPI)>`. Du kan läsa pips rekommendationer för :doc:`säkra installationer <pip:topics/secure-installs>`. Pip är tillgängligt som standard i de flesta Python-installationer genom paketet :doc:`ensurepip <python:library/ensurepip>` i standardbiblioteket.",
214745594:"Överväg alternativt :ref:`pipx` för det specifika fallet att installera Python-applikationer som distribueras via PyPI och körs från kommandoraden. Pipx bygger på pip och venv och installerar varje applikation i en egen virtuell miljö. Det undviker konflikter mellan olika applikationers beroenden och med systemomfattande applikationer som använder samma Python-tolk, särskilt på Linux.",
214745595:"För just vetenskaplig programvara kan du överväga :ref:`Conda` eller :ref:`Spack`.",
214745596:"Skriv en jämförelse mellan pip och Conda här eller i en ny diskussion.",
214745598:"Låsfiler",
214745599:":ref:`pip-tools` och :ref:`Pipenv` är två erkända verktyg för att skapa låsfiler. Filerna innehåller de exakta versionerna av alla paket som installerats i en miljö för att göra installationen reproducerbar.",
214745600:"Byggmotorer",
214745601:"Kom ihåg att dokumentet inte försöker styra läsaren mot ett visst verktyg, utan bara räknar upp vanliga verktyg. Olika användningsfall kräver ofta specialanpassade arbetsflöden.",
214745602:"Populära :term:`byggmotorer <build backend>` för rena Python-paket är, i alfabetisk ordning:",
214745603:":doc:`Flit-core <flit:pyproject_toml>` utvecklas tillsammans med men separat från :ref:`Flit`. En minimal byggmotor med tydliga ställningstaganden. Den stöder inte insticksprogram.",
214745604:"Hatchling_ utvecklas tillsammans med men separat från :ref:`Hatch`. Stöder insticksprogram.",
214745605:"PDM-backend_ utvecklas tillsammans med men separat från :ref:`PDM`. Stöder insticksprogram.",
214745606:"Poetry-core_ utvecklas tillsammans med men separat från :ref:`Poetry`. Stöder insticksprogram.",
214745607:"Till skillnad från de andra motorerna i listan stöder Poetry-core inte standardens :ref:`[project]-tabell <writing-pyproject-toml>`. Det använder ett annat format i tabellen ``[tool.poetry]``.",
214745608:":ref:`setuptools`, som tidigare var den enda byggmotorn. Stöder insticksprogram.",
214745609:"Om du använder setuptools bör du känna till att vissa funktioner som föregår standardiseringsarbetet nu har utfasats och bara *tillfälligt behålls* för kompatibilitet.",
214745610:"Anropa i synnerhet **inte** ``python setup.py`` direkt. Det stöds fortfarande fullt ut att konfigurera setuptools med en :file:`setup.py`, men använd helst den moderna :ref:`[project]-tabellen i pyproject.toml <writing-pyproject-toml>` (eller :file:`setup.cfg`) när det är möjligt. Behåll :file:`setup.py` bara om du behöver programmatisk konfiguration. Se :ref:`setup-py-deprecated`.",
214745612:"Använd **inte** :ref:`distutils`. Det har fasats ut och tagits bort från standardbiblioteket i Python 3.12, även om det fortfarande finns tillgängligt via setuptools.",
214745613:"Byggmotorer för tilläggsmoduler",
214745614:"För paket med :term:`tilläggsmoduler <extension module>` är det bäst att använda ett byggsystem med särskilt stöd för språket som tillägget skrivits i, exempelvis:",
214745615:":ref:`setuptools` har inbyggt stöd för C och C++ (med insticksprogram från tredje part för Go och Rust),",
214745616:":ref:`meson-python` stöder C, C++, Fortran, Rust och andra språk som stöds av Meson,",
214745617:":ref:`scikit-build-core` stöder C, C++, Fortran och andra språk som stöds av CMake,",
214745618:":ref:`maturin` stöder Rust via Cargo.",
214745619:"Bygga distributioner",
214745620:"Standardverktyget för att bygga :term:`källdistributioner <source distribution (or \"sdist\")>` och :term:`wheel-paket <wheel>` för uppladdning till PyPI är :ref:`build`. Det anropar den byggmotor som du har :ref:`deklarerat <pyproject-guide-build-system-table>` i :file:`pyproject.toml`.",
214745621:"Använd **inte** ``python setup.py sdist`` och ``python setup.py bdist_wheel`` för detta. Alla direkta anrop till :file:`setup.py` är :ref:`utfasade <setup-py-deprecated>`.",
214745622:"Om du har :term:`tilläggsmoduler <extension module>` och vill distribuera wheel-paket för flera plattformar kan du använda :ref:`cibuildwheel` som en del av din CI-konfiguration för att bygga distribuerbara paket.",
214745623:"Ladda upp till PyPI",
214745624:"För projekt som finns på eller publiceras via plattformar med stöd för CI/CD rekommenderas :ref:`Trusted Publishing <trusted-publishing>`. Då kan paketet laddas upp säkert till PyPI från ett CI/CD-arbetsflöde utan en manuellt konfigurerad API-token.",
214745625:"I november 2024 stödde PyPI följande plattformar som leverantörer av Trusted Publishing:",
214745626:"GitHub Actions (på ``https://github.com``)",
214745627:"GitLab CI/CD (på ``https://gitlab.com``)",
214745628:"ActiveState",
214745629:"Google Cloud",
214745630:"Den andra möjligheten är att ladda upp paketet manuellt med :ref:`twine`.",
214745631:"Använd **aldrig** ``python setup.py upload`` för detta. Utöver att det är :ref:`utfasat <setup-py-deprecated>` är det osäkert.",
214745632:"Arbetsflödesverktyg",
214745633:"Dessa verktyg är miljöhanterare som automatiskt hanterar virtuella miljöer för ett projekt. De fungerar också som ”uppgiftskörare” och låter dig definiera och köra uppgifter som att testa, bygga dokumentation eller generera om filer. Vissa har genvägar för att bygga distributioner och ladda upp dem till PyPI, och några stöder låsfiler för applikationer. Under ytan anropar de ofta verktygen som nämnts tidigare. I alfabetisk ordning:",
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
