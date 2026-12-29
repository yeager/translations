from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-distribution-review-20261229';out.mkdir(exist_ok=True)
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
214744910:"Varje par ``(directory, files)`` i följden anger installationskatalogen och filerna som ska installeras där. ``directory`` måste vara en relativ sökväg (även om detta kan ändras i framtiden, se `ärende 92 för wheel <https://github.com/pypa/wheel/issues/92>`_), och tolkas relativt installationsprefixet (Pythons ``sys.prefix`` vid en standardinstallation och ``site.USER_BASE`` vid en användarinstallation). Varje filnamn i ``files`` tolkas relativt skriptet :file:`setup.py` i roten av projektets källdistribution.",
214744911:"Mer information finns i avsnittet om distutils i :ref:`Installera ytterligare filer <setuptools:distutils-additional-files>`.",
214744912:"Vid installation av paket som egg stöds inte ``data_files``. Om projektet använder :ref:`setuptools` måste du därför installera det med ``pip``. Om du måste använda ``python setup.py`` behöver du i stället ange alternativet ``--old-and-unmanageable``.",
214744914:"Även om ``setup()`` stöder nyckelordet :ref:`scripts <setuptools:distutils-installing-scripts>` för att ange färdiga skript som ska installeras, rekommenderas :ref:`console_scripts`-ingångspunkter för kompatibilitet mellan plattformar (se nedan).",
214744915:"Välja en versionshanteringsmodell",
214744916:"Se :ref:`versioning` för information om vanliga modeller för versionsnumrering och hur du väljer mellan dem.",
214744917:'Arbeta i "utvecklingsläge"',
214744918:"Du kan installera ett projekt i redigerbart läge (”editable” eller ”develop”) medan du arbetar med det. När ett projekt är installerat i redigerbart läge kan du ändra det på plats utan att installera om det. Ändringar i Python-källfilerna i projekt som installerats i redigerbart läge träder i kraft nästa gång en tolkningsprocess startas.",
214744919:'För att installera ett Python-paket i redigerbart utvecklingsläge byter du till projektkatalogens rot och kör följande:',
214744920:"Kommandoradsflaggan ``-e`` för pip är en förkortning av ``--editable``, och ``.`` avser den aktuella arbetskatalogen. Tillsammans betyder de alltså att den aktuella katalogen (ditt projekt) installeras i redigerbart läge. Detta installerar också alla beroenden som anges med ``install_requires`` och alla skript som anges med ``console_scripts``. Beroendena installeras i vanligt, icke redigerbart läge.",
214744921:'Du kanske också vill installera några av dina beroenden i redigerbart läge. Anta till exempel att projektet kräver ”foo” och ”bar”, men att du vill installera ”bar” från ett versionshanteringssystem i redigerbart läge. Då kan du skapa en kravfil så här::',
214744922:'Den första raden anger att ditt projekt och dess beroenden ska installeras. Den andra raden åsidosätter beroendet ”bar”, så att det hämtas från versionshanteringssystemet i stället för från PyPI.',
214744923:'Om du däremot vill installera ”bar” från en lokal katalog i redigerbart läge bör kravfilen se ut så här, med de lokala sökvägarna överst i filen::',
214744924:"Annars hämtas beroendet från PyPI på grund av kravfilens installationsordning. Mer om kravfiler finns i avsnittet :ref:`Kravfil <pip:Requirements Files>` i pips dokumentation. Mer om installation från versionshanteringssystem finns i avsnittet :ref:`Stöd för versionshanteringssystem <pip:VCS Support>` i samma dokumentation.",
214744925:"Om du slutligen inte vill installera några beroenden alls kan du köra följande:",
214744926:"Mer information finns i avsnittet :doc:`Utvecklingsläge <setuptools:userguide/development_mode>` i dokumentationen för :ref:`setuptools`.",
214744927:"Paketera projektet",
214744928:"För att projektet ska kunna installeras från ett :term:`paketindex <Package Index>` som :term:`PyPI <Python Package Index (PyPI)>` behöver du skapa en :term:`distribution <Distribution Package>` (även kallad ett :term:`paket <Distribution Package>`) för projektet.",
214744929:"Innan du kan bygga wheel-paket och källdistributioner för projektet behöver du installera paketet ``build``:",
214744930:"Källdistributioner",
214744931:'Som minimum bör du skapa en :term:`källdistribution <Source Distribution (or "sdist")>`:',
214744932:"En ”källdistribution” är obyggd (den är alltså ingen :term:`byggd distribution <Built Distribution>`) och kräver ett byggsteg när den installeras med pip. Även om distributionen består av ren Python (utan tilläggsmoduler) behövs ett byggsteg för att ta fram installationsmetadata från :file:`setup.py` och/eller :file:`setup.cfg`.",
214744933:"Wheel-paket",
214744934:"Du bör också skapa ett wheel-paket för projektet. Ett wheel-paket är ett :term:`byggt paket <Built Distribution>` som kan installeras utan att genomgå byggprocessen. Att installera wheel-paket går betydligt snabbare för slutanvändaren än att installera från en källdistribution.",
214744935:"Om projektet består av ren Python skapar du ett :ref:`wheel-paket för ren Python (se avsnittet nedan) <Pure Python Wheels>`.",
214744936:"Om projektet innehåller kompilerade tilläggsmoduler skapar du ett så kallat :ref:`*plattformsberoende wheel-paket* (se avsnittet nedan) <Platform Wheels>`.",
214744937:"Om projektet också stöder Python 2 *och* saknar C-tillägg bör du skapa ett så kallat *universellt wheel-paket* genom att lägga till följande i :file:`setup.cfg`:",
214744938:"Använd bara den här inställningen om projektet saknar C-tillägg *och* stöder både Python 2 och 3.",
214744939:"Wheel-paket för ren Python",
214744940:"*Wheel-paket för ren Python* innehåller inga kompilerade tilläggsmoduler och kräver därför bara ett enda Python-wheel-paket.",
214744941:"Så här bygger du wheel-paketet:",
214744942:"Paketet ``wheel`` upptäcker att koden består av ren Python och bygger ett wheel-paket vars namn anger att det kan användas på alla Python 3-installationer. Mer om namngivning av wheel-filer finns i :pep:`425`.",
214744943:"Om du kör ``build`` utan ``--wheel`` eller ``--sdist`` bygger det båda filerna åt dig. Det är användbart när du inte behöver flera wheel-paket.",
214744944:"Plattformsberoende wheel-paket",
214744945:"*Plattformsberoende wheel-paket* är specifika för en viss plattform, exempelvis Linux, macOS eller Windows, vanligtvis för att de innehåller kompilerade tilläggsmoduler.",
214744946:"Paketet ``wheel`` upptäcker att koden inte består av ren Python och bygger ett wheel-paket vars namn anger att det bara kan användas på plattformen där det byggdes. Mer om namngivning av wheel-filer finns i :pep:`425`.",
214744947:":term:`PyPI <Python Package Index (PyPI)>` stöder för närvarande uppladdning av plattformsberoende wheel-paket för Windows, macOS och ABI:t ``manylinux*`` för flera Linux-distributioner. Det senare definieras närmare i :pep:`513`.",
214744948:"Ladda upp projektet till PyPI",
214744949:"När du körde kommandot för att skapa distributionen skapades en ny katalog, ``dist/``, under projektets rotkatalog. Där hittar du distributionsfilerna som ska laddas upp.",
214744950:"Filerna skapas bara när du kör kommandot för att skapa distributionen. Det innebär att du måste bygga om dem varje gång du ändrar projektets källkod eller konfigurationen i :file:`setup.py` innan du kan distribuera ändringarna till PyPI.",
214744951:"Innan du publicerar i det ordinarie PyPI-förrådet kanske du vill öva på `PyPI:s testsajt <https://test.pypi.org/>`_, som töms med jämna mellanrum. Se :ref:`using-test-pypi` för hur du konfigurerar den för användning.",
214744952:"I andra källor kan du stöta på hänvisningar till ``python setup.py register`` och ``python setup.py upload``. Dessa metoder för att registrera och ladda upp ett paket avråds **bestämt** eftersom de i vissa Python-versioner kan använda en HTTP-anslutning i klartext eller en overifierad HTTPS-anslutning, vilket gör att ditt användarnamn och lösenord kan avlyssnas under överföringen.",
214744953:"Tolken för reStructuredText som används på PyPI är **inte** Sphinx! För att värna alla användares säkerhet är dessutom vissa typer av webbadresser och direktiv förbjudna eller tas bort (till exempel direktivet ``.. raw::``). **Innan** du försöker ladda upp distributionen bör du kontrollera att de korta och långa beskrivningarna i :file:`setup.py` är giltiga. Det kan du göra genom att köra :std:doc:`twine check <index>` på paketfilerna:",
214744955:"Först behöver du ett användarkonto på :term:`PyPI <Python Package Index (PyPI)>`. Du kan skapa ett konto `med formuläret på PyPI:s webbplats <https://pypi.org/account/register/>`_.",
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
