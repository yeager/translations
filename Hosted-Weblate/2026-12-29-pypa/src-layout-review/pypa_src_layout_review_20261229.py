from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-src-layout-review-20261229';out.mkdir(exist_ok=True)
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
214744497:'Med src-strukturen måste projektet installeras för att koden ska kunna köras. Det krävs inte med den platta strukturen.',
214744498:'Det innebär att src-strukturen medför ett extra steg i projektets utvecklingsflöde. Vanligtvis används en :doc:`redigerbar installation <setuptools:userguide/development_mode>` för utveckling och en vanlig installation för testning.',
214744499:'Src-strukturen hjälper till att förhindra att man av misstag använder den kopia av koden som är under utveckling.',
214744500:'Det är relevant eftersom Python-tolken lägger den aktuella arbetskatalogen först på importsökvägen. Om ett importpaket i arbetskatalogen har samma namn som ett installerat importpaket används alltså varianten från arbetskatalogen. Det kan leda till svårupptäckta fel i konfigurationen av projektets paketeringsverktyg, så att filer inte kommer med i en distribution.',
214744501:'Src-strukturen hjälper till att undvika detta genom att hålla importpaketen i en annan katalog än projektets rotkatalog. Då används den installerade kopian.',
214744502:'Src-strukturen bidrar till att säkerställa att en :doc:`redigerbar installation <setuptools:userguide/development_mode>` bara kan importera filer som är avsedda att kunna importeras.',
214744503:'Detta är särskilt relevant när den redigerbara installationen använder en `sökvägskonfigurationsfil <https://docs.python.org/3/library/site.html#index-2>`_ som lägger till katalogen på importsökvägen.',
214744504:'Med den platta strukturen skulle även projektets övriga filer, till exempel ``README.md`` och ``tox.ini``, samt konfigurationsfiler för paketering och verktyg, som ``setup.py`` och ``noxfile.py``, läggas på importsökvägen. Då skulle vissa importer fungera vid redigerbara installationer men inte vid vanliga installationer.',
214744505:'Köra ett kommandoradsgränssnitt från källkoden med src-struktur',
214744506:'På grund av den första egenskapen hos src-strukturen som nämndes ovan går det inte att köra ett kommandoradsgränssnitt direkt från :term:`källkodsträdet <Project Source Tree>`. För testning måste paketet installeras i :doc:`utvecklingsläge <setuptools:userguide/development_mode>`. Eftersom det kan vara opraktiskt i vissa situationer kan en lösning vara att lägga paketets katalog först i Pythons :py:data:`sys.path` när programmet anropas via filen :file:`__main__.py`:',
214744508:'Den här diskussionen behandlar alla aspekter av versionshantering för Python-paket.',
214744510:'Olika Python-projekt kan använda olika versionsscheman efter sina behov. För att vara kompatibla med verktyg som :ref:`pip` måste alla dock följa ett flexibelt format för versionsidentifierare. Den auktoritativa referensen är :ref:`specifikationen för versionsangivelser <version-specifiers>`. Här är några exempel på versionsnummer [#version-examples]_:',
214744511:'En enkel version (slutlig utgåva) ``1.2.0``',
214744512:'En utvecklingsutgåva ``1.2.0.dev1``',
214744513:'En alfautgåva ``1.2.0a1``',
214744514:'En betautgåva ``1.2.0b1``',
214744515:'En utgåvekandidat ``1.2.0rc1``',
214744516:'En efterutgåva ``1.2.0.post1``',
214744517:'En efterutgåva av en alfautgåva (möjligt men avråds) ``1.2.0a1.post1``',
214744518:'En enkel version med bara två delar ``23.12``',
214744519:'En enkel version med bara en del ``42``',
214744520:'En version med en epok (avråds) ``1!1.0``',
214744521:'Projekt kan använda en cykel med förhandsutgåvor för att låta användarna testa före den slutliga utgåvan. Stegen är i ordning alfautgåvor, betautgåvor, utgåvekandidater och slutlig utgåva. Pip och andra moderna installationsverktyg för Python-paket ignorerar normalt förhandsutgåvor när de väljer vilka versioner av beroenden som ska installeras, såvida de inte uttryckligen efterfrågas, till exempel med ``pip install pkg==1.1a3`` eller ``pip install --pre pkg``.',
214744522:'Syftet med utvecklingsutgåvor är att stödja utgåvor tidigt i en utvecklingscykel, till exempel ett nattligt bygge eller ett bygge från den senaste källkoden i en Linux-distribution.',
214744523:'Efterutgåvor används för att rätta mindre fel i en slutlig utgåva som inte påverkar den distribuerade programvaran, till exempel fel i versionsinformationen. De bör inte användas för programfel som ska rättas i en ny slutlig utgåva, exempelvis genom att öka den tredje delen vid semantisk versionering.',
214744524:'Epoker var slutligen tänkta att korrigera sorteringsordningen när versionsschemat ändras. Om ett projekt till exempel använde kalenderversionering med versioner som ``23.12`` och övergick till semantisk versionering med versioner som ``1.0``, skulle jämförelsen mellan ``1.0`` och ``23.12`` ge fel ordning. De nya versionsnumren skulle då få en uttrycklig epok, som i ``1!1.0``, för att räknas som nyare än de gamla. Detta avråds dock och det är bättre att använda ett högre versionsnummer som knappast förvirrar användarna, till exempel ``100.0``.',
214744526:'Ett versionsschema är ett formaliserat sätt att tolka delarna i ett versionsnummer och avgöra vilket versionsnummer nästa paketutgåva ska ha. Två versionsscheman används ofta för Python-paket, semantisk versionering och kalenderversionering.',
214744527:'Det är projektets underhållare som avgör vilket versionsnummer som ska väljas. Versionshöjningarna speglar därmed underhållarens syn. Den kan skilja sig från slutanvändarnas uppfattning om vad det formaliserade versionsschemat lovar dem.',
214744528:'Det finns kända undantag när nästa versionsnummer väljs. Underhållarna kan medvetet frångå antagandet att den sista versionsdelen bara innehåller bakåtkompatibla ändringar. Ett sådant fall är när en säkerhetssårbarhet måste åtgärdas. Säkerhetsutgåvor kommer ofta som korrigeringsversioner men innehåller med nödvändighet inkompatibla ändringar.',
214744530:'Idén med *semantisk versionering* (eller SemVer) är att använda versionsnummer i tre delar, *major.minor.patch*, där projektets upphovsperson ökar',
214744531:'*major* när API:t ändras på ett inkompatibelt sätt,',
214744532:'*minor* när funktioner läggs till på ett bakåtkompatibelt sätt och',
214744533:'*patch* vid bakåtkompatibla felrättningar.',
214744534:'De flesta Python-projekt använder ett schema som liknar semantisk versionering. De flesta projekt, särskilt större, följer dock inte semantisk versionering strikt, eftersom många ändringar tekniskt sett bryter kompatibiliteten men bara påverkar en liten del av användarna. Sådana projekt brukar höja huvudnumret när inkompatibiliteten är stor eller för att signalera en förändring i projektet, snarare än vid varje liten inkompatibilitet [#semver-strictness]_. Omvänt används en höjning av huvudnumret ibland för att signalera betydande men bakåtkompatibla nya funktioner.',
214744535:'För de projekt som använder strikt semantisk versionering gör detta att användarna kan använda :ref:`versionsangivelser för kompatibla utgåvor <version-specifiers-compatible-release>` med operatorn ``~=``. Exempelvis motsvarar ``name ~= X.Y`` ungefär ``name >= X.Y, == X.*``: det kräver minst utgåva X.Y och tillåter senare utgåvor med högre Y så länge X är oförändrat. På samma sätt motsvarar ``name ~= X.Y.Z`` ungefär ``name >= X.Y.Z, == X.Y.*``: det kräver minst X.Y.Z och tillåter en senare utgåva med samma X och Y men högre Z.',
214744536:'Python-projekt som använder semantisk versionering bör följa punkterna 1–8 i `specifikationen för Semantic Versioning 2.0.0 <semver_>`_.',
214744537:'Den populära dokumentationsgeneratorn :doc:`Sphinx <sphinx:index>` är ett exempel på ett projekt som använder strikt semantisk versionering (:doc:`Sphinxs versionspolicy <sphinx:internals/release-process>`). Det välkända vetenskapliga beräkningspaketet :doc:`NumPy <numpy:index>` använder uttryckligen ”lös” semantisk versionering, där utgåvor som höjer den mindre versionsdelen kan innehålla bakåtinkompatibla API-ändringar (:doc:`NumPys versionspolicy <numpy:dev/depending_on_numpy>`).',
214744539:'Semantisk versionering passar inte alla projekt, till exempel projekt med regelbundna tidsbaserade utgåvor och en utfasningsprocess som ger varningar under flera utgåvor innan en funktion tas bort.',
214744540:'En viktig fördel med datumbaserad versionering, eller `kalenderversionering <calver_>`_ (CalVer), är att man lätt kan avgöra hur gammal den grundläggande uppsättningen funktioner i en utgåva är enbart utifrån versionsnumret.',
}
wanted=set(translations)
current=units('state:empty')
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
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
