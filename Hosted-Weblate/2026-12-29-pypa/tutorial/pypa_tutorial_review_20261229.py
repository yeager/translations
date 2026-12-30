from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-tutorial-review-20261229';out.mkdir(exist_ok=True)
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
214748437:"``Repository`` blir ``repository``, som visas som ``Source Code``",
214748438:"``GitHub`` blir ``github``, som visas som ``Source Code (GitHub)`` (en precisering av ``Source Code``)",
214748439:"Så får du support",
214748440:"För support som gäller ett visst projekt, se länkarna på sidan :doc:`Projects <key_projects>`.",
214748441:"För mer allmänna frågor, eller om du är osäker, kan du `öppna ett ärende <https://github.com/pypa/packaging-problems/issues/new?template=general_issue.yml>`_ i förrådet `packaging-problems <https://github.com/pypa/packaging-problems>`_ på GitHub.",
214748444:"**Självstudierna** är stegvisa vägledningar med rekommenderade arbetssätt som hjälper dig att bekanta dig med paketeringsbegreppen. Mer detaljerad information om särskilda paketeringsämnen finns i :doc:`/guides/index`.",
214748445:"Installera paket",
214748446:"Detta avsnitt går igenom grunderna för hur du installerar Python-:term:`paket <Distribution Package>`.",
214748447:"Observera att termen ”paket” här beskriver en samling programvara som ska installeras och alltså är en synonym till :term:`distribution <Distribution Package>`. Den syftar inte på den typ av :term:`paket <Import Package>` som du importerar i Python-källkoden, det vill säga en behållare för moduler. I Python-gemenskapen är det vanligt att kalla en :term:`distribution <Distribution Package>` för ”paket”. Termen ”distribution” undviks ofta eftersom den lätt kan förväxlas med en Linux-distribution eller en annan större programvarudistribution som Python självt.",
214748448:"Förutsättningar för att installera paket",
214748449:"Detta avsnitt beskriver stegen du bör följa innan du installerar andra Python-paket.",
214748450:"Kontrollera att du kan köra Python från kommandoraden",
214748451:"Innan du går vidare bör du kontrollera att du har Python och att den förväntade versionen är tillgänglig från kommandoraden. Det kan du kontrollera genom att köra:",
214748452:"Du bör få utdata som ``Python 3.6.3``. Om du saknar Python, installera den senaste versionen av 3.x från `python.org`_ eller se avsnittet :ref:`Installera Python <python-guide:installation>` i Hitchhiker’s Guide to Python.",
214748453:"Om du är nybörjare och får ett fel som detta:",
214748454:"Det beror på att detta kommando och de andra föreslagna kommandona i självstudien är avsedda att köras i ett *skal*, även kallat *terminal* eller *konsol*. Se Python for Beginners och dess `getting started tutorial`_ för en introduktion till hur du använder operativsystemets skal och arbetar med Python.",
214748455:"Om du använder ett utökat skal som IPython eller Jupyter Notebook kan du köra systemkommandon som dem i självstudien genom att sätta tecknet ``!`` framför dem:",
214748456:"Det rekommenderas att skriva ``{sys.executable}`` i stället för enbart ``python`` för att säkerställa att kommandona körs i den Python-installation som motsvarar den aktuella notebook-miljön. Den kan skilja sig från installationen som kommandot ``python`` avser.",
214748457:"På grund av hur de flesta Linux-distributioner hanterar övergången till Python 3 bör Linux-användare som använder systemets Python utan att först skapa en virtuell miljö ersätta kommandot ``python`` i självstudien med ``python3`` och ``python -m pip`` med ``python3 -m pip --user``. Kör *inte* något av kommandona med ``sudo``. Om du får ett behörighetsfel, gå tillbaka till avsnittet om att skapa virtuella miljöer, skapa en sådan och fortsätt sedan enligt självstudien.",
214748458:"Kontrollera att du kan köra pip från kommandoraden",
214748459:"Du behöver också kontrollera att :ref:`pip` finns tillgängligt. Det kan du göra genom att köra:",
214748460:"Om du installerade Python från källkod, med ett installationsprogram från `python.org`_ eller via `Homebrew`_ bör pip redan finnas. Om du använder Linux och installerade via operativsystemets pakethanterare kan du behöva installera pip separat. Se :doc:`/guides/installing-using-linux-tools`.",
214748461:"Om ``pip`` inte redan är installerat, försök först installera det med hjälp av standardbiblioteket:",
214748462:"Om du fortfarande inte kan köra ``python -m pip``:",
214748463:"Hämta `get-pip.py <https://bootstrap.pypa.io/get-pip.py>`_ på ett säkert sätt. [1]_",
214748464:"Kör ``python get-pip.py``. [2]_ Detta installerar eller uppgraderar pip. Det kan också installera :ref:`setuptools` och :ref:`wheel` om de saknas.",
214748465:"Var försiktig om operativsystemet eller en annan pakethanterare sköter din Python-installation. get-pip.py samordnar sig inte med dessa verktyg och kan försätta systemet i ett inkonsekvent tillstånd. Du kan använda ``python get-pip.py --prefix=/usr/local/`` för att installera i ``/usr/local``, som är avsedd för lokalt installerad programvara.",
214748466:"Kontrollera att pip är uppdaterat",
214748467:"Se till att du har de senaste funktionerna och rättningarna samt stöd för de senaste specifikationerna för Python-paketering.",
214748468:"Skapa eventuellt en virtuell miljö",
214748469:"Se :ref:`avsnittet nedan <Creating and using Virtual Environments>` för detaljer. Här är grundkommandot för :doc:`venv <python:library/venv>` [3]_ på ett vanligt Linux-system:",
214748470:"Detta skapar en ny virtuell miljö i underkatalogen ``tutorial_env`` och konfigurerar det aktuella skalet så att miljön används som standard för ``python``.",
214748471:"Skapa virtuella miljöer",
214748472:"Virtuella Python-miljöer låter dig installera Python-:term:`paket <Distribution Package>` på en avskild plats för ett visst program. Om du vill installera kommandoradsverktyg globalt på ett säkert sätt, se :doc:`/guides/installing-stand-alone-command-line-tools`.",
214748473:"Tänk dig att ett program behöver version 1 av LibFoo men ett annat kräver version 2. Hur kan du använda båda programmen? Om du installerar allt i /usr/lib/python3.6/site-packages, eller motsvarande standardplats på din plattform, är det lätt att oavsiktligt uppgradera ett program som inte borde uppgraderas.",
}
wanted=set(translations);current=units('state:empty')
translations={i:t for i,t in translations.items() if i in current}
wanted=set(translations)
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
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
