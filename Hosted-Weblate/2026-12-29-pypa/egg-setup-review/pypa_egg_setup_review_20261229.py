from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-egg-setup-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744356:'Alla tekniska detaljer om wheel-formatet finns i :ref:`specifikationen för wheel <binary-distribution-format>`.',
214744358:'”Egg” är ett äldre paketformat som har ersatts av wheel-formatet. Det bör inte längre användas. Sedan augusti 2023 `avvisar PyPI uppladdningar av egg-filer <pypi-eggs-deprecation_>`_.',
214744359:'Här följer en genomgång av de viktigaste skillnaderna mellan wheel och egg.',
214744360:'Egg-formatet introducerades av :ref:`setuptools` 2004, medan wheel-formatet introducerades genom :pep:`427` 2012.',
214744361:'Wheel har en :doc:`officiell standardspecifikation </specifications/binary-distribution-format>`. Det hade inte egg.',
214744362:'Wheel är ett format för :term:`distribution <Distribution Package>`, alltså ett paketeringsformat. [#wheel-importable]_ Egg var både ett distributionsformat och ett installationsformat för körning om det lämnades som ett zip-arkiv, och utformades för att kunna importeras.',
214744363:'Wheel-arkiv innehåller inte ``.pyc``-filer. Om distributionen bara innehåller Python-filer, alltså inga kompilerade tillägg, och är kompatibel med både Python 2 och 3, kan en wheel-fil därför vara ”universell”, ungefär som en :term:`sdist <Source Distribution (or "sdist")>`.',
214744364:'Wheel använder vanliga :ref:`.dist-info-kataloger <recording-installed-packages>`. Egg använde ``.egg-info``.',
214744365:'Wheel har en :ref:`mer omfattande namnkonvention för filer <wheel-file-name-spec>`. Ett enda wheel-arkiv kan ange kompatibilitet med flera versioner och implementationer av Python, ABI:er och systemarkitekturer.',
214744366:'Wheel är versionshanterat. Varje wheel-fil innehåller versionen av wheel-specifikationen och av implementationen som paketerade den.',
214744367:'Internt organiseras wheel efter `sysconfig-sökvägstyper <https://docs.python.org/2/library/sysconfig.html#installation-paths>`_, vilket gör det enklare att konvertera till andra format.',
214744368:'Formatet bygger på e-postformatet. Det skulle knappast väljas i dag, men av hänsyn till bakåtkompatibilitet har det behållits som det vedertagna formatet. För användaren är detta oftast osynligt, eftersom användaren anger metadata på ett sätt som byggbakänden förstår, vanligtvis i ``[project]`` i ``pyproject.toml``, och byggbakänden översätter dem till ``PKG-INFO``.',
214744369:'Under vissa omständigheter kan wheel-filer användas som ett importbart format vid körning, även om :ref:`detta för närvarande saknar officiellt stöd <binary-distribution-format-import-wheel>`.',
214744399:'Är ``setup.py`` föråldrat?',
214744400:'Nej, :term:`setup.py` och :ref:`setuptools` är inte föråldrade.',
214744401:'Setuptools fungerar utmärkt som :term:`build backend` för paketering av Python-projekt. Dessutom är :file:`setup.py` en giltig konfigurationsfil för :ref:`setuptools` som råkar vara skriven i Python i stället för till exempel *TOML*. En liknande metod används av andra verktyg, som *nox* med sin konfigurationsfil :file:`noxfile.py` och *pytest* med :file:`conftest.py`.',
214744402:'Däremot är ``python setup.py`` och användningen av :file:`setup.py` som kommandoradsverktyg föråldrade.',
214744403:'Det innebär att kommandon som följande **INTE FÅR** köras längre:',
214744404:'``python setup.py install``',
214744405:'``python setup.py develop``',
214744406:'``python setup.py sdist``',
214744407:'``python setup.py bdist_wheel``',
214744411:'``python -m pip install .``',
214744412:'``python -m pip install --editable .``',
214744413:'``python -m build`` [#needs-build]_',
214744414:'Det kräver beroendet :ref:`build`. Rekommendationen är att alltid bygga och publicera både källdistributionen och wheel-filen för ett projekt, vilket är vad ``python -m build`` gör. Vid behov kan alternativen ``--sdist`` och ``--wheel`` användas för att bara skapa det ena eller det andra formatet.',
214744415:'För att installera ett setuptools-baserat projekt brukade man köra kommandot ``install`` i :file:`setup.py`, till exempel ``python setup.py install``. Numera rekommenderas att använda :ref:`pip` direkt med ett kommando som ``python -m pip install .``. Punkten ``.`` är en sökväg i filsystemet och betecknar den aktuella katalogen. *pip* tar en sökväg till projektets källkodskatalog i det lokala filsystemet som argument till underkommandot ``install``. Därför är även ``python -m pip install path/to/project`` ett giltigt kommando.',
214744416:'För installation i *develop*-läge, även kallat *editable*-läge, kan du använda alternativet ``--editable`` till pips underkommando *install* i stället för ``python setup.py develop``: ``python -m pip install --editable .``.',
214744417:'En enkel och rekommenderad metod för att bygga :term:`källdistributioner <Source Distribution (or "sdist")>` och :term:`wheel-filer <Wheel>` är att använda verktyget :ref:`build` med ett kommando som ``python -m build``, vilket skapar båda distributionsformaten. Vid behov kan alternativen ``--sdist`` och ``--wheel`` användas för att bara skapa det ena eller det andra formatet. Byggverktyget måste installeras separat.',
214744418:'Kommandot ``python setup.py install`` förklarades föråldrat i setuptools version *58.3.0*.',
214744420:'Vad kan ersätta de andra kommandona för ``python setup.py``?',
214744421:'``python setup.py test``',
214744422:'Rekommendationen är att använda en testkörare som pytest_.',
214744423:'``python setup.py check``, ``python setup.py register`` och ``python setup.py upload``',
}
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json()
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
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
time.sleep(2)
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
