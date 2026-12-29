from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-formats-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744315:'**Diskussioner** ger fördjupad information om ett visst ämne. Om du bara vill få något gjort kan du läsa :doc:`/guides/index`.',
214744318:'``install_requires`` är ett argument till :ref:`setuptools` i :file:`setup.py` som ska ange vad ett projekt *minst* behöver för att fungera korrekt. När :ref:`pip` installerar projektet används den här specifikationen för att installera dess beroenden.',
214744319:'Om projektet till exempel kräver A och B kan ditt ``install_requires`` se ut så här:',
214744320:'Ange dessutom gärna kända nedre eller övre versionsgränser.',
214744321:'Om du till exempel vet att projektet kräver minst v1 av ”A” och v2 av ”B” kan det se ut så här:',
214744322:'Du kanske också vet att projektet ”A” införde en ändring i v2 som gör ditt projekt inkompatibelt med v2 av ”A” och senare versioner. Då är det rimligt att inte tillåta v2:',
214744323:'Det anses inte vara god praxis att använda ``install_requires`` för att låsa beroenden till specifika versioner eller ange underordnade beroenden, alltså beroenden till dina beroenden. Det begränsar användaren i onödan och hindrar denne från att dra nytta av uppgraderade beroenden.',
214744324:'Det är slutligen viktigt att förstå att ``install_requires`` listar ”abstrakta” krav, det vill säga bara namn och versionsbegränsningar som inte anger var beroendena ska hämtas ifrån. Varifrån de ska hämtas, alltså hur kraven ska göras ”konkreta”, avgörs vid installationen med hjälp av alternativen i :ref:`pip`. [1]_',
214744326:':ref:`Kravfiler <pip:Requirements Files>` är enklast uttryckt en lista med argument till :ref:`pip:pip install` som placerats i en fil.',
214744327:'Medan ``install_requires`` anger beroendena för ett enda projekt används :ref:`kravfiler <pip:Requirements Files>` ofta för att ange kraven för en fullständig Python-miljö.',
214744328:'Kraven i ``install_requires`` är minimala. Kravfiler innehåller däremot ofta en fullständig lista med låsta versioner för att möjliggöra :ref:`reproducerbara installationer <pip:Repeatability>` av en hel miljö.',
214744329:'Kraven i ``install_requires`` är ”abstrakta”, alltså inte knutna till något särskilt paketindex. Kravfiler innehåller däremot ofta pip-alternativ som ``--index-url`` eller ``--find-links`` för att göra kraven ”konkreta”, alltså knyta dem till ett visst index eller en katalog med paket. [1]_',
214744330:'Metadata i ``install_requires`` analyseras automatiskt av pip vid installation. Kravfiler används däremot bara när användaren uttryckligen installerar dem med ``python -m pip install -r``.',
214744331:'Mer om ”abstrakta” och ”konkreta” krav finns på https://caremad.io/posts/2013/07/setup-vs-requirement/.',
214744333:'Den här sidan beskriver filformaten som används för att distribuera Python-paket och skillnaderna mellan dem.',
214744336:'En källdistribution är i princip ett arkiv med källkoden i rå form. Konkret är en sdist ett ``.tar.gz``-arkiv som innehåller källkoden och en särskild fil som heter ``PKG-INFO`` med projektets metadata. Tack vare filen slipper paketeringsverktygen beräkna dessa metadata själva, vilket gör dem effektivare. Filen ``PKG-INFO`` följer formatet i :ref:`core-metadata` och är inte avsedd att skrivas för hand [#core-metadata-format]_.',
214744337:'Du kan alltså granska innehållet i en sdist genom att packa upp den med vanliga verktyg för tar-arkiv, till exempel ``tar -xvf`` på UNIX-plattformar som Linux och macOS, eller med :ref:`kommandoradsgränssnittet för Pythons tarfile-modul <python:tarfile-commandline>` på valfri plattform.',
214744338:'Sdists fyller flera syften i paketeringssystemet. När :ref:`pip`, Pythons vanliga paketinstallerare, inte hittar någon wheel-fil att installera försöker det i stället hämta en källdistribution, kompilera en wheel-fil från den och installera den. Källdistributioner används också ofta som paketkälla av nedströmspaketerare, till exempel Linux-distributioner, Conda, Homebrew och MacPorts på macOS, som av olika skäl kan föredra dem framför att till exempel hämta från ett Git-förråd.',
214744339:'En källdistribution känns igen på filnamnet, som har formen :samp:`{package_name}-{version}.tar.gz`, till exempel ``pip-23.3.1.tar.gz``.',
214744340:'Tekniska detaljer om sdist-formatet finns i :ref:`sdist specification <source-distribution-format>`.',
214744342:'En wheel-fil innehåller i princip exakt de filer som behöver kopieras när paketet installeras.',
214744343:'För paket med :term:`tilläggsmoduler <extension module>`, skrivna i kompilerade språk som C, C++ och Rust, finns en stor skillnad mellan sdists och wheel-filer. Modulerna måste kompileras till plattformsberoende maskinkod. För dessa paket innehåller wheel-filerna inte källkod, som C-källfiler, utan kompilerad körbar kod, som ``.so``-filer på Linux eller DLL-filer på Windows.',
214744344:'För varje projektversion finns bara en sdist, men det kan finnas många wheel-filer. Även detta är särskilt relevant för tilläggsmoduler. Den kompilerade koden i en sådan modul är knuten till ett operativsystem och en processorarkitektur och ofta även till en viss version av Python-tolken, såvida inte :ref:`Python stable ABI <cpython-stable-abi>` används.',
214744345:'För rena Python-paket är skillnaden mellan sdists och wheel-filer mindre tydlig. Vanligtvis räcker en enda wheel-fil för alla plattformar och Python-versioner. Python är ett tolkat språk som inte behöver kompileras i förväg, så wheel-filer innehåller ``.py``-filer precis som sdists.',
214744346:'Om du undrar över bytekodsfilerna ``.pyc`` ingår de inte i wheel-filer, eftersom de är billiga att skapa. Om de ingick skulle ett stort antal paket i onödan behöva distribuera en wheel-fil per Python-version i stället för en enda. Installerare som :ref:`pip` skapar dem i stället när paketet installeras.',
214744347:'Det finns ändå viktiga skillnader mellan sdists och wheel-filer, även för rena Python-projekt. Wheel-filer är avsedda att innehålla exakt det som ska installeras. De bör i synnerhet aldrig innehålla tester och dokumentation, medan sdists ofta gör det. Wheel-formatet är också mer komplext än sdist. Det innehåller till exempel en särskild fil som heter ``RECORD``, vilken listar alla filer i wheel-filen tillsammans med en kontrollsumma för varje fils innehåll för att kontrollera hämtningens integritet.',
214744348:'Vid första anblicken kanske du undrar om wheel-filer verkligen behövs för enkla rena Python-projekt. Tänk på att installerare som pip på grund av sdists flexibilitet inte kan installera direkt från dem. De måste först bygga en wheel-fil genom att anropa den :term:`build backend` som anges av sdist-filen. Den kan utföra många olika omvandlingar när den bygger wheel-filen, till exempel kompilera C-tillägg. Därför bör du alltid ladda upp *både* en sdist och en wheel-fil till PyPI eller andra paketindex, även för rena Python-projekt. Det gör installationen mycket snabbare för användarna eftersom wheel-filen kan installeras direkt. Genom att bara innehålla filer som måste installeras ger wheel-filer också mindre hämtningar.',
214744349:'Rent tekniskt är en wheel-fil ett ZIP-arkiv, till skillnad från sdists som är TAR-arkiv. Du kan granska innehållet genom att packa upp det som ett vanligt ZIP-arkiv, till exempel med ``unzip`` på UNIX-plattformar som Linux och macOS, ``Expand-Archive`` i PowerShell på Windows eller :ref:`kommandoradsgränssnittet för Pythons zipfile-modul <python:zipfile-commandline>`. Det kan vara mycket användbart för att kontrollera att wheel-filen innehåller alla filer du behöver.',
214744350:'Inuti en wheel-fil finns paketets filer och en extra katalog som heter :samp:`{package_name}-{version}.dist-info`. Katalogen innehåller olika filer, bland annat ``METADATA` som motsvarar ``PKG-INFO`` i sdists, samt ``RECORD``. Det kan vara användbart för att säkerställa att inga filer saknas i dina wheel-filer.',
214744351:'Filnamnet för en wheel-fil ser ut så här, om man bortser från vissa sällan använda funktioner: :samp:`{package_name}-{version}-{python_tag}-{abi_tag}-{platform_tag}.whl`. Namnkonventionen anger vilka plattformar och Python-versioner wheel-filen är kompatibel med. Namnet ``pip-23.3.1-py3-none-any.whl`` betyder till exempel att:',
214744352:'(``py3``) Den här wheel-filen kan installeras på alla implementationer av Python 3, oavsett om det är CPython, den vanligaste Python-implementationen, eller en alternativ implementation som PyPy_;',
214744353:'(``none``) Den är inte beroende av Python-versionen;',
214744354:'(``any``) Den är inte beroende av plattformen.',
214744355:'Mönstret ``py3-none-any`` är vanligt för rena Python-projekt. Paket med tilläggsmoduler distribuerar vanligtvis flera wheel-filer med mer komplexa taggar.',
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
