from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-namespace-review-20261229';out.mkdir(exist_ok=True)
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
214745432:"Paketera namnrymdspaket",
214745433:"Namnrymdspaket gör att du kan fördela underpaketen och modulerna i ett enda :term:`paket <Import Package>` över flera separata :term:`distributionspaket <Distribution Package>` (som i det här dokumentet kallas **distributioner** för att undvika tvetydighet). Om du till exempel har följande paketstruktur:",
214745434:"Och använder paketet i din kod så här::",
214745435:"Då kan du dela upp dessa underpaket i två separata distributioner:",
214745436:"Varje underpaket kan nu installeras, användas och versionshanteras separat.",
214745437:"Namnrymdspaket kan vara användbara för en stor samling löst sammanhängande paket, exempelvis ett stort antal klientbibliotek för flera produkter från ett och samma företag. Namnrymdspaket har dock flera begränsningar och passar inte i alla situationer. Ett enkelt alternativ är att använda ett prefix för alla distributioner, till exempel ``import mynamespace_subpackage_a`` (du kan till och med använda ``import mynamespace_subpackage_a as subpackage_a`` för att hålla namnet på det importerade objektet kort).",
214745438:"Skapa ett namnrymdspaket",
214745439:"Det finns för närvarande två olika metoder för att skapa namnrymdspaket. Vi avråder från den senare:",
214745440:"Använd `inbyggda namnrymdspaket <native namespace packages_>`_. Den här typen av namnrymdspaket definieras i :pep:`420` och finns i Python 3.3 och senare. Den rekommenderas om paketen i namnrymden bara behöver stödja Python 3 och installation med ``pip``.",
214745441:"Använd `äldre namnrymdspaket <legacy namespace packages_>`_. Hit hör `namnrymdspaket av typen pkgutil <pkgutil-style namespace packages_>`_ och `namnrymdspaket av typen pkg_resources <pkg_resources-style namespace packages_>`_.",
214745442:"Inbyggda namnrymdspaket",
214745443:"Python 3.3 lade till **implicita** namnrymdspaket enligt :pep:`420`. För att skapa ett inbyggt namnrymdspaket behöver du bara utelämna :file:`__init__.py` från namnrymdspaketets katalog. En exempelstruktur för filerna, enligt :ref:`src-layout <setuptools:src-layout>`:",
214745444:"Det är mycket viktigt att varje distribution som använder namnrymdspaketet antingen utelämnar :file:`__init__.py` eller använder en :file:`__init__.py` av typen pkgutil. Om någon distribution inte gör det slutar namnrymdsmekanismen att fungera och de andra underpaketen går inte att importera.",
214745445:"Katalogstrukturen ``src-layout`` gör att de flesta :term:`byggmotorer <Build Backend>` automatiskt kan hitta paket. Mer information finns i :ref:`src-layout-vs-flat-layout`. Om du däremot vill hantera vilka paket som ska uteslutas eller inkluderas själv kan du konfigurera det i :file:`pyproject.toml` på den översta nivån:",
214745446:"Samma sak kan åstadkommas med :file:`setup.cfg`:",
214745447:"Eller :file:`setup.py`:",
214745448:":ref:`setuptools` söker som standard igenom katalogstrukturen efter implicita namnrymdspaket.",
214745449:"Ett fullständigt fungerande exempel med två inbyggda namnrymdspaket finns i `exempelprojektet för inbyggda namnrymdspaket <native namespace package example project_>`_.",
214745450:"Eftersom inbyggda namnrymdspaket och namnrymdspaket av typen pkgutil till stor del är kompatibla kan du använda inbyggda namnrymdspaket i distributioner som bara stöder Python 3 och paket av typen pkgutil i distributioner som behöver stödja både Python 2 och 3.",
214745451:"Äldre namnrymdspaket",
214745452:"Dessa två metoder, som användes för att skapa namnrymdspaket före :pep:`420`, betraktas numera som föråldrade och bör inte användas om du inte behöver kompatibilitet med paket som redan använder någon av dem.",
214745453:"Vid migrering av ett befintligt paket måste alla paket som delar namnrymden migreras samtidigt.",
214745454:"Inbyggda namnrymdspaket och paket av typen pkgutil är till stor del kompatibla, men paket av typen pkg_resources är inte kompatibla med de andra metoderna. Det är olämpligt att använda olika metoder i distributioner som tillhandahåller paket i samma namnrymd.",
214745455:"Namnrymdspaket av typen pkgutil",
214745456:"Python 2.3 introducerade modulen :doc:`pkgutil <python:library/pkgutil>` och funktionen :py:func:`python:pkgutil.extend_path`. De kan användas för att deklarera namnrymdspaket som behöver vara kompatibla med både Python 2.3 och senare samt Python 3. Detta var den rekommenderade metoden för största möjliga kompatibilitet.",
214745457:"För att skapa ett namnrymdspaket av typen pkgutil måste du tillhandahålla en :file:`__init__.py` för namnrymdspaketet:",
214745458:"Filen :file:`__init__.py` för namnrymdspaketet måste innehålla följande:",
214745459:"**Varje** distribution som använder namnrymdspaketet måste innehålla en sådan :file:`__init__.py`. Om någon distribution saknar den slutar namnrymdsmekanismen att fungera och de andra underpaketen går inte att importera. Eventuell ytterligare kod i :file:`__init__.py` blir oåtkomlig.",
214745460:"Ett fullständigt fungerande exempel med två namnrymdspaket av typen pkgutil finns i `exempelprojektet för namnrymder med pkgutil <pkgutil namespace example project_>`_.",
214745461:"Namnrymdspaket av typen pkg_resources",
214745462:"Informationen i det här avsnittet är föråldrad och fungerar inte längre (från och med Setuptools 82.0.0). Den finns kvar enbart som historisk referens.",
214745463:"``pkg_resources`` har utfasats och togs helt bort i Setuptools 82.0.0.",
214745464:":doc:`Setuptools <setuptools:index>` tillhandahöll tidigare funktionen ``pkg_resources.declare_namespace`` och argumentet ``namespace_packages`` till :func:`~setuptools.setup`. Tillsammans kunde de användas för att deklarera namnrymdspaket. Metoden stöds inte längre men kan fortfarande förekomma i miljöer med äldre versioner av ``setuptools``. Om du skapar en ny distribution i ett befintligt namnrymdspaket som använder den här metoden rekommenderas att du fortsätter använda den. Metoderna är inte sinsemellan kompatibla och det är olämpligt att försöka migrera ett befintligt paket.",
214745465:"För att skapa ett namnrymdspaket av typen pkg_resources måste du tillhandahålla en :file:`__init__.py` för namnrymdspaketet:",
214745466:"Vissa äldre rekommendationer föreslår följande i namnrymdspaketets :file:`__init__.py`:",
214745467:"Tanken var att paketen i det sällsynta fall då setuptools saknas skulle falla tillbaka på paket av typen pkgutil. Det är olämpligt eftersom namnrymdspaket av typerna pkgutil och pkg_resources inte är sinsemellan kompatibla. Om tillgången till setuptools är ett problem bör paketet i stället uttryckligen vara beroende av setuptools via ``install_requires``.",
214745468:"Slutligen måste varje distribution ange argumentet ``namespace_packages`` till :func:`~setuptools.setup` i :file:`setup.py`. Till exempel:",
214745469:"Publicera utgåvor av distributionspaket med GitHub Actions-arbetsflöden för CI/CD",
214745470:"`GitHub Actions CI/CD`_ låter dig köra en serie kommandon när en händelse inträffar på GitHub-plattformen. Ett vanligt val är ett arbetsflöde som utlöses av en ``push``-händelse. Den här guiden visar hur du publicerar en Python-distribution när en taggad incheckning skickas till förrådet. För publiceringen används `GitHub-åtgärden pypa/gh-action-pypi-publish <pypa/gh-action-pypi-publish GitHub Action_>`_. Guiden använder också GitHubs åtgärder `upload-artifact`_ och `download-artifact`_ för att tillfälligt lagra och ladda ned källpaketen.",
214745471:"Guiden *förutsätter* att du redan har ett projekt som du vet hur du bygger distributioner för och att *det finns på GitHub*. Guiden går inte heller in på hur man bygger plattformsspecifika projekt. Om du har binära komponenter kan du titta på exemplen för GitHub Actions i :ref:`cibuildwheel`.",
214745472:"Konfigurera Trusted Publishing",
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
