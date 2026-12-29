from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-glossary-review-20261229';out.mkdir(exist_ok=True)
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
214744582:'Se :ref:`guiden om pyproject.toml <writing-pyproject-toml>` för en fullständig genomgång av konfigurationen i ``pyproject.toml``.',
214744583:'Byggartefakter',
214744584:'Källdistributionen (sdist)',
214744585:'En källdistribution innehåller tillräckligt för att installera paketet från källkod i en slutanvändares Python-miljö. Den behöver därför innehålla paketets källkod och kan även innehålla tester och dokumentation. Dessa är användbara för slutanvändare som vill utveckla källkoden och för system där någon lokal kompilering krävs, till exempel för ett C-tillägg.',
214744586:'Paketet :ref:`build` kan anropa ditt byggverktyg för att skapa en sådan:',
214744587:'Ditt byggverktyg kan också ha ett eget gränssnitt för att skapa en sdist.',
214744588:'De byggda distributionerna (wheel-filerna)',
214744589:'En byggd distribution innehåller bara de filer som behövs i slutanvändarens Python-miljö. Inga kompileringssteg krävs vid installationen, och wheel-filen kan helt enkelt packas upp i katalogen ``site-packages``. Det gör installationen snabbare och enklare för slutanvändarna.',
214744590:'Ett rent Python-paket behöver vanligtvis bara en ”generisk” wheel-fil. Ett paket med kompilerade binärtillägg behöver en wheel-fil för varje kombination av Python-tolk, operativsystem och processorarkitektur som stöds. Om ingen lämplig wheel-fil finns använder verktyg som :ref:`pip` i stället källdistributionen för installationen.',
214744591:'Ditt byggverktyg kan också ha ett eget gränssnitt för att skapa en wheel-fil.',
214744592:'Standardbeteendet för :ref:`build` är att skapa både en sdist och en wheel-fil från källkoden i den aktuella katalogen. Exemplen ovan är avsiktligt mer specifika.',
214744593:'Ladda upp till tjänsten för paketdistribution',
214744594:'Verktyget :ref:`twine` kan ladda upp byggartefakter till PyPI för distribution med ett kommando som detta:',
214744595:'Ditt byggverktyg kan också ha ett eget gränssnitt för uppladdning.',
214744596:'Hämta och installera',
214744597:'När paketet har publicerats kan slutanvändarna hämta och installera det i sin Python-miljö. Vanligtvis görs det med :ref:`pip` och ett kommando som detta:',
214744598:'Slutanvändare kan också använda andra verktyg som :ref:`pipenv`, :ref:`poetry` eller :ref:`pdm`.',
214744599:'Ordlista',
214744600:'Binär distribution',
214744601:'En särskild sorts :term:`byggd distribution <Built Distribution>` som innehåller kompilerade tilläggsmoduler.',
214744602:'Byggbakände',
214744603:'Ett bibliotek som tar ett :term:`källkodsträd <Project Source Tree>` och bygger en :term:`källdistribution <Source Distribution (or "sdist")>` eller en :term:`byggd distribution <Built Distribution>` från det. En :term:`frontend <Build Frontend>` delegerar bygget till bakänden. Alla bakändar erbjuder ett standardiserat gränssnitt.',
214744604:'Exempel på byggbakändar är :ref:`flit-core för Flit <flit>`, :ref:`hatchs hatchling <hatch>`, :ref:`maturin`, :ref:`meson-python`, :ref:`scikit-build-core` och :ref:`setuptools`.',
214744605:'Byggfrontend',
214744606:'Ett verktyg som användare kan köra och som tar godtyckliga källkodsträd eller :term:`källdistributioner <Source Distribution (or "sdist")>` och bygger källdistributioner eller :term:`wheel-filer <Wheel>` från dem. Själva bygget delegeras till respektive källkodsträds :term:`byggbakände <Build Backend>`.',
214744607:'Exempel på byggfrontends är :ref:`pip` och :ref:`build`.',
214744608:'Byggd distribution',
214744609:'Ett :term:`distributionsformat <Distribution Package>` som innehåller filer och metadata som bara behöver flyttas till rätt plats på målsystemet för att installeras. :term:`Wheel` är ett sådant format. En :term:`källdistribution <Source Distribution (or "sdist")>` är det däremot inte, eftersom den kräver ett byggsteg före installationen. Formatet innebär inte att Python-filer måste kompileras i förväg. :term:`Wheel` innehåller avsiktligt inte kompilerade Python-filer. Se :ref:`package-formats` för mer information.',
214744610:'Byggmetadata',
214744611:'Den konkreta form som :term:`Core Metadata` får när de ingår i ett installerat :term:`projekt <Project>` (filen ``METADATA``) eller ett :term:`distributionsarkiv <Distribution Archive>` (``PKG-INFO`` i en :term:`sdist <Source Distribution (or "sdist")>` och ``METADATA`` i en :term:`wheel-fil <Wheel>`).',
214744612:'Centrala metadata',
214744613:'Den :ref:`specifikation <core-metadata>` och den uppsättning :term:`fält för centrala metadata <Core Metadata Field>` som den definierar och som beskriver viktiga statiska egenskaper hos ett :term:`distributionspaket <Distribution Package>` eller ett :term:`installerat projekt <Installed Project>`.',
214744614:'Fält för centrala metadata',
214744615:'Ett enskilt nyckel–värdepar, eller en följd av sådana med samma namn för fält som kan användas flera gånger, som definieras i specifikationen för :term:`Core Metadata` och lagras i :term:`byggmetadata <Built Metadata>`. Det skiljer sig från en :term:`metadatanyckel i pyproject <Pyproject Metadata Key>`.',
214744616:'Distributionsarkiv',
214744617:'Den fysiska distributionsartefakten, alltså en fil på disken, för ett :term:`distributionspaket <Distribution Package>`.',
214744618:'Distributionspaket',
214744619:'En versionsmärkt arkivfil som innehåller Python-:term:`paket <Import Package>`, :term:`moduler <Module>` och andra resursfiler som används för att distribuera en :term:`utgåva <Release>`. Arkivfilen är det som slutanvändaren hämtar från internet och installerar.',
214744620:'Ett distributionspaket kallas oftast bara ”paket” eller ”distribution”, men guiden kan använda den fullständiga termen när större tydlighet behövs för att undvika förväxling med ett :term:`importpaket <Import Package>` (som också ofta kallas ”paket”) eller en annan sorts distribution, till exempel en Linux-distribution eller distributionen av Python-språket, som ofta bara kallas ”distribution”. Se :ref:`distribution-package-vs-import-package` för en genomgång av skillnaderna.',
214744621:'Egg',
214744622:'Ett format för :term:`byggda distributioner <Built Distribution>` som introducerades av :ref:`setuptools` och har ersatts av :term:`wheel-formatet <Wheel>`. Se :ref:`egg-format` för detaljer.',
214744623:'Tilläggsmodul',
214744624:'En :term:`modul <Module>` som skrivits på Python-implementationens lågnivåspråk, C/C++ för Python eller Java för Jython. Den finns vanligtvis i en enda förkompilerad fil som kan läsas in dynamiskt, till exempel en delad objektfil (.so) för Python-tillägg på Unix, en DLL (med filändelsen .pyd) för Python-tillägg på Windows eller en Java-klassfil för Jython-tillägg.',
214744625:'Importpaket',
214744626:'En Python-modul som kan innehålla andra moduler eller rekursivt andra paket.',
214744627:'Ett importpaket kallas oftast bara ”paket”, men guiden använder den fullständiga termen när större tydlighet behövs för att undvika förväxling med ett :term:`distributionspaket <Distribution Package>`, som också ofta kallas ”paket”. Se :ref:`distribution-package-vs-import-package` för en genomgång av skillnaderna.',
214744628:'Installerat projekt',
214744629:'Ett :term:`projekt <Project>` som installerats för användning med en Python-tolk eller en :term:`virtuell miljö <Virtual Environment>`, enligt specifikationen :ref:`recording-installed-packages`.',
214744630:'Känd fungerande uppsättning (KGS)',
214744631:'En uppsättning distributioner i angivna versioner som är kompatibla med varandra. Vanligtvis körs en testsvit där alla tester måste passera innan en viss uppsättning paket förklaras fungera tillsammans. Termen används ofta av ramverk och verktygssatser som består av flera enskilda distributioner.',
214744632:'Licensklassificerare',
214744633:'En Trove-klassificerare i PyPI, beskriven i :ref:`core-metadata-classifier` i specifikationen för :term:`Core Metadata`, som börjar med ``License ::``.',
214744634:'Licensuttryck',
214744635:'SPDX-uttryck',
214744636:'En sträng med giltig syntax för SPDX-licensuttryck som innehåller en eller flera SPDX-:term:`licensidentifierare <License Identifier>`. Den beskriver licenserna för ett :term:`distributionsarkiv <Distribution Archive>` och hur de förhåller sig till varandra. Exempel är ``GPL-3.0-or-later`` och ``MIT AND (Apache-2.0 OR BSD-2-Clause)``.',
214744637:'Licensidentifierare',
214744638:'SPDX-identifierare',
214744639:'En giltig kortform av en SPDX-licensidentifierare, ursprungligen angiven i :pep:`639`. Detta omfattar alla giltiga SPDX-identifierare och de egna strängarna ``LicenseRef-[idstring]`` som följer SPDX-specifikationen. Exempel är ``MIT``, ``GPL-3.0-only`` och ``LicenseRef-My-Custom-License``.',
214744640:'Modul',
214744641:'Den grundläggande enheten för återanvändning av kod i Python, i någon av två former, :term:`ren modul <Pure Module>` eller :term:`tilläggsmodul <Extension Module>`.',
214744642:'Paketindex',
214744643:'Ett förråd med ett webbgränssnitt som automatiserar upptäckt och användning av :term:`paket <Distribution Package>`.',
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
