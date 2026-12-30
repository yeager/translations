from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-formats-review-20261229';out.mkdir(exist_ok=True)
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
214744863:"2023-12-14",
214745035:"2023-11-08",
214745103:"2021-07-26",
214745352:"2013-12-08",
218421994:"false",
218421995:"true",
218435651:"På paketindex som PyPI_ hittar du filer i två format, **källdistributioner**, även kallade **sdist**, och **byggda distributioner**, vanligen kallade **wheel-arkiv**. På till exempel `PyPI-sidan för pip 23.3.1 <pip-pypi_>`_ kan du hämta två filer, ``pip-23.3.1.tar.gz`` och ``pip-23.3.1-py3-none-any.whl``. Den första är en sdist och den andra ett wheel-arkiv. Som förklaras nedan har de olika syften. När du publicerar ett paket på PyPI eller någon annanstans bör du alltid ladda upp både en sdist och ett eller flera wheel-arkiv.",
219441734:"De allra flesta nedströms paketansvariga föredrar att bygga paket från källkod i stället för att använda wheel-arkiv från uppströmsprojektet. I vissa fall krävs faktiskt källkod för att paketet ska kunna ingå i distributionen. Det gäller även rena Python-paket som tillhandahåller universella wheel-arkiv. Skäl att använda källdistributioner kan vara följande:",
219441735:":file:`MANIFEST.in` påverkar inte byggda distributioner som wheel-arkiv.",
219441736:"Använd *inte* ``python setup.py install`` eller ``python setup.py develop``. De är föråldrade. Se :ref:`setup-py-deprecated` för bakgrund och :ref:`modernize-setup-py-project` för råd om migrering.",
219441737:"Ett annat exempel på en föråldrad funktion som du *inte* bör använda är argumentet ``setup_requires`` till ``setup()``. Använd i stället :ref:`tabellen [build-system] <pyproject-guide-build-system-table>` i :file:`pyproject.toml`.",
219441738:"``distlib`` är ett bibliotek som implementerar lågnivåfunktioner för paketering och distribution av Python-programvara. Det implementerar flera relevanta PEP:er, standardförslag för Python, och är användbart för utvecklare av paketeringsverktyg från tredje part som vill skapa och ladda upp byggda och källbaserade :term:`distributioner <Distribution Package>`, uppnå interoperabilitet, lösa beroenden, hantera paketresurser och utföra liknande uppgifter.",
219441739:"Setuptools är en samling förbättringar av Pythons distutils som gör det enklare att bygga och distribuera Python-:term:`distributioner <Distribution Package>`, särskilt sådana som är beroende av andra paket.",
219441740:"Se även `auditwheel <https://github.com/pypa/auditwheel>`__, ett verktyg som paketutvecklare använder för att kontrollera och rätta wheel-arkiv med inbyggd kod. Det kan upptäcka beroenden, kontrollera att metadata följer reglerna och reparera arkivet och dess metadata så att externa delade bibliotek länkas och inkluderas korrekt i paketet.",
219441741:"Byggda Python-distributioner",
219441742:"Byggda distributioner fungerar bäst när motsvarande källdistributioner följer med. Även om du inte laddar upp wheel-arkiv för alla operativsystem gör en uppladdad sdist det möjligt för användare på andra plattformar att själva bygga paketet. Publicera som standard både sdist- och wheel-arkiv tillsammans, *såvida* du inte skapar artefakter för ett mycket specifikt användningsfall där du vet att mottagaren bara behöver det ena eller det andra.",
219441743:"Format för wheel-distributioner",
219441744:"Denna sida specificerar wheel-formatet för Python-paket.",
219441745:"Dokumentet använder kortformen ”distro” eftersom termen ”distribution” har en annan betydelse vid Python-paketering, nämligen ett källbaserat eller byggt distributionspaket för en enskild Python-programvara, i betydelsen av ``setuptools.dist.Distribution`` eller ”sdist”. För att undvika förvirring använder dokumentet inte den fristående termen ”distribution”. I Python-paketeringens betydelse används hela uttrycket ”distribution package” eller bara ”package”, se nedan.",
219441746:"Ett verktyg för att installera, uppgradera och ta bort Python-paket i enlighet med Pythons paketeringsstandarder. Den populäraste Python-specifika pakethanteraren är pip_. Ett annat populärt exempel är uv_.",
219441747:"Filnamnet för en sdist standardiserades i :pep:`625`. Det måste ha formen ``{name}-{version}.tar.gz``, där ``{name}`` normaliseras enligt samma regler som för wheel-arkiv, se :ref:`binary-distribution-format`, och ``{version}`` är den kanoniska formen av projektversionen, se :ref:`version-specifiers`.",
219441748:"”Byggverktyg” är automatiserade verktyg avsedda att köras på utvecklingssystem och skapa källbaserade och byggda distributionsarkiv. Integrationsverktyg kan också anropa byggverktyg för att bygga programvara som distribueras som sdist i stället för byggda distributionsarkiv.",
219441749:"”Publiceringsverktyg” är automatiserade verktyg som är avsedda att köras på utvecklingssystem och ladda upp källbaserade och byggda distributionsarkiv till indexservrar.",
219441750:"”Installationsverktyg” är integrationsverktyg som är särskilt avsedda att köras på målsystem för driftsättning. De hämtar källbaserade och byggda distributionsarkiv från en indexserver eller annan angiven plats och driftsätter dem på målsystemet.",
219441751:"Beroende på användningsfallet kan en sdist eller ett wheel-arkiv vara ett lämpligt mål för en direkt URL-referens. Exakt vilka URL:er och mål som stöds beror på verktyget.",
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
