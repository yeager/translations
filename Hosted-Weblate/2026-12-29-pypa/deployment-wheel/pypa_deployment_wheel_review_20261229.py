from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-deployment-wheel-review-20261229';out.mkdir(exist_ok=True)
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
214746157:"`Beeware <https://pybee.org/>`_",
214746158:"`Brython <https://brython.info/>`_",
214746160:"Om du *inte* är intresserad av att använda ett ramverk eller en plattform, eller bara undrar över några av teknikerna och metoderna som ramverken ovan använder, kan du läsa vidare nedan.",
214746161:"Beroende av en förinstallerad Python",
214746162:"Beroende på sammanhanget är chansen stor att Python redan är installerat på en valfri dator. Python har länge ingått som standard i de flesta Linux- och Mac-operativsystem. Du kan därför i många fall räkna med att Python redan finns i dina datacenter eller på utvecklares och dataforskares persondatorer.",
214746163:"Tekniker som stöder den här modellen är:",
214746165:":doc:`zipapp <python:library/zipapp>` (hjälper inte till att hantera beroenden, kräver Python 3.5 eller senare)",
214746166:":gh:`shiv <linkedin/shiv#user-content-shiv>` (kräver Python 3)",
214746167:"Av alla metoder här är den som bygger på en förinstallerad Python mest beroende av målmiljön. Det ger också det minsta paketet, ibland bara några få megabyte eller till och med kilobyte.",
214746168:"Generellt ökar paketets storlek när beroendet av målsystemet minskar. Lösningarna här är därför ungefär ordnade efter stigande storlek på resultatet.",
214746169:"Beroende av ett separat ekosystem för programdistribution",
214746170:"Under lång tid saknade många operativsystem, däribland Mac och Windows, inbyggd pakethantering. Först på senare tid fick dessa system så kallade appbutiker, men även de fokuserar på konsumentapplikationer och erbjuder lite för utvecklare.",
214746171:"Utvecklare sökte länge lösningar och tog i den processen fram egna system för pakethantering, exempelvis `Homebrew <https://brew.sh/>`_. Det mest relevanta alternativet för Python-utvecklare är ett paketekosystem som kallas `Anaconda <https://en.wikipedia.org/wiki/Anaconda_(Python_distribution)>`_. Anaconda är byggt kring Python och blir allt vanligare inom akademiska, analytiska och andra dataorienterade miljöer. Det har till och med nått `serverorienterade miljöer <https://web.archive.org/web/20190403064038/https://www.paypal-engineering.com/2016/09/07/python-packaging-at-paypal/>`_.",
214746172:"Anvisningar för att bygga och publicera i Anacondas ekosystem:",
214746175:"En liknande modell innebär att man installerar en alternativ Python-distribution, men den stöder inte godtyckliga paket på operativsystemsnivå:",
214746176:"`ActiveState ActivePython <https://www.activestate.com/platform/supported-languages/python>`_",
214746177:"`WinPython <http://winpython.github.io/>`_",
214746178:"Ta med en egen körbar Python-fil",
214746179:"Det som definierar databehandling som vi känner den är möjligheten att köra program. Varje operativsystem har inbyggt stöd för ett eller flera programformat som det kan köra direkt.",
214746180:"Det finns många metoder och tekniker för att omvandla ditt Python-program till något av dessa format. De flesta innebär att Python-tolken och alla andra beroenden bäddas in i en enda körbar fil.",
214746181:"Den här metoden, som kallas *frysning*, ger bred kompatibilitet och en smidig användarupplevelse, men kräver ofta flera tekniker och en hel del arbete.",
214746182:"Några verktyg för att frysa Python-program:",
214746183:"`pyInstaller <https://pyinstaller.readthedocs.io/en/stable/>`_ – plattformsoberoende",
214746184:"`cx_Freeze <https://marcelotduarte.github.io/cx_Freeze/>`_ – plattformsoberoende",
214746185:"`constructor <https://github.com/conda/constructor>`_ – för kommandoradsbaserade installationsprogram",
214746186:"`py2exe <http://www.py2exe.org/>`_ – endast Windows",
214746187:"`py2app <https://py2app.readthedocs.io/en/latest/>`_ – endast Mac",
214746188:"`osnap <https://github.com/jamesabel/osnap>`_ – Windows och Mac",
214746189:"`pynsist <https://pypi.org/project/pynsist/>`_ – endast Windows",
214746190:"De flesta alternativen ovan gäller driftsättning för en enskild användare. För serverapplikationer med flera komponenter, se :gh:`Chef Omnibus <chef/omnibus#user-content--omnibus>`.",
214746191:"Ta med ett eget användarutrymme",
214746192:"Allt fler operativsystem, däribland Linux, Mac OS och Windows, kan konfigureras för att köra applikationer som paketerats som lätta avbilder. Metoden kallas ofta `virtualisering på operativsystemnivå <https://en.wikipedia.org/wiki/Operating-system-level_virtualization>`_ eller *containerisering*.",
214746193:"Dessa tekniker är till största delen oberoende av Python eftersom de paketerar hela operativsystemets filsystem, inte bara Python eller Python-paket.",
214746194:"Tekniken används mest på Linux-servrar, där den uppstod och där teknikerna nedan fungerar bäst:",
214746195:"`AppImage <https://appimage.org/>`_",
214746196:"`Docker <https://www.fullstackpython.com/docker.html>`_",
214746197:"`Flatpak <https://flatpak.org/>`_",
214746198:"`Snapcraft <https://snapcraft.io/>`_",
214746199:"Ta med en egen kärna",
214746200:"De flesta operativsystem för stationära datorer stöder någon form av klassisk virtualisering, där applikationer körs som avbilder som innehåller ett helt eget operativsystem. Att köra dessa virtuella maskiner, eller VM, är en etablerad metod som är vanlig i datacentermiljöer.",
214746201:"Dessa tekniker används främst för större driftsättningar i datacenter, även om vissa komplexa applikationer kan dra nytta av paketeringen. Teknikerna är oberoende av Python och omfattar:",
214746202:"KVM på Linux",
214746203:"Hyper-V på Windows",
214746204:"`VHD <https://en.wikipedia.org/wiki/VHD_(file_format)>`_, `AMI <https://en.wikipedia.org/wiki/Amazon_Machine_Image>`_ och :doc:`andra format <openstack:user/formats>`",
214746205:"`OpenStack <https://www.redhat.com/en/topics/openstack>`_ – ett molnhanteringssystem skrivet i Python med omfattande stöd för virtuella maskiner",
214746206:"Ta med egen maskinvara",
214746207:"Det mest heltäckande sättet att leverera programvaran vore att leverera den förinstallerad på en maskin. Då skulle användaren bara behöva elektricitet.",
214746208:"Medan de virtuella maskinerna ovan främst är avsedda för tekniskt kunniga används dedikerade apparater av alla, från de mest avancerade datacentren till de yngsta barnen.",
214746209:"Bädda in koden på en enhet från :gh:`Adafruit <adafruit/circuitpython>`, en som kör `MicroPython <https://micropython.org/>`_ eller kraftfullare maskinvara som kör Python. Skicka den sedan till datacentret eller användarnas hem. De ansluter den och kan börja använda den direkt.",
214746210:"En sammanfattning av tekniker för att paketera Python-applikationer.",
214746211:"Det förenklade spektrumet av tekniker för att paketera Python-applikationer.",
214746212:"Hur är det med ...",
214746213:"Avsnitten ovan kan bara sammanfatta en del, och du kanske undrar över några av de mer påfallande luckorna.",
214746214:"Operativsystemspaket",
214746215:"Som nämnts i :ref:`beroende av ett separat ekosystem <depending-on-a-separate-ecosystem>` ovan har vissa operativsystem egna pakethanterare. Om du är säker på vilket operativsystem du riktar dig till kan du förlita dig direkt på ett format som `deb <https://en.wikipedia.org/wiki/Deb_(file_format)>`_ (för Debian, Ubuntu med flera) eller `RPM <https://en.wikipedia.org/wiki/RPM_Package_Manager>`_ (för Red Hat, Fedora med flera) och låta den inbyggda pakethanteraren sköta installation och även driftsättning. Du kan till och med använda `FPM <https://fpm.readthedocs.io/en/latest/cli-reference.html#virtualenv>`_ för att generera både deb- och RPM-paket från samma källa.",
214746216:"I de flesta driftsättningsflöden är operativsystemets pakethanterare bara en del av helheten.",
214746217:":doc:`Virtuella miljöer <python-guide:dev/virtualenvs>` har varit ett oumbärligt verktyg för flera generationer Python-utvecklare, men blir gradvis mindre synliga när verktyg på högre nivå kapslar in dem. Vid paketering används virtuella miljöer som grundläggande byggsten i :doc:`verktyget dh-virtualenv <dh-virtualenv:tutorial>` och `osnap <https://github.com/jamesabel/osnap>`_, som båda kapslar in dem på ett fristående sätt.",
214746218:"För driftsättning i produktion bör du inte förlita dig på att köra ``python -m pip install`` från internet in i en virtuell miljö, som man kan göra i en utvecklingsmiljö. Översikten ovan är full av bättre lösningar.",
214746220:"Ju längre ned i spektrumet du kommer, desto svårare blir det att uppdatera paketets komponenter. Allt är tätare sammanbundet.",
214746221:"Om det exempelvis uppstår ett säkerhetsproblem i kärnan och du driftsätter containrar kan värdsystemets kärna uppdateras utan att applikationen behöver byggas om. Om du driftsätter VM-avbilder behöver du ett nytt bygge. Huruvida den här skillnaden gör ett alternativ säkrare är fortfarande en gammal omdebatterad fråga, med rötter i den olösta frågan om `statisk kontra dynamisk länkning <https://www.google.com/search?channel=fs&q=static+vs+dynamic+linking>`_.",
214746222:"Sammanfattning",
214746223:"Paketering i Python har rykte om sig att vara besvärlig. Intrycket är till stor del en följd av Pythons mångsidighet. När du förstår de naturliga gränserna mellan paketeringslösningarna inser du att utbudets variation är ett litet pris Python-programmerare betalar för att använda ett av de mest välbalanserade och flexibla språken.",
214746226:"Ett wheel-paket är ett arkiv i ZIP-format med ett särskilt formaterat filnamn och filändelsen ``.whl``. Det innehåller en enda distribution ungefär så som den skulle installeras enligt PEP 376 med ett visst installationsschema. Även om ett specialiserat installationsprogram rekommenderas kan en wheel-fil installeras genom att helt enkelt packas upp i site-packages med standardverktyget ”unzip”. Då bevaras tillräcklig information för att senare fördela innehållet till dess slutliga sökvägar.",
214746228:"Installera ett wheel-paket ”distribution-1.0-py32-none-any.whl”",
214746229:"Installationen av ett wheel-paket består i princip av två faser:",
214746230:"Packa upp.",
214746231:"Tolka ``distribution-1.0.dist-info/WHEEL``.",
214746232:"Kontrollera att installationsprogrammet är kompatibelt med Wheel-Version. Varna om delversionen är högre och avbryt om huvudversionen är högre.",
214746233:"Om Root-Is-Purelib == 'true', packa upp arkivet i purelib (site-packages).",
214746234:"Annars packar du upp arkivet i platlib (site-packages).",
214746235:"Fördela.",
214746236:"Det uppackade arkivet innehåller ``distribution-1.0.dist-info/`` och, om det finns data, ``distribution-1.0.data/``.",
214746237:"Flytta varje underträd i ``distribution-1.0.data/`` till dess målsökväg. Varje underkatalog i ``distribution-1.0.data/`` är en nyckel i en ordbok över målkataloger, exempelvis ``distribution-1.0.data/(purelib|platlib|headers|scripts|data)``. Underkatalogerna motsvarar :ref:`installationssökvägar som definieras av sysconfig <python:installation_paths>`.",
214746238:"Uppdatera vid behov skript som börjar med ``#!python`` så att de pekar på rätt tolk.",
214746239:"Uppdatera ``distribution-1.0.dist-info/RECORD`` med de installerade sökvägarna.",
214746240:"Ta bort den tomma katalogen ``distribution-1.0.data``.",
214746241:"Kompilera installerade .py-filer till .pyc. Avinstallationsprogram bör kunna ta bort .pyc även om filen inte nämns i RECORD.",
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
