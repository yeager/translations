from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-flow-review-20261229';out.mkdir(exist_ok=True)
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
214744541:'Kalenderbaserade versionsnummer har vanligtvis formen *år.månad*, till exempel 23.12 för december 2023.',
214744542:':doc:`Pip <pip:index>`, det vanliga installationsverktyget för Python-paket, använder kalenderversionering.',
214744544:'Löpande numrering är det enklaste möjliga versionsschemat. Det består av ett enda tal som ökas vid varje utgåva. För utvecklaren är det mycket enkelt att hantera, men för slutanvändaren är det svårast att följa, eftersom numren säger lite eller inget om API:ts bakåtkompatibilitet.',
214744545:'Scheman kan också kombineras. Ett projekt kan till exempel kombinera datumbaserad versionering med löpande numrering till ett schema av formen *år.löpnummer*. Det visar enkelt utgåvans ungefärliga ålder utan att i övrigt binda projektet till en viss utgivningstakt under året.',
214744547:'Offentliga versionsidentifierare är utformade för distribution via :term:`PyPI <Python Package Index (PyPI)>`. Verktygen för Python-paketering stöder också en :ref:`lokal versionsidentifierare <local-version-identifiers>`, som kan identifiera lokala utvecklingsbyggen som inte är avsedda att publiceras eller ändrade varianter av en utgåva som underhålls av en vidareutgivare.',
214744548:'En lokal versionsidentifierare består av en offentlig versionsidentifierare följd av ”+” och en lokal versionsetikett. Ett paket med Fedora-specifika korrigeringar kan till exempel ha versionen ”1.2.1+fedora.4”. Ett annat exempel är versioner som beräknas av setuptools-scm_, ett insticksprogram för setuptools som läser versionen från Git-data. I ett Git-förråd med några incheckningar sedan senaste utgåvan skapar setuptools-scm en version som ”0.5.dev1+gd00980f”, eller om förrådet har ospårade ändringar, som ”0.5.dev1+gd00980f.d20231217”.',
214744549:'Hämta versionsinformation under körning',
214744550:'Versionsinformation för alla :term:`distributionspaket <Distribution Package>` som är lokalt tillgängliga i den aktuella miljön kan hämtas under körning med standardbibliotekets funktion :func:`importlib.metadata.version`::',
214744551:'Många projekt väljer också att versionsmärka sina :term:`importpaket <Import Package>` på översta nivån genom att tillhandahålla attributet ``__version__`` på paketnivå::',
214744552:'Den här tekniken kan vara särskilt värdefull för kommandoradsprogram som vill att versionsfrågor, till exempel ``pip -V``, ska köras så snabbt som möjligt.',
214744553:'Utgivare som vill säkerställa att de rapporterade versionerna för distributionspaketet och importpaketet stämmer överens kan läsa diskussionen :ref:`single-source-version` för tänkbara tillvägagångssätt.',
214744554:'Eftersom importpaket och moduler inte *måste* publicera versionsinformation under körning på det här sättet, se det tillbakadragna förslaget i :pep:`PEP 396 <396>`, bör attributet ``__version__`` bara efterfrågas via gränssnitt som man vet tillhandahåller det, till exempel när ett projekt hämtar sin egen eller ett direkt beroendes version. Annars bör koden utformas så att den hanterar att attributet saknas [#fallback-to-dist-version]_.',
214744555:'Vissa projekt kan behöva publicera versionsinformation för externa API:er som skiljer sig från modulens egen version. Sådana projekt bör definiera egna sätt att hämta den relevanta informationen under körning. Standardbibliotekets modul :mod:`ssl` erbjuder till exempel flera sätt att hämta versionen av det underliggande OpenSSL-biblioteket::',
214744556:'Fler exempel på ovanliga versionsnummer finns i ett `blogginlägg <versions-seth-larson_>`_ av Seth Larson.',
214744557:'För några personliga synpunkter på frågan, se dessa blogginlägg av `Hynek Schlawack <semver-hynek-schlawack_>`_, `Donald Stufft <semver-donald-stufft_>`_, `Bernát Gábor <semver-bernat-gabor_>`_ och `Brett Cannon <semver-brett-cannon_>`_. För ett humoristiskt perspektiv kan du läsa om ZeroVer_.',
214744558:'En fullständig lista som kopplar namn på översta nivån som kan importeras till de distributionspaket som tillhandahåller importpaketen och modulerna kan hämtas med standardbibliotekets funktion :func:`importlib.metadata.packages_distributions`. Även kod som försöker härleda en version att rapportera för alla importerbara namn på översta nivån kan alltså falla tillbaka på distributionspaketets versionsinformation om attributet ``__version__`` saknas. I så fall är det bara standardbibliotekets moduler och moduler som lagts till på annat sätt än genom installation av Python-paket som saknar rapporterbar versionsinformation.',
214744559:'Paketeringsflödet',
214744560:'Dokumentet beskriver översiktligt flödet för att publicera och distribuera ett :term:`distributionspaket <Distribution Package>`, vanligtvis till `Python Package Index (PyPI)`_. Det riktar sig till paketutgivare och utgår från att de också är paketets upphovspersoner.',
214744561:'Även om :doc:`handledningen <tutorials/packaging-projects>` går igenom hur man förbereder ett enkelt paket för utgivning beskriver den inte alla steg och filer som krävs eller vad de behövs till.',
214744562:'För att publicera ett paket behövs ett flöde från upphovspersonens källkod till slutanvändarens Python-miljö. Stegen är följande',
214744563:'Ha ett källkodsträd som innehåller paketet. Det är vanligtvis en utcheckning från ett versionshanteringssystem (VCS).',
214744564:'Förbered en konfigurationsfil som beskriver paketets metadata, som namn och version, och hur byggartefakterna skapas. För de flesta paket är detta en :file:`pyproject.toml` som underhålls manuellt i källkodsträdet.',
214744565:'Skapa byggartefakter som ska skickas till tjänsten för paketdistribution, vanligtvis PyPI. Det rör sig normalt om en :term:`källdistribution (sdist) <Source Distribution (or "sdist")>` och en eller flera :term:`byggda distributioner (wheel-filer) <Built Distribution>`. De skapas av ett byggverktyg med hjälp av konfigurationsfilen från föregående steg. För ett rent Python-paket räcker det ofta med en generell wheel-fil.',
214744566:'Ladda upp byggartefakterna till tjänsten för paketdistribution.',
214744567:'Då finns paketet på tjänsten för paketdistribution. För att använda paketet måste slutanvändarna',
214744568:'hämta en av paketets byggartefakter från tjänsten för paketdistribution.',
214744569:'installera den i sin Python-miljö, vanligtvis i katalogen ``site-packages``. Steget kan omfatta ett bygg- eller kompileringssteg som i så fall måste beskrivas i paketets metadata.',
214744570:'De två sista stegen utförs vanligtvis av :ref:`pip` när en slutanvändare kör ``pip install``.',
214744571:'Stegen ovan beskrivs mer i detalj nedan.',
214744572:'Källkodsträdet',
214744573:'Källkodsträdet innehåller paketets källkod, vanligtvis en utcheckning från ett versionshanteringssystem. Den version av koden som används för att skapa byggartefakterna är oftast en utcheckning baserad på en tagg som hör till versionen.',
214744574:'Konfigurationsfilen',
214744575:'Konfigurationsfilen beror på verktyget som används för att skapa byggartefakterna. Vedertagen praxis är att använda en :file:`pyproject.toml` i formatet `TOML format`_.',
214744576:'Filen :file:`pyproject.toml` behöver åtminstone en tabell ``[build-system]`` som anger byggverktyget. Det finns många byggverktyg, bland annat :ref:`flit`, :ref:`hatch`, :ref:`pdm`, :ref:`poetry`, :ref:`setuptools`, `trampolim`_ och `whey`_. I varje verktygs dokumentation framgår vad som ska stå i tabellen ``[build-system]``.',
214744577:'Här är till exempel en tabell för :ref:`hatch`:',
214744578:'Med en sådan tabell i :file:`pyproject.toml` kan ett :term:`byggfrontend <Build Frontend>` som :ref:`build` köra det valda byggverktygets :term:`byggbakände <Build Backend>` för att skapa byggartefakterna. Byggverktyget kan också erbjuda en egen frontend. Ett installationsverktyg som :ref:`pip` fungerar också som frontend när det kör byggverktygets backend för att installera från en källdistribution.',
214744579:'Det valda byggverktyget avgör vilken ytterligare information som krävs i :file:`pyproject.toml`. Du kan till exempel ange',
214744580:'en tabell ``[project]`` med projektets :doc:`centrala metadata </specifications/core-metadata/>` (namn, version, upphovsperson och så vidare),',
214744581:'en tabell ``[tool]`` med verktygsspecifika konfigurationsalternativ.',
}
wanted=set(translations);current=units('state:empty')
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if i in (214744562,214744567,214744579):t+=':'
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
