from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-modernize-review-20261229';out.mkdir(exist_ok=True)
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
214745270:"Om din README är skriven i reStructuredText hindrar ogiltig markup den från att återges, vilket gör att PyPI i stället bara visar README-filens råa källtext.",
214745271:"Observera att Sphinx-tillägg som används i dokumentationssträngar, exempelvis :doc:`direktiv <sphinx:usage/restructuredtext/directives>` och :doc:`roller <sphinx:usage/restructuredtext/roles>` (till exempel \"``:py:func:`getattr```\" eller \"``:ref:`my-reference-label```\"), inte är tillåtna här och leder till felmeddelanden som \"``Error: Unknown interpreted text role \"py:func\".``\".",
214745272:"Du kan kontrollera din README efter fel i markupen före uppladdningen så här:",
214745273:"Installera den senaste versionen av `twine <https://github.com/pypa/twine>`_. Version 1.12.0 eller senare krävs:",
214745274:"Bygg projektets källdistribution och wheel-paket enligt :ref:`Packaging Your Project`.",
214745275:"Kör ``twine check`` på källdistributionen och wheel-paketet:",
214745276:"Kommandot rapporterar eventuella problem med att återge din README. Om markupen kan återges korrekt visar kommandot ``Checking distribution FILENAME: Passed``.",
214745299:"Använda TestPyPI",
214745309:"Hur moderniserar man ett projekt som bygger på ``setup.py``?",
214745310:"Bör ``pyproject.toml`` läggas till?",
214745311:"En :term:`pyproject.toml`-fil rekommenderas starkt. Att en :file:`pyproject.toml`-fil finns gör i sig inte så stor skillnad. [#]_ Det som faktiskt rekommenderas starkt är tabellen ``[build-system]`` i :file:`pyproject.toml`.",
214745312:"Observera att den påverkar pips funktion för byggisolering, se nedan.",
214745313:"Nej, :file:`setup.py` kan finnas i ett modernt projekt baserat på :ref:`setuptools`. Filen :term:`setup.py` är en giltig konfigurationsfil för setuptools som råkar vara skriven i Python. Följande kommandon har dock utfasats och **FÅR INTE** köras längre. Använd de rekommenderade ersättningskommandona i stället:",
214745314:"``python -m build``",
214745315:"Mer information:",
214745316:":ref:`setup-py-deprecated`",
214745317:"Var börjar man?",
214745318:":term:`projektet <project>` måste innehålla en :file:`pyproject.toml` i källkodsträdets rot med en tabell ``[build-system]`` som ser ut så här:",
214745319:"Det här är det standardiserade sättet att tala om för :term:`bygggränssnitt <Build Frontend>` att :ref:`setuptools` är projektets :term:`byggmotor <Build Backend>`.",
214745320:"Observera att förekomsten av en :file:`pyproject.toml` (även en tom fil) får :ref:`pip` att som standard använda *byggisolering*.",
214745321:":ref:`distributing-packages`",
214745322:":ref:`pyproject-build-system-table`",
214745323:":doc:`pip:reference/build-system`",
214745324:"Hur hanterar man ytterligare byggberoenden?",
214745325:"Om :file:`setup.py` utöver setuptools självt är beroende av andra tredjepartsbibliotek (utanför Pythons standardbibliotek) måste de anges i listan ``requires`` i tabellen ``[build-system]``, så att bygggränssnittet vet att de ska installeras när :term:`distributionspaketen <Distribution Package>` byggs.",
214745326:"Till exempel kräver en :file:`setup.py` som denna:",
214745327:"en :file:`pyproject.toml` som denna (filen :file:`setup.py` förblir oförändrad):",
214745328:"Vad är byggisolering?",
214745329:"Bygggränssnitt skapar vanligtvis en tillfällig virtuell miljö där de bara installerar byggberoendena (och deras beroenden) som anges under ``build-system.requires`` och startar bygget i den miljön.",
214745330:"För vissa projekt är isoleringen oönskad och kan då avaktiveras så här:",
214745331:"``python -m build --no-isolation``",
214745332:"``python -m pip install --no-build-isolation``",
214745333:"Hur hanterar man paketeringsmetadata?",
214745334:"Alla statiska metadata kan vid behov flyttas till en tabell ``[project]`` i :file:`pyproject.toml`.",
214745335:"kan helt ersättas av en :file:`pyproject.toml`-fil som denna:",
214745336:"Läs :ref:`pyproject-project-table` för den fullständiga specifikationen av vad som får ingå i tabellen ``[project]``.",
214745337:"Hur hanterar man dynamiska metadata?",
214745338:"Om vissa fält i paketeringsmetadatan inte är statiska måste de listas som ``dynamic`` i den här tabellen ``[project]``.",
214745339:"kan moderniseras så här:",
214745340:":ref:`declaring-project-metadata-dynamic`",
214745341:"Vad händer om något som inte kan ändras förväntar sig en ``setup.py``-fil?",
214745342:"Det kan till exempel finnas en process som inte enkelt kan ändras och som behöver köra ett kommando som ``python setup.py --name``.",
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
