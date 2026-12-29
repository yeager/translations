from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-managed-recommendations-review-20261229';out.mkdir(exist_ok=True)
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
214747024:"Det här avsnittet är informativt. Det beskriver bästa praxis som vi anser att distributioner bör följa om de inte har särskilda skäl att göra på annat sätt.",
214747025:"Markera installationen som externt hanterad",
214747026:"Distributioner bör skapa en fil med namnet ``EXTERNALLY-MANAGED`` i sin ``stdlib``-katalog.",
214747027:"Vägled användare till virtuella miljöer",
214747028:"Filen bör innehålla ett användbart och distributionsanpassat felmeddelande som förklarar både hur man installerar systemomfattande paket med distributionens pakethanterare och hur man skapar en virtuell miljö. Om användare ofta har tillgång till kommandot ``python3`` i din distribution, särskilt om ``pip`` eller ``get-pip`` finns, men ``python3 -m venv`` inte fungerar, bör meddelandet tydligt ange hur man får ``python3 -m venv`` att fungera korrekt.",
214747029:"Överväg att paketera pipx_, ett verktyg för att installera program skrivna i Python, och rekommendera det i felmeddelandet. pipx skapar automatiskt en virtuell miljö för enbart det aktuella programmet. Det är ett mycket bättre standardval för slutanvändare som själva inte använder Python men vill installera programvara skriven i Python som saknas i distributionen. Om distributionen tillhandahåller pipx slipper man det ironiska i att instruera användare att köra ``pip install --user --break-system-packages pipx`` för att *undvika* att skada systempaketen. Överväg att låta distributionens Python-paket eller Python-miljö för slutanvändare, till exempel ``python3`` i Fedora eller ``python3-full`` i Debian, bero på pipx.",
214747030:"Behåll markörfilen i behållaravbilder",
214747031:"Distributioner som producerar officiella avbilder för behållare med ett enda program, till exempel Docker-avbilder, bör behålla filen ``EXTERNALLY-MANAGED``. Helst bör den finnas kvar även om en användare installerar paketuppdateringar i avbilden, till exempel med ``RUN apt-get dist-upgrade``.",
214747032:"Skapa separata kataloger för distributionen och lokala installationer",
214747033:"Distributioner bör placera två separata sökvägar i systemtolkens ``sys.path``, en för paket som distributionen installerar och en för paket som den lokala systemadministratören installerar. De bör konfigurera ``sysconfig.get_default_scheme()`` så att det pekar på den senare sökvägen. Då kommer verktyg som pip inte att ändra distributionsinstallerade paket. Den lokala systemadministratörens sökväg bör stå före distributionens sökväg i ``sys.path`` så att lokala installationer prioriteras.",
214747034:"Ett exempel: Fedora och Debian, liksom deras avledningar, genomför denna uppdelning genom att använda ``/usr/local`` för lokalt installerade paket och ``/usr`` för distributionsinstallerade paket. Fedora använder ``/usr/local/lib/python3.x/site-packages`` respektive ``/usr/lib/python3.x/site-packages``. (Debian använder ``/usr/local/lib/python3/dist-packages`` respektive ``/usr/lib/python3/dist-packages`` som ytterligare en separation från en lokalt kompilerad Python-tolk. Om du bygger och installerar CPython från uppströmskällkoden i ``/usr/local/bin`` söker den i ``/usr/local/lib/python3/site-packages``. Debian vill säkerställa att paket som installeras med den lokalt byggda tolken inte visas i ``sys.path`` för distributionens tolk.)",
214747035:"Uppdelningen mellan ``/usr/local`` och ``/usr`` motsvarar hur miljövariabeln ``PATH`` vanligtvis innehåller ``/usr/local/bin:/usr/bin`` och programvara utanför distributionen som standard installeras i ``/usr/local``. Uppdelningen rekommenderas av `Filesystem Hierarchy Standard`__.",
214747036:"Det finns två sätt att göra detta. Om du bygger och paketerar Python-bibliotek direkt, till exempel genom att paketeringsverktygen packar upp en wheel-fil eller anropar ``setup.py install``, kan du låta verktygen använda en katalog som inte ingår i något ``sysconfig``-schema men ändå finns i ``sys.path``.",
214747037:"Det andra sättet är följande: låt standardschemat för ``sysconfig`` ändras beroende på om koden körs under ett paketbygge eller i ett installerat system. Anpassningsmekanismerna i ``sysconfig`` från bpo-43976_ bör göra detta enkelt när de har godkänts och implementerats. Låt paketeringsverktyget ange en miljövariabel eller någon annan identifierbar konfiguration och definiera en funktion ``get_preferred_schemes`` som returnerar ett annat schema när den anropas inifrån ett paketbygge. Då kan du använda ``pip install`` som en del av distributionens paketering.",
214747038:"Vi föreslår alternativet ``--scheme=...`` för att låta pip använda ett visst schema. (Se `Implementation Notes`_ nedan för hur pip för närvarande avgör vilket schema som ska användas.) När alternativet finns kan du vid lokal testning och eventuellt vid faktisk paketering köra exempelvis ``pip install --scheme=posix_distro`` för att uttryckligen installera ett paket på distributionens plats och därmed kringgå ``get_preferred_schemes``. Om det är absolut nödvändigt kan du också använda ``pip uninstall --scheme=posix_distro`` för att ta bort paket från den systemhanterade katalogen med pip.",
214747039:"För att installera paket med pip skulle du också behöva antingen dölja markörfilen ``EXTERNALLY-MANAGED`` så att pip får köras eller åsidosätta den på kommandoraden. Du kan använda samma metod för att dölja markörfilen i byggchroot-miljöer som i behållaravbilder.",
214747040:"Fördelen med att automatisera detta genom att dölja markörfilen i byggmiljön och låta ``get_preferred_schemes`` automatiskt returnera distributionens schema är att ett vanligt ``pip install`` fungerar under ett paketbygge. Det innebär i allmänhet att ett oförändrat byggskript från uppströmsprojektet som råkar anropa ``pip install`` internt gör rätt. Du kan också se till att paketeringsprocessen alltid anropar ``pip install --scheme=posix_distro --break-system-packages``, vilket också skulle fungera.",
214747041:"Vilket tillvägagångssätt som är bäst beror i hög grad på distributionens konventioner och mekanismer för paketering.",
214747042:"Även de ``sysconfig``-sökvägar som inte är avsedda för importerbar Python-kod, alltså ``include``, ``platinclude``, ``scripts`` och ``data``, bör ha två varianter, en för distributionspaketerad programvara och en för lokalt installerad programvara. Distributionen bör konfigureras så att båda kan användas. En typisk FHS-kompatibel distribution använder till exempel ``/usr/local/include`` för standardschemats ``include`` och ``/usr/include`` för distributionspaketerade headerfiler och placerar båda på kompilatorns sökväg. Den använder ``/usr/local/bin`` för standardschemats ``scripts`` och ``/usr/bin`` för distributionens ingångspunkter och placerar båda i ``$PATH``.",
214747043:"Implementationsanteckningar",
214747044:"Det här avsnittet är informativt och innehåller anteckningar som är relevanta för både specifikationen och möjliga implementationer.",
214747045:"För närvarande, i maj 2021, erbjuder pip inget direkt sätt att välja ett mål för ``sysconfig``-schemat, men vid installation finns tre sätt att slå upp scheman:",
214747046:"``pip install``",
214747047:"Anropar ``sysconfig.get_default_scheme()``, vilket vanligtvis motsvarar ``get_preferred_scheme('prefix')`` i CPython från uppströmsprojektet och i de flesta nuvarande distributioner.",
214747048:"``pip install --prefix=/some/path``",
214747049:"Anropar ``sysconfig.get_preferred_scheme('prefix')``.",
214747050:"``pip install --user``",
214747051:"Anropar ``sysconfig.get_preferred_scheme('user')``.",
214747052:"Slutligen skriver ``pip install --target=/some/path`` direkt till ``/some/path`` utan att slå upp något schema.",
214747053:"Debian har för närvarande en `korrigering som ändrar standardplatsen för installation i en virtuell miljö`__, med hjälp av några heuristiker, bland annat kontroll av miljövariabeln ``VIRTUAL_ENV``. Syftet är främst att katalogen i en virtuell miljö ska förbli ``site-packages`` och inte ``dist-packages``. Detta påverkar inte förslaget nämnvärt, eftersom korrigeringens implementation inte ändrar standardschemat i ``sysconfig`` och i synnerhet inte ändrar resultatet av ``sysconfig.get_path(\"stdlib\")``.",
214747054:"Fedora har för närvarande en `korrigering som ändrar standardplatsen för installation utanför rpmbuild`__, som används för att genomföra lösningen med två systemomfattande kataloger. Begreppsmässigt är det samma sorts anpassningsmekanism som avsågs i bpo-43976_, men den har implementerats som en kodändring i ``distutils`` i stället för ett ändrat ``sysconfig``-schema.",
214747055:"Implementationen av ``is_virtual_environment`` ovan och logiken för att läsa in filen ``EXTERNALLY-MANAGED`` och hitta felmeddelandet i den kan med fördel läggas till i standardbiblioteket, i ``sys`` respektive ``sysconfig``, för att centralisera implementationerna. De behöver dock inte läggas till ännu.",
214747056:"Upphovsrätt",
214747057:"Det här dokumentet överlämnas till allmän egendom eller licensieras enligt CC0-1.0-Universal, beroende på vilket som är mer tillåtande.",
214747058:"Juni 2022: Specifikationen godkändes genom :pep:`668`.",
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
