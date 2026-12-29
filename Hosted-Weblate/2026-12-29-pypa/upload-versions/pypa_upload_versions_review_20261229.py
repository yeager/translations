from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-upload-versions-review-20261229';out.mkdir(exist_ok=True)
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
214744956:"Nu skapar du en `API-token <API token_>`_ för PyPI så att du kan ladda upp projektet på ett säkert sätt.",
214744957:"Gå till https://pypi.org/manage/account/#api-tokens och skapa en ny `API-token <API token_>`_. Begränsa inte dess räckvidd till ett visst projekt eftersom du skapar ett nytt projekt.",
214744958:"**Stäng inte sidan förrän du har kopierat och sparat tokenvärdet. Du kommer inte att få se det igen.**",
214744959:"För att slippa kopiera och klistra in tokenvärdet vid varje uppladdning kan du skapa en :file:`$HOME/.pypirc`-fil:",
214744960:"**Tänk på att tokenvärdet då lagras i klartext.**",
214744961:"Mer information finns i :ref:`specifikationen <pypirc>` för :file:`.pypirc`.",
214744962:"Ladda upp dina distributioner",
214744963:"När du har ett konto kan du ladda upp dina distributioner till :term:`PyPI <Python Package Index (PyPI)>` med hjälp av :ref:`twine`.",
214744964:"En version laddas upp på samma sätt oavsett om projektet redan finns på PyPI. Om det ännu inte finns skapas det automatiskt när den första versionen laddas upp.",
214744965:"För den andra och senare utgåvor kräver PyPI bara att den nya utgåvans versionsnummer skiljer sig från alla tidigare utgåvors.",
214744966:"Du kan se om paketet har laddats upp genom att gå till adressen ``https://pypi.org/project/<sampleproject>``, där ``sampleproject`` är namnet på projektet du laddade upp. Det kan ta en minut eller två innan projektet visas på webbplatsen.",
214744967:"Beroende på plattform kan detta kräva root- eller administratörsbehörighet. :ref:`pip` överväger för närvarande att ändra detta genom att `göra användarinstallationer till standard <https://github.com/pypa/pip/issues/1668>`_.",
214744968:"Avsluta stödet för äldre Python-versioner",
214744969:"Möjligheten att släppa stödet för äldre Python-versioner möjliggörs av standarden :ref:`core-metadata` 1.2 genom attributet :ref:`Requires-Python <core-metadata-requires-python>`.",
214744970:"Installationsverktyg som stöder metadata 1.2 eller senare, exempelvis pip, följer specifikationen genom att jämföra den aktuella Python-miljön med den version som krävs enligt paketets metadata. Om de inte stämmer överens försöker verktyget installera den senaste paketdistribution som stöder den Python-miljön.",
214744971:"Den här mekanismen kan användas för att släppa stödet för äldre Python-versioner genom att ändra attributet ``Requires-Python`` i paketets metadata.",
214744972:"Förutsättningar",
214744973:"Arbetsflödet kräver att användaren som installerar paketet använder pip [#]_ eller något annat installationsverktyg som stöder specifikationen för metadata 1.2.",
214744974:"Hantera universella wheel-paket",
214744975:"Traditionellt har projekt med :ref:`setuptools` som tillhandahåller Python-kod som fungerar likadant i både Python 2 och Python 3 skapat :term:`wheel-paket <Wheel>` med taggen ``py2.py3`` i namnet. När stödet för Python 2 avslutas är det viktigt att komma ihåg att ändra taggen till enbart ``py3``. Den konfigureras ofta i :file:`setup.cfg` under avsnittet ``[bdist_wheel]`` genom att ange ``universal = 1``.",
214744976:"Om du använder den här metoden ska du antingen ta bort alternativet eller avsnittet, eller uttryckligen sätta ``universal`` till ``0``:",
214744977:"Vid :ref:`utfasad <setup-py-deprecated>` direkt körning av ``setup.py`` kan flaggan ``--universal`` på kommandoraden åsidosätta inställningen.",
214744978:"Ange vilken Python-version som krävs",
214744979:"1. Installera twine",
214744980:"Se till att du har den senaste versionen av twine. Gör så här:",
214744981:"2. Ange versionsintervallen för de Python-versioner som stöds",
214744982:"Ange de versionsintervall som beskriver vilka Python-versioner som stöds i projektets :file:`pyproject.toml`. Konfigurationsfältet :ref:`requires-python` motsvarar kärnmetadatafältet :ref:`Requires-Python <core-metadata-requires-python>`:",
214744983:"Du kan ange versionsintervall och undantagsregler som följer specifikationen för :ref:`versionsangivelser <version-specifiers>`, exempelvis minst Python 3.9. Eller minst Python 3.7, med undantag för korrigeringsversionerna 3.7.0 och 3.7.1:",
214744984:"Om du använder byggmotorn :ref:`setuptools`, se dokumentationen om `beroendehantering <dependency-management_>`_ för fler alternativ.",
214744985:"Undvik att lägga till övre gränser för versionsintervallen, till exempel ``\">= 3.8, < 3.10\"``. Det kan orsaka olika fel och versionskonflikter. Se `diskussionen <discourse-discussion_>`_ för mer information.",
214744986:"3. Validera metadata före publicering",
214744987:"I ett Python-källkodspaket (zip- eller tar.gz-filen som du laddar ned) finns en textfil som heter PKG-INFO.",
214744989:"Du kan se innehållet i den genererade filen så här:",
214744990:"Kontrollera att följande stämmer innan du publicerar paketet:",
214744991:"Om du har uppgraderat korrekt bör värdet för ``Metadata-Version`` vara 1.2 eller högre.",
214744992:"Fältet ``Requires-Python`` är angivet och motsvarar det du specificerat i konfigurationsfilen.",
214744993:"4. Publicera paketet",
214744994:"Fortsätt enligt anvisningarna i :ref:`Ladda upp projektet till PyPI <Uploading your Project to PyPI>`.",
214744995:"Avsluta stödet för en Python-version",
214744996:"I princip bör åtminstone stödet i metadata för Python-versioner behållas så länge som möjligt. När det väl tas bort tvingas personer som fortfarande är beroende av en version att nedgradera paketet. Om stödet för en viss version däremot hindrar en ny funktion eller om andra problem uppstår bör metadatan ``Requires-Python`` ändras. Det beror också på om projektet behöver vara stabilt och vältestat för en bredare användargrupp.",
214744997:"Varje ändring av versionskompatibiliteten bör få en egen utgåva.",
214744998:"När du avslutar stödet för en Python-version kan det också löna sig att generellt modernisera kodens syntax, utöver att uppdatera versionerna på synliga ställen som testmiljön. Verktyg som pyupgrade_ eller `ruff <https://docs.astral.sh/ruff/linter/>`_ kan automatisera en del av arbetet.",
214744999:"Stöd för specifikationen för metadata 1.2 lades till i pip 9.0.",
214745000:"Värd för ett eget enkelt paketförråd",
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
