from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-packaging-setup-review-20261229';out.mkdir(exist_ok=True)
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
214744864:"Det här avsnittet tar upp några ytterligare detaljer om hur man konfigurerar, paketerar och distribuerar Python-projekt med ``setuptools`` som inte behandlas i introduktionshandledningen i :doc:`/tutorials/packaging-projects`. Det förutsätter fortfarande att du redan känner till innehållet på sidan :doc:`/tutorials/installing-packages`.",
214744865:"Avsnittet syftar *inte* till att täcka bästa praxis för utveckling av Python-projekt som helhet. Det ger till exempel ingen vägledning eller några verktygsrekommendationer för versionshantering, dokumentation eller testning.",
214744866:"Mer referensmaterial finns under :std:doc:`Bygga och distribuera paket <setuptools:userguide/index>` i dokumentationen för :ref:`setuptools`. Vissa råd där kan dock vara inaktuella. Om råden skiljer sig åt bör du följa Python Packaging User Guide.",
214744867:"Förutsättningar för paketering och distribution",
214744868:"Kontrollera först att du redan har uppfyllt :ref:`kraven för att installera paket <installing_requirements>`.",
214744869:'Installera "twine" [1]_:',
214744870:"Du behöver det för att ladda upp projektets :term:`distributionspaket <Distribution Package>` till :term:`PyPI <Python Package Index (PyPI)>` (se :ref:`nedan <Uploading your Project to PyPI>`).",
214744871:"Konfigurera projektet",
214744872:"Inledande filer",
214744873:"Den viktigaste filen är :file:`setup.py`, som finns i roten av projektkatalogen. Se till exempel `setup.py <https://github.com/pypa/sampleproject/blob/db5806e0a3204034c51b1c00dde7d5eb3fa2532e/setup.py>`_ i `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744874:":file:`setup.py` har två huvudsakliga funktioner:",
214744875:"Det är filen där olika delar av projektet konfigureras. Det viktigaste med :file:`setup.py` är att den innehåller en global funktion, ``setup()``. Med funktionens nyckelordsargument definieras projektets specifika detaljer. De viktigaste argumenten förklaras i :ref:`avsnittet nedan <setup() args>`.",
214744876:"Det är kommandoradsgränssnittet för att köra olika kommandon som rör paketering. Kör ``python3 setup.py --help-commands`` för att visa en lista över tillgängliga kommandon.",
214744877:":file:`setup.cfg` är en ini-fil som innehåller standardvärden för alternativen till kommandon i :file:`setup.py`. Se till exempel `setup.cfg <https://github.com/pypa/sampleproject/blob/db5806e0a3204034c51b1c00dde7d5eb3fa2532e/setup.cfg>`_ i `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744878:"README.rst / README.md",
214744879:"Alla projekt bör innehålla en readme-fil som beskriver projektets syfte. Det vanligaste formatet är `reStructuredText <https://docutils.sourceforge.io/rst.html>`_ med filändelsen \"rst\", men det är inget krav. Flera varianter av `Markdown <https://daringfireball.net/projects/markdown/>`_ stöds också (se argumentet :ref:`long_description_content_type <description>` i ``setup()``).",
214744880:"Se till exempel `README.md <https://github.com/pypa/sampleproject/blob/main/README.md>`_ från `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744881:"I projekt som använder :ref:`setuptools` 0.6.27 eller senare inkluderas vanliga readme-filer (:file:`README.rst`, :file:`README.txt` eller :file:`README`) som standard i källdistributioner. Det inbyggda biblioteket :ref:`distutils` får detta beteende från och med Python 3.7. Dessutom inkluderar :ref:`setuptools` 36.4.0 och senare en :file:`README.md` om den finns. Om du använder setuptools behöver du inte ange din readme-fil i :file:`MANIFEST.in`. Annars bör du ta med den uttryckligen.",
214744882:"MANIFEST.in",
214744883:"En :file:`MANIFEST.in` behövs när du måste paketera ytterligare filer som inte automatiskt inkluderas i en källdistribution. För information om hur du skriver en :file:`MANIFEST.in`, inklusive en lista över vad som inkluderas som standard, se \":ref:`Using MANIFEST.in`\".",
214744884:"Du kanske ändå inte behöver använda en :file:`MANIFEST.in`. I `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_ har manifestfilen till exempel tagits bort eftersom alla nödvändiga filer inkluderas av :ref:`setuptools` 43.0.0 och senare.",
214744886:"LICENSE.txt",
214744887:"Varje paket bör innehålla en licensfil som beskriver distributionsvillkoren. I många jurisdiktioner får ingen annan än upphovsrättsinnehavaren lagligen använda eller distribuera paket utan en uttrycklig licens. Om du är osäker på vilken licens du ska välja kan du använda resurser som `GitHubs Choose a License <https://choosealicense.com/>`_ eller rådfråga en jurist.",
214744888:"Se till exempel `LICENSE.txt <https://github.com/pypa/sampleproject/blob/main/LICENSE.txt>`_ från `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744889:"<ditt paket>",
214744890:"Det vanligaste är att lägga Python-modulerna och paketen under ett enda paket på den översta nivån med samma :ref:`namn <setup() name>` som projektet, eller ett mycket snarlikt namn. Det är dock inget krav.",
214744891:"Se till exempel paketet `sample <https://github.com/pypa/sampleproject/tree/main/src/sample>`_ som ingår i `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744892:"Argument till setup()",
214744893:"Som nämnts ovan är det viktigaste med :file:`setup.py` att den innehåller en global funktion, ``setup()``. Med funktionens nyckelordsargument definieras projektets specifika detaljer.",
214744894:"Några av dem förklaras tillfälligt nedan tills informationen flyttas någon annanstans. Hela listan finns :doc:`i dokumentationen för setuptools <setuptools:references/keywords>`.",
214744895:"De flesta kodavsnitten kommer från `setup.py <https://github.com/pypa/sampleproject/blob/db5806e0a3204034c51b1c00dde7d5eb3fa2532e/setup.py>`_ i `PyPA:s exempelprojekt <https://github.com/pypa/sampleproject>`_.",
214744896:"Se :ref:`Choosing a versioning scheme` för mer information om hur versioner kan användas för att förmedla kompatibilitetsinformation till användarna.",
214744897:"``packages``",
214744898:"Sätt ``packages`` till en lista över alla :term:`paket <Import Package>` i projektet, inklusive underpaket på alla nivåer. Paketen kan listas manuellt, men ``setuptools.find_packages()`` hittar dem automatiskt. Använd nyckelordsargumentet ``include`` för att bara hitta angivna paket. Använd ``exclude`` för att utesluta paket som inte ska publiceras och installeras.",
214744899:"``py_modules``",
214744900:"Om projektet innehåller fristående Python-moduler i en enda fil som inte ingår i något paket, sätt ``py_modules`` till en lista med modulernas namn (utan filändelsen ``.py``) så att :ref:`setuptools` känner till dem.",
214744902:'Använd "install_requires" för att ange vilka beroenden projektet minst behöver för att köras. När projektet installeras med :ref:`pip` används denna specifikation för att installera dess beroenden.',
214744903:'Mer om hur du använder "install_requires" finns i :ref:`install_requires vs Requirements files`.',
214744904:"``package_data``",
214744905:"Ofta behöver ytterligare filer installeras i ett :term:`paket <Import Package>`. Det är ofta data som har nära anknytning till paketets implementation eller textfiler med dokumentation som kan vara av intresse för programmerare som använder paketet. Dessa filer kallas \"paketdata\".",
214744906:"Värdet måste vara en avbildning från paketnamn till en lista över relativa sökvägar som ska kopieras till paketet. Sökvägarna tolkas relativt katalogen som innehåller paketet.",
214744907:"Mer information finns i :std:doc:`Inkludera datafiler <setuptools:userguide/datafiles>` i :std:doc:`dokumentationen för setuptools <setuptools:index>`.",
214744908:"``data_files``",
214744909:"Att konfigurera :ref:`Package Data` räcker för de flesta behov, men ibland kan du behöva placera datafiler *utanför* dina :term:`paket <Import Package>`. Direktivet ``data_files`` gör det möjligt. Det är främst användbart när du behöver installera filer som används av andra program, som kanske inte känner till Python-paket.",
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
