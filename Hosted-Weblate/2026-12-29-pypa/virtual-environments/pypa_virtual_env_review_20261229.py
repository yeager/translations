from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-virtual-env-review-20261229';out.mkdir(exist_ok=True)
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
214745134:"Installera paket i en virtuell miljö med kommandot ``pip``",
214745135:"Använda och skapa en kravfil",
214745136:"Den här guiden gäller Python-versioner som stöds, för närvarande 3.8 och senare.",
214745137:"I den här guiden avser termen **paket** ett :term:`distributionspaket <Distribution Package>`, som vanligtvis installeras från en extern värd. Detta skiljer sig från termen :term:`importpaket <Import Package>`, som avser moduler som importeras i din Python-källkod.",
214745138:"En förutsättning för guiden är att du använder en officiell Python-version från <https://www.python.org/downloads/>. Om du använder operativsystemets pakethanterare för att installera Python ska du se till att Python är installerat innan du fortsätter med dessa steg.",
214745139:"Skapa och använda virtuella miljöer",
214745140:"Skapa en ny virtuell miljö",
214745141:":ref:`venv` (för Python 3) låter dig hantera separata paketinstallationer för olika projekt. Det skapar en ”virtuell”, isolerad Python-installation. När du byter projekt kan du skapa en ny virtuell miljö som är isolerad från andra virtuella miljöer. Med en virtuell miljö kan du tryggt installera paket utan att påverka ett annat projekts miljö.",
214745142:"Det rekommenderas att du använder en virtuell miljö när du arbetar med tredjepartspaket.",
214745143:"För att skapa en virtuell miljö går du till projektets katalog och kör följande kommando. Det skapar en ny virtuell miljö i en lokal katalog som heter ``.venv``:",
214745144:"Det andra argumentet anger var den virtuella miljön ska skapas. Vanligtvis kan du skapa den i projektet och kalla den ``.venv``.",
214745145:"``venv`` skapar en virtuell Python-installation i katalogen ``.venv``.",
214745146:"Du bör utesluta katalogen för den virtuella miljön från versionshanteringen med hjälp av ``.gitignore`` eller motsvarande.",
214745147:"Aktivera en virtuell miljö",
214745148:"Innan du kan börja installera eller använda paket i din virtuella miljö måste du aktivera den med ``activate``. När du aktiverar en virtuell miljö läggs sökvägarna till de körbara filerna för ``python`` och ``pip`` som hör till miljön till i skalets ``PATH``.",
214745149:"Kontrollera sökvägen till Python-tolken för att bekräfta att den virtuella miljön är aktiverad:",
214745150:"När den virtuella miljön är aktiv visar kommandot ovan en sökväg som innehåller katalogen ``.venv`` och slutar så här:",
214745151:"När en virtuell miljö är aktiverad installerar pip paket i just den miljön. Det gör att du kan importera och använda paketen i din Python-applikation.",
214745152:"Avaktivera en virtuell miljö",
214745153:"Om du vill byta projekt eller lämna din virtuella miljö avaktiverar du den med ``deactivate``:",
214745154:"När du stänger skalet avaktiveras den virtuella miljön. Om du öppnar ett nytt skalfönster och vill använda den virtuella miljön måste du aktivera den igen.",
214745155:"Återaktivera en virtuell miljö",
214745156:"Om du vill återaktivera en befintlig virtuell miljö följer du samma anvisningar som för att aktivera en virtuell miljö. Du behöver inte skapa en ny.",
214745157:":ref:`pip` är Pythons referenspakethanterare. Den används för att installera och uppdatera paket i en virtuell miljö.",
214745158:"Installationsprogrammen för Python på macOS inkluderar pip. På Linux kan du behöva installera ett ytterligare paket, exempelvis ``python3-pip``. Du kan kontrollera att pip är uppdaterat genom att köra följande:",
214745159:"Därefter bör den senaste versionen av pip vara installerad i din användarspecifika installationskatalog:",
214745160:"Installationsprogrammen för Python på Windows inkluderar pip. Du kan kontrollera att pip är uppdaterat genom att köra följande:",
214745161:"Därefter bör du ha den senaste versionen av pip:",
214745162:"Installera paket med pip",
214745163:"När den virtuella miljön är aktiverad kan du installera paket. Använd kommandot ``pip install`` för att installera paket.",
214745164:"Installera ett paket",
214745165:"Låt oss till exempel installera biblioteket `Requests`_ från :term:`Python Package Index (PyPI)`:",
214745166:"pip bör ladda ned requests och alla dess beroenden och installera dem:",
214745167:"Installera en viss paketversion",
214745168:"Med pip kan du ange vilken version av ett paket som ska installeras med hjälp av :term:`versionsangivelser <Version Specifier>`. Så här installerar du till exempel en viss version av ``requests``:",
214745169:"För att installera den senaste ``2.x``-versionen av requests:",
214745170:"Använd flaggan ``--pre`` för att installera förhandsversioner av paket:",
214745171:"Installera tillägg",
214745172:"Vissa paket har valfria `tillägg <extras_>`_. Du kan be pip installera dem genom att ange tillägget inom hakparenteser:",
214745173:"Installera ett paket från källkod",
214745174:"pip kan installera ett paket direkt från dess källkod. Så här installerar du till exempel källkoden i katalogen ``google-auth``:",
214745175:"Dessutom kan pip installera paket från källkod i :doc:`utvecklingsläge <setuptools:userguide/development_mode>`. Det innebär att ändringar i källkodskatalogen omedelbart påverkar det installerade paketet utan att du behöver installera om det:",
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
