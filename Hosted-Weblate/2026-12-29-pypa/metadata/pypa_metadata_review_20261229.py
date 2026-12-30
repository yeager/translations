from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-metadata-review-20261229';out.mkdir(exist_ok=True)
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
214748580:"Nyckeln ``requires`` är en lista över paket som behövs för att bygga ditt paket. En :term:`frontend <Build Frontend>` bör installera dem automatiskt när den bygger paketet. Frontends kör vanligen byggen i isolerade miljöer, så utelämnade beroenden här kan orsaka byggfel. Listan bör alltid innehålla din backends paket och kan innehålla andra byggberoenden. Den lägsta version som anges i kodblocket ovan är den som införde stöd för :ref:`de nya licensmetadata <license-and-license-files>`.",
214748581:"Nyckeln ``build-backend`` är namnet på det Python-objekt som byggverktygens frontends använder för att utföra bygget.",
214748582:"Båda dessa värden anges i dokumentationen för din byggbackend eller genereras av dess kommandoradsgränssnitt. Du bör inte behöva anpassa inställningarna.",
214748583:"Ytterligare konfiguration av byggverktyget finns antingen i ett avsnitt ``tool`` i ``pyproject.toml`` eller i en särskild fil som byggverktyget definierar. När du till exempel använder ``setuptools`` som byggbackend kan ytterligare konfiguration läggas i en fil ``setup.py`` eller ``setup.cfg``. Genom att ange ``setuptools.build_meta`` i byggkonfigurationen kan verktygen hitta och använda dessa filer automatiskt.",
214748584:"Konfigurera metadata",
214748585:"Öppna :file:`pyproject.toml` och ange följande innehåll. Ändra ``name`` så att ditt användarnamn ingår. Då får du ett unikt paketnamn som inte krockar med paket som andra deltagare laddar upp.",
214748586:"``name`` är paketets *distributionsnamn*. Det kan vara vilket namn som helst så länge det bara innehåller bokstäver, siffror, ``.``, ``_`` och ``-``. Namnet får inte redan vara upptaget på PyPI. **Se till att ändra det till ditt användarnamn** i denna självstudie, så att du inte försöker ladda upp ett paket med samma namn som ett befintligt paket.",
214748587:"``version`` är paketets version. Vissa byggbackends låter dig ange den på andra sätt, till exempel från en fil eller Git-tagg.",
214748588:"``authors`` identifierar paketets upphovspersoner. Ange namn och e-postadress för varje person. Du kan också lista ``maintainers`` i samma format.",
214748589:"``description`` är en kort sammanfattning av paketet i en mening.",
214748590:"``readme`` är en sökväg till en fil med en detaljerad beskrivning av paketet. Den visas på paketets informationssida på PyPI. Här hämtas beskrivningen från :file:`README.md`, vilket är vanligt. Det finns också en mer avancerad tabellform som beskrivs i :ref:`guiden för pyproject.toml <writing-pyproject-toml>`.",
214748591:"``requires-python`` anger vilka Python-versioner projektet stöder. Ett installationsprogram som :ref:`pip` söker bland äldre paketversioner tills det hittar en med stöd för rätt Python-version.",
214748592:"``classifiers`` ger indexet och :ref:`pip` ytterligare metadata om paketet. Här är paketet bara kompatibelt med Python 3 och är oberoende av operativsystem. Ange alltid åtminstone vilka Python-versioner och operativsystem paketet fungerar med. En fullständig lista över klassificeringar finns på https://pypi.org/classifiers/.",
214748593:"``license`` är SPDX-:term:`licensuttrycket <License Expression>` för dina :term:`distributionsarkiv <Distribution Archive>`.",
214748594:"``license-files`` är listan över sökvägsmönster till licensfilerna, relativa till katalogen där :file:`pyproject.toml` finns.",
214748595:"Med ``urls`` kan du ange valfritt antal ytterligare länkar som ska visas på PyPI. Det kan till exempel vara länkar till källkod, dokumentation och ärendehanterare.",
214748596:"Se :ref:`guiden för pyproject.toml <writing-pyproject-toml>` för detaljer om dessa och andra fält som kan anges i tabellen ``[project]``. Andra vanliga fält är ``keywords`` för att göra paketet lättare att hitta och ``dependencies`` för de beroenden som krävs för att installera paketet.",
214748597:"Skapa README.md",
214748598:"Öppna :file:`README.md` och ange följande innehåll. Du kan anpassa det om du vill.",
214748599:"Skapa en LICENSE-fil",
214748600:"Det är viktigt att varje :term:`distributionsarkiv <Distribution Archive>` som laddas upp till Python Package Index innehåller en licens. Den anger på vilka villkor användarna får använda sitt exemplar av arkivet. För hjälp att välja licens, se https://choosealicense.com/. När du har valt licens öppnar du :file:`LICENSE` och anger licenstexten. Om du till exempel valde MIT-licensen:",
214748601:"De flesta byggbackends inkluderar licensfiler i paket automatiskt. Se dokumentationen för din backend för detaljer. Om du anger sökvägen till licensen i nyckeln ``license-files`` i :file:`pyproject.toml` och din byggbackend stöder :pep:`639`, inkluderas filen automatiskt i paketet.",
214748602:"Inkludera andra filer",
214748603:"Filerna ovan inkluderas automatiskt i din :term:`källdistribution <Source Distribution (or \"sdist\")>`. Om du vill inkludera ytterligare filer, se dokumentationen för din byggbackend.",
214748604:"Skapa distributionsarkiv",
214748605:"Nästa steg är att skapa :term:`distributionspaket <Distribution Package>` för paketet. Det är arkiv som laddas upp till Python Package Index och kan installeras med :ref:`pip`.",
214748606:"Kontrollera att du har den senaste versionen av PyPA:s :ref:`build` installerad:",
214748607:"Om du får problem med installationen, se självstudien :doc:`installing-packages`.",
214748608:"Kör nu detta kommando från samma katalog där :file:`pyproject.toml` finns:",
214748609:"Kommandot bör skriva ut mycket text och när det är klart skapa två filer i katalogen :file:`dist`:",
214748610:"Filen ``tar.gz`` är en :term:`källdistribution <Source Distribution (or \"sdist\")>` medan filen ``.whl`` är en :term:`byggd distribution <Built Distribution>`. Nyare versioner av :ref:`pip` föredrar byggda distributioner men använder källdistributioner vid behov. Du bör alltid ladda upp en källdistribution och tillhandahålla byggda distributioner för de plattformar som projektet stöder. Vårt exempelpaket är kompatibelt med Python på alla plattformar, så bara en byggd distribution behövs.",
214748611:"Ladda upp distributionsarkiven",
214748612:"Nu är det äntligen dags att ladda upp paketet till Python Package Index!",
214748613:"Det första du behöver göra är att registrera ett konto på TestPyPI, en separat instans av paketindexet avsedd för tester och experiment. Den passar bra för denna självstudie, där vi inte nödvändigtvis vill ladda upp till det riktiga indexet. Gå till https://test.pypi.org/account/register/ och följ stegen på sidan för att registrera ett konto. Du måste också verifiera din e-postadress innan du kan ladda upp paket. Mer information finns i :doc:`/guides/using-testpypi`.",
214748614:"För att ladda upp projektet säkert behöver du en `API-token`_. Skapa en på https://test.pypi.org/manage/account/#api-tokens och välj ”Entire account” som ”Scope”. **Stäng inte sidan förrän du har kopierat och sparat tokenvärdet. Du får inte se det igen.**",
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
