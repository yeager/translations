from pathlib import Path
import requests,json,subprocess,sys,time,polib,re
from auth import token
out=Path(__file__).resolve().parent/'pypa-version-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
s.mount('https://',HTTPAdapter(max_retries=Retry(total=8,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
def units(query=None):
 url='https://hosted.weblate.org/api/translations/pypa/packaging-python-org/sv/units/?page_size=100'
 if query: url+='&q='+query
 found={}
 while url:
  r=s.get(url,timeout=60);r.raise_for_status();j=r.json()
  found.update({u['id']:u for u in j['results']})
  url=j['next']
  if set(wanted)<=found.keys():break
 return found

translations={
214744424:'En tillförlitlig ersättare är :ref:`twine`:',
214744428:'Det behövs inte och stöds inte på :term:`PyPI <Python Package Index (PyPI)>`. Det kan däremot behövas på andra :term:`paketindex <package index>`, till exempel :ref:`devpi`.',
214744430:'En möjlig ersättning är att förlita sig på setuptools-scm_, även om det finns andra alternativ:',
214744433:'Den här guiden föreslår inga ersättningar för följande kommandon:',
214744459:'Även egna kommandon i :file:`setup.py` är föråldrade. Rekommendationen är att flytta dem till ett verktyg för att köra uppgifter eller ett liknande verktyg. Några exempel är chuy, make, nox, tox, pydoit, pyinvoke, taskipy och thx.',
214744461:'Egna byggsteg som skriver över befintliga steg, som ``build_py``, ``build_ext`` och ``bdist_wheel``, eller lägger till nya byggsteg är inte föråldrade. De anropas automatiskt som tidigare.',
214744462:'Bör ``setup.py`` tas bort?',
214744463:'Även om det är föråldrat att använda :file:`setup.py` som ett körbart skript går det bra att använda det som konfigurationsfil för setuptools. Filen behöver troligen inte ändras.',
214744464:'Är filen ``pyproject.toml`` obligatorisk?',
214744465:'Även om det ännu inte är tekniskt nödvändigt är det **STARKT REKOMMENDERAT** att ett projekt har en :file:`pyproject.toml` i källkodsträdets rot med ett innehåll som detta:',
214744466:'Guiden :ref:`modernize-setup-py-project` innehåller fler detaljer om detta.',
214744467:'Om en :term:`byggfrontend <Build Frontend>` saknar en :file:`pyproject.toml` och dess tabell ``[build-system]``, antar den enligt standardbeteendet att :term:`byggbakänden <Build Backend>` är setuptools.',
214744469:'Ett sätt att se på saken är att användningsområdet för setuptools nu har begränsats till rollen som byggbakände.',
214744471:'`Varför du inte bör anropa setup.py direkt <https://blog.ganssle.io/articles/2021/10/setup-py-deprecated.html>`__ av Paul Ganssle',
214744472:':doc:`setuptools:deprecated/commands`',
214744476:'Många Python-:term:`distributionspaket <Distribution Package>` publicerar ett enda Python-:term:`importpaket <Import Package>`. Ofta vill man att attributet ``__version__`` i importpaketet under körning ska ange samma versionsbeteckning som :func:`importlib.metadata.version` anger för distributionspaketet, enligt beskrivningen i :ref:`runtime-version-access`.',
214744477:'Det är också vanligt att man vill härleda versionsinformationen från en *tagg* i versionshanteringssystemet, till exempel ``v1.2.3``, i stället för att uppdatera den manuellt i källkoden.',
214744478:'Vissa projekt kan välja att leva med att uppgifterna anges på flera ställen och förlita sig på automatiserade tester för att säkerställa att värdena inte skiljer sig åt.',
214744479:'Ett alternativ är att projektets valda byggsystem erbjuder ett sätt att ange versionsnumret på ett enda ställe som fungerar som källa för alla andra.',
214744481:'Om koden finns i ett versionshanteringssystem, som Git, kan versionen hämtas från det.',
214744482:'Versionen kan hårdkodas i :file:`pyproject.toml` och byggsystemet kan kopiera den till andra platser där den behövs.',
214744483:'Versionssträngen kan hårdkodas i källkoden, antingen i en fil för detta ändamål, som :file:`_version.txt` (som då måste följa med i projektets källdistribution), eller som ett attribut i en viss modul, till exempel :file:`__init__.py`. Byggsystemet kan sedan hämta den från den plats där den används under körning.',
214744484:'Se byggsystemets dokumentation för den rekommenderade metoden.',
214744485:'Om ett distributionspaket och dess tillhörande importpaket ska ha samma version rekommenderas ett automatiserat test som säkerställer att ``import_name.__version__`` och ``importlib.metadata.version("dist-name")`` anger samma värde. Observera att ``import_name`` och ``dist-name`` har samma namn i många projekt.',
214744487:'Här finns länkar till några byggsystems dokumentation om hantering av versionssträngar.',
214744494:'Med ”flat layout” avses att ett projekts filer ordnas i en katalog eller ett kodförråd så att de olika konfigurationsfilerna och :term:`importpaketen <Import Package>` alla ligger i rotkatalogen.',
214744495:'”src layout” skiljer sig från den platta strukturen genom att den kod som ska kunna importeras, till exempel med ``import awesome_package`` och även kallad :term:`importpaket <Import Package>`, flyttas till en underkatalog. Underkatalogen heter vanligen ``src/``, därav namnet.',
214744496:'Här följer en genomgång av de viktigaste skillnaderna i beteende mellan src-strukturen och den platta strukturen:',
}
wanted=set(translations) | {214744425,214744426,214744427,214744429,214744431,*range(214744434,214744458),*range(214744488,214744493)}
# Command names and link-only entries are language invariant.
invariant={214744425,214744426,214744427,214744429,214744431,*range(214744434,214744458),*range(214744488,214744493)}
current=units('state:empty')
for i in invariant:
 u=current[i];assert len(u['source'])==1 and u['state']==0
 src=u['source'][0]
 assert re.fullmatch(r'``[^`]+``(?: \[#not-pypi\]_)?',src) or re.fullmatch(r'`[^`]+ <https://[^`]+>`_',src),src
 translations[i]=src
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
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
