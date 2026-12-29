from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-binary-extensions-review-20261229';out.mkdir(exist_ok=True)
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
214745343:"Det går alldeles utmärkt att låta en :file:`setup.py`-fil ligga kvar i projektets källkodsträd även när allt innehåll har flyttats till :file:`pyproject.toml`. Filen kan vara så här enkel:",
214745344:":ref:`pyproject-toml-spec`",
214745345:":doc:`setuptools:build_meta`",
214745351:"Paketera binära tilläggsmoduler",
214745353:"En av egenskaperna hos CPythons referenstolk är att den, utöver att låta dig köra Python-kod, också erbjuder ett omfattande C-API som annan programvara kan använda. Ett av de vanligaste användningsområdena för detta API är att skapa importerbara C-tillägg som gör det möjligt att åstadkomma sådant som inte alltid är enkelt i ren Python-kod.",
214745354:"En översikt över binära tilläggsmoduler",
214745355:"Användningsområden",
214745356:"De vanliga användningsområdena för binära tilläggsmoduler brukar delas in i tre kategorier:",
214745357:"**acceleratormoduler**: dessa moduler är helt fristående och skapas enbart för att köras snabbare än motsvarande rena Python-kod i CPython. Helst bör det alltid finnas en motsvarighet i ren Python som reserv om den accelererade versionen inte är tillgänglig på ett visst system. CPythons standardbibliotek använder acceleratormoduler i stor utsträckning. *Exempel*: När Python importerar ``datetime`` används modulen `datetime.py <https://github.com/python/cpython/blob/main/Lib/datetime.py>`_ som reserv om C-implementeringen (`_datetimemodule.c <https://github.com/python/cpython/blob/main/Modules/_datetimemodule.c>`_) inte är tillgänglig.",
214745358:"**omslagsmoduler**: dessa moduler skapas för att exponera befintliga C-gränssnitt för Python-kod. De kan antingen exponera det underliggande C-gränssnittet direkt eller erbjuda ett mer ”pythonskt” API som utnyttjar språkets egenskaper för att göra gränssnittet lättare att använda. CPythons standardbibliotek använder omslagsmoduler i stor utsträckning. *Exempel*: `functools.py <https://github.com/python/cpython/blob/main/Lib/functools.py>`_ är en Python-modul som omsluter `_functoolsmodule.c <https://github.com/python/cpython/blob/main/Modules/_functoolsmodule.c>`_.",
214745359:"**lågnivååtkomst till systemet**: dessa moduler skapas för att komma åt funktioner på lägre nivå i CPythons körmiljö, operativsystemet eller den underliggande maskinvaran. Med plattformsspecifik kod kan tilläggsmoduler åstadkomma sådant som inte är möjligt i ren Python-kod. Ett antal moduler i CPythons standardbibliotek är skrivna i C för att komma åt interna delar av tolken som inte exponeras på språknivå. *Exempel*: ``sys``, som kommer från `sysmodule.c <https://github.com/python/cpython/blob/main/Python/sysmodule.c>`_.",
214745360:"En särskilt anmärkningsvärd egenskap hos C-tillägg är att de, när de inte behöver anropa tolken igen, kan släppa CPythons globala tolklås under långvariga operationer, oavsett om operationerna är processor- eller I/O-begränsade.",
214745361:"Alla tilläggsmoduler passar inte prydligt in i kategorierna ovan. Tilläggsmodulerna som följer med NumPy täcker till exempel alla tre användningsområdena. De flyttar inre slingor till C för att öka hastigheten, omsluter externa bibliotek skrivna i C, FORTRAN och andra språk samt använder systemgränssnitt på låg nivå för både CPython och det underliggande operativsystemet för att stödja samtidig körning av vektoriserade operationer och noggrant styra minneslayouten för objekten som skapas.",
214745362:"Nackdelar",
214745363:"Den främsta nackdelen med binära tilläggsmoduler är att de gör det svårare att distribuera programvaran i efterhand. En av fördelarna med Python är att det till stor del är plattformsoberoende. Språken som används för att skriva tilläggsmoduler, vanligtvis C eller C++ men i princip alla språk som kan bindas till CPythons C-API, kräver däremot ofta särskilda binärfiler för olika plattformar.",
214745364:"Det innebär att binära tilläggsmoduler:",
214745365:"kräver att slutanvändarna antingen kan bygga dem från källkod eller att någon publicerar förbyggda binärfiler för vanliga plattformar",
214745366:"kan vara inkompatibla med olika byggen av CPythons referenstolk",
214745367:"ofta inte fungerar korrekt med alternativa tolkar som PyPy, IronPython eller Jython",
214745368:"gör underhållet svårare om de handkodas, eftersom de som underhåller dem måste behärska både Python och språket som tillägget skrivits i samt detaljerna i CPythons C-API.",
214745369:"gör underhållet svårare om en reservimplementation i ren Python tillhandahålls, eftersom ändringar då måste göras på två ställen och testsviten blir mer komplex för att säkerställa att båda versionerna alltid körs.",
214745370:"En annan nackdel med att förlita sig på binära tilläggsmoduler är att alternativa importmekanismer, som möjligheten att importera moduler direkt från zip-filer, ofta inte fungerar för tilläggsmoduler. Mekanismerna för dynamisk inläsning på de flesta plattformar kan nämligen bara läsa in bibliotek från disk.",
214745371:"Alternativ till handkodade acceleratormoduler",
214745372:"När tilläggsmoduler bara används för att få koden att köras snabbare, efter att prestandamätning visat var hastighetsvinsten motiverar det extra underhållet, bör man även överväga några andra alternativ:",
214745373:"Leta efter befintliga optimerade alternativ. CPythons standardbibliotek innehåller flera optimerade datastrukturer och algoritmer, särskilt i de inbyggda funktionerna och modulerna ``collections`` och ``itertools``. Python Package Index erbjuder också fler alternativ. Ibland kan ett lämpligt val av modul från standardbiblioteket eller en tredje part undanröja behovet av en egen acceleratormodul.",
214745375:"`Cython <https://cython.org/>`__ är en mogen statisk kompilator som kan kompilera det mesta av Python-koden till C-tilläggsmoduler. Redan den första kompileringen kan ge högre hastighet genom att kringgå CPythons tolklager, och Cythons valfria statiska typning kan ge ytterligare hastighetsvinster. Cython medför fortfarande de `nackdelar <disadvantages_>`_ som hör till binära tilläggsmoduler, men har fördelen att tröskeln är lägre för Python-programmerare än med språk som C eller C++.",
214745376:"`Numba <http://numba.pydata.org/>`__ är ett nyare verktyg som skapats av medlemmar i den vetenskapliga Python-gemenskapen. Det syftar till att utnyttja LLVM för att vid körning selektivt kompilera delar av en Python-applikation till inbyggd maskinkod. LLVM måste finnas på systemet där koden körs, men verktyget kan ge betydande hastighetsvinster, särskilt för operationer som lämpar sig för vektorisering.",
214745377:"Alternativ till handkodade omslagsmoduler",
214745379:"Metoderna nedan förenklar inte distributionen alls, men de *kan* avsevärt minska arbetet med att hålla omslagsmoduler uppdaterade.",
214745380:"Förutom att vara användbart för att skapa acceleratormoduler används `Cython <https://cython.org/>`__ också ofta för att skapa omslagsmoduler för C- eller C++-API:er. Gränssnitten omsluts för hand, vilket ger stor frihet att utforma och optimera omslagskoden men kanske inte är lämpligt för att snabbt omsluta mycket stora API:er. Se `listan över tredjepartsverktyg <https://github.com/cython/cython/wiki/AutoPxd>`_ för automatisk omslutning med Cython. Det stöder också prestandainriktade Python-implementationer som tillhandahåller ett C-API liknande CPythons, till exempel PyPy och Pyston.",
214745381:":doc:`pybind11 <pybind11:index>` är ett rent C++11-bibliotek som ger ett tydligt C++-gränssnitt till CPythons (och PyPys) C-API. Det kräver inget förbehandlingssteg utan är helt skrivet i mallbaserad C++. Hjälpmedel för byggen med Setuptools eller CMake ingår. Det bygger på `Boost.Python <https://www.boost.org/doc/libs/1_76_0/libs/python/doc/html/index.html>`__, men kräver varken Boost-biblioteken eller BJam.",
214745382:":doc:`cffi <cffi:index>` är ett projekt som skapats av några av PyPys utvecklare för att göra det enkelt för utvecklare som redan kan både Python och C att exponera sina C-moduler för Python-applikationer. Det gör det också relativt enkelt att skapa ett omslag runt en C-modul utifrån dess headerfiler, även om du själv inte kan C.",
214745383:"En av de viktigaste fördelarna med ``cffi`` är att det är kompatibelt med PyPys JIT-kompilator, så att CFFI:s omslagsmoduler fullt ut kan dra nytta av PyPys spårningsbaserade JIT-optimeringar.",
214745384:"`SWIG <http://www.swig.org/>`__ är en generator för omslagsgränssnitt som låter flera programspråk, däribland Python, samverka med C- och C++-kod.",
214745385:"Standardbibliotekets modul ``ctypes`` är användbar för att komma åt gränssnitt på C-nivå när information från headerfiler saknas. Nackdelen är att den enbart arbetar på C-ABI-nivå och därför saknar automatisk kontroll av att gränssnittet som biblioteket faktiskt exporterar stämmer överens med det som deklareras i Python-koden. Alternativen ovan kan däremot alla arbeta på C-*API*-nivå och använda C-headerfiler för att säkerställa överensstämmelse mellan gränssnittet som biblioteket exporterar och det som Python-omslaget förväntar sig. ``cffi`` *kan* arbeta direkt på C-ABI-nivå, men får då samma problem med bristande överensstämmelse som ``ctypes``.",
214745386:"Alternativ för systemåtkomst på låg nivå",
214745387:"För applikationer som behöver systemåtkomst på låg nivå, oavsett anledning, *är* en binär tilläggsmodul ofta det bästa sättet att gå till väga. Det gäller särskilt åtkomst på låg nivå till själva CPython-körmiljön, eftersom vissa operationer, som att släppa det globala tolklåset, helt enkelt är ogiltiga när tolken kör kod, även om en modul som ``ctypes`` eller ``cffi`` används för att komma åt de berörda C-API-gränssnitten.",
214745388:"När tilläggsmodulen hanterar det underliggande operativsystemet eller maskinvaran snarare än CPythons körmiljö kan det ibland vara bättre att skriva ett vanligt C-bibliotek, eller ett bibliotek i ett annat systemprogrammeringsspråk som C++ eller Rust som kan exportera ett C-kompatibelt ABI, och sedan använda någon av omslagsteknikerna ovan för att göra gränssnittet tillgängligt som en importerbar Python-modul.",
214745389:"Implementera binära tilläggsmoduler",
214745391:"FIXME: Förklara närmare att allt detta är en av anledningarna till att du förmodligen *inte* vill handkoda dina tilläggsmoduler :) ".rstrip(),
214745390:"Guiden :doc:`Utöka och bädda in CPython <python:extending/index>` innehåller en introduktion till hur du skriver en :doc:`egen tilläggsmodul i C <python:extending/extending>`.",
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
