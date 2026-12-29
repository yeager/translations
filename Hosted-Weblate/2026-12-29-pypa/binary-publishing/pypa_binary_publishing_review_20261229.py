from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-binary-publishing-review-20261229';out.mkdir(exist_ok=True)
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
214745392:"Tilläggsmodulens livscykel",
214745393:"FIXME: Det här avsnittet behöver utvecklas.",
214745394:"Konsekvenser av delat statiskt tillstånd och undertolkar",
214745395:"Konsekvenser av GIL",
214745396:"API:er för minnesallokering",
214745397:"ABI-kompatibilitet",
214745398:"CPythons C-API garanterar inte ABI-stabilitet mellan delversioner (3.2, 3.3, 3.4 och så vidare). Det innebär att en tilläggsmodul som byggts mot en viss Python-version normalt bara garanteras fungera med samma delversion av Python, och inte med andra delversioner.",
214745399:"I Python 3.2 infördes Limited API, en väldefinierad delmängd av Pythons C-API. Symbolerna som behövs för Limited API bildar det stabila ABI:t (Stable ABI), som garanteras vara kompatibelt med alla Python 3.x-versioner. Wheel-paket med tilläggsmoduler som byggts mot det stabila ABI:t använder ABI-taggen ``abi3`` för att visa att de är kompatibla med alla Python 3.x-versioner.",
214745400:"På CPythons sida :doc:`C-API:ts stabilitet <python:c-api/stable>` finns detaljerad information om garantierna för API- och ABI-stabilitet, hur du använder Limited API och exakt vad det omfattar.",
214745401:"Bygga binära tilläggsmoduler",
214745402:"FIXME: Beskriv byggmotorerna som finns för att bygga tilläggsmoduler.",
214745403:"Bygga tilläggsmoduler för flera plattformar",
214745404:"Om du planerar att distribuera tilläggsmodulen bör du tillhandahålla :term:`wheel-paket <Wheel>` för alla plattformar du vill stödja. De byggs vanligtvis i system för kontinuerlig integration (CI). Det finns verktyg som hjälper dig att bygga binärfiler som är enkla att vidaredistribuera i CI, däribland :ref:`cibuildwheel` och :ref:`multibuild`.",
214745405:"För de flesta tilläggsmoduler behöver du bygga wheel-paket för alla plattformar som du vill stödja. Det innebär att antalet wheel-paket du behöver bygga är produkten av::",
214745406:"Med CPythons :ref:`stabila ABI <cpython-stable-abi>` kan antalet wheel-paket som behövs minska avsevärt. Ett enda wheel-paket för en plattform kan användas med alla delversioner av Python, vilket tar bort en dimension ur matrisen. Då behöver du inte heller skapa nya wheel-paket för varje ny delversion av Python.",
214745407:"Binära tilläggsmoduler för Windows",
214745408:"Innan du kan bygga en binär tilläggsmodul måste du se till att du har en lämplig kompilator. På Windows används Visual C för att bygga den officiella CPython-tolken, och det bör också användas för att bygga kompatibla binära tilläggsmoduler. Installera `Visual Studio Community Edition <https://visualstudio.microsoft.com/downloads/>`__ för att konfigurera en byggmiljö för binära tilläggsmoduler. En nyare version går bra.",
214745409:"En sak att tänka på är att om du använder Visual Studio 2019 eller senare blir tilläggsmodulen beroende av en ”extra” fil, ``VCRUNTIME140_1.dll``, utöver ``VCRUNTIME140.dll`` som alla tidigare versioner tillbaka till 2015 är beroende av. Det ställer ett extra krav för att använda tilläggsmodulen med CPython-versioner som saknar den extra filen. För att undvika detta kan du lägga till kompileringsargumentet ``/d2FH4-``. Nyare Python-versioner kan innehålla filen.",
214745410:"Vi avråder från att bygga för Python-versioner äldre än 3.5 eftersom äldre versioner av Visual Studio inte längre finns att hämta från Microsoft. Om du ändå behöver bygga för äldre versioner kan du ange ``DISTUTILS_USE_SDK=1`` och ``MSSdk=1`` för att tvinga fram användning av den för närvarande aktiverade MSVC-versionen. Var noga med att inte allokera minne i ett bibliotek och frigöra det i ett annat när du utformar tilläggsmodulen. Undvik också att förlita dig på datastrukturer som har ändrats och så vidare. Verktyg som genererar tilläggsmoduler brukar undvika sådant åt dig.",
214745411:"Binära tilläggsmoduler för Linux",
214745412:"Binärfiler för Linux måste använda en tillräckligt gammal version av glibc för att vara kompatibla med äldre distributioner. Docker-avbildningarna för `manylinux <https://github.com/pypa/manylinux>`_ tillhandahåller en byggmiljö med en glibc-version som är tillräckligt gammal för att stödja de flesta aktuella Linux-distributioner på vanliga arkitekturer.",
214745413:"Binära tilläggsmoduler för macOS",
214745414:"Binärkompatibiliteten på macOS avgörs av den lägsta macOS-version som bygget riktar sig till, exempelvis *10.9*. När du bygger binärfiler på macOS anges den ofta med miljövariabeln ``MACOSX_DEPLOYMENT_TARGET``. Vid bygge med setuptools eller distutils anges målversionen med flaggan ``--plat-name``, exempelvis ``macosx-10.9-x86_64``. Vanliga målversioner för Python-distributioner på macOS finns på `MacPythons Spinning Wheels-wiki <https://github.com/MacPython/wiki/wiki/Spinning-wheels>`_.",
214745415:"Publicera binära tilläggsmoduler",
214745416:"När du publicerar binära tilläggsmoduler via PyPI använder du samma uppladdningsmekanismer som för paket i ren Python. Du bygger ett wheel-paket för tilläggsmodulen med byggmotorn och laddar upp det till PyPI med :doc:`twine <twine:index>`.",
214745417:"Undvik utgåvor med enbart binärfiler",
214745418:"Vi rekommenderar starkt att du publicerar både de binära tilläggsmodulerna och källkoden som användes för att bygga dem. Då kan användarna bygga tilläggsmodulen från källkod om det behövs. Detta krävs bland annat av vissa Linux-distributioner som bygger från källkod i sina egna byggsystem för distributionernas paketförråd.",
214745419:"Svag länkning",
214745420:"Ytterligare resurser",
214745421:"Plattformsoberoende utveckling och distribution av tilläggsmoduler är ett komplext ämne. Den här guiden fokuserar därför främst på att hänvisa till verktyg som automatiserar hanteringen av de underliggande tekniska utmaningarna. De ytterligare resurserna i det här avsnittet riktar sig i stället till utvecklare som vill veta mer om de underliggande binära gränssnitt som systemen använder under körning.",
214745422:"Plattformsoberoende generering av wheel-paket med scikit-build",
214745423:"Paketet `scikit-build <https://scikit-build.readthedocs.io/en/latest/>`_ gör det lättare att abstrahera bort plattformsberoende byggoperationer och ger ytterligare funktioner när du skapar paket med binära tilläggsmoduler. Mer dokumentation om `generatorer för C-körmiljöer, kompilatorer och byggsystem <https://scikit-build.readthedocs.io/en/latest/generators.html>`_ för binära Python-tilläggsmoduler finns också tillgänglig.",
214745424:"Introduktion till tilläggsmoduler i C/C++",
214745425:"För en mer ingående förklaring av hur CPython använder tilläggsmoduler på ett Debian-system, se följande artiklar:",
214745426:"`Vad är (C)Python-tilläggsmoduler? <https://thomasnyberg.com/what_are_extension_modules.html>`_",
214745427:"`Släppa GIL <https://thomasnyberg.com/releasing_the_gil.html>`_",
214745428:"`Skriva CPython-tilläggsmoduler med C++ <https://thomasnyberg.com/cpp_extension_modules.html>`_",
214745429:"Ytterligare överväganden för binära wheel-paket",
214745430:"Webbplatsen `pypackaging-native <https://pypackaging-native.github.io/>`_ behandlar paketering av Python-paket med inbyggd kod mer ingående. Syftet är att ge en översikt över de viktigaste paketeringsfrågorna för sådana projekt, med utförliga förklaringar och referenser.",
214745431:"Exempel på ämnen som behandlas är kompilerade beroenden utanför Python (”inbyggda beroenden”), betydelsen av ABI (Application Binary Interface) för inbyggd kod, beroenden av SIMD-kod och korskompilering.",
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
