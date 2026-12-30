from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-installed-projects-review-20261229';out.mkdir(exist_ok=True)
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
214747764:"En byggbakände BÖR rapportera ett fel om en nyckel anges i ``dynamic`` och bakänden inte stöder utökning av den nyckeln.",
214747765:"Godtycklig verktygskonfiguration: tabellen ``[tool]``",
214747767:"Det behövs en mekanism för att tilldela namn inom namnrymden ``tool.*`` så att olika projekt inte försöker använda samma undertabell och orsakar en konflikt. Regeln är att ett projekt får använda undertabellen ``tool.$NAME`` om och endast om det äger posten för ``$NAME`` i Cheeseshop/PyPI.",
214747768:"Maj 2016: Den första specifikationen för filen ``pyproject.toml``, med enbart en ``[build-system]``-tabell med nyckeln ``requires`` och en ``[tool]``-tabell, godkändes genom :pep:`518`.",
214747769:"November 2020: Specifikationen för tabellen ``[project]`` godkändes genom :pep:`621`.",
214747770:"December 2024: Nyckeln ``license`` omdefinierades, nyckeln ``license-files`` lades till och klassificerare av typen ``License::`` förklarades föråldrade genom :pep:`639`.",
214747771:"September 2025: Förtydligade att nyckeln ``license`` gäller alla distributionsfiler som skapas från filen :file:`pyproject.toml`.",
214747772:"Oktober 2025: Nycklarna ``import-names`` och ``import-namespaces`` lades till genom :pep:`794`.",
214747773:"Maj 2026: List- och tabellnycklar fick anges statiskt och samtidigt listas i ``dynamic``, där byggbakänder bara får lägga till poster sist, genom :pep:`808`.",
214747774:"Augusti 2026: Dokumenterade självrefererande extras som en funktion som stöds av många moderna pakethanterare för Python.",
214747775:"Registrering av installerade projekt",
214747776:"Det här dokumentet specificerar ett gemensamt format för att registrera information om :term:`Python-projekt <Project>` som installerats i en miljö. Ett gemensamt metadataformat gör det möjligt för verktyg att fråga efter, hantera eller avinstallera projekt oavsett hur de installerades.",
214747777:"Nästan all information är valfri. Det gör att verktyg utanför Pythons ekosystem, till exempel pakethanterare för Linux, kan integreras så långt som möjligt med Pythons verktyg. Även om ett installationsprogram exempelvis inte enkelt kan ange en lista över installerade filer i ett format för Pythons verktyg bör det fortfarande registrera det installerade projektets namn och version.",
214747778:"Varje projekt som installeras från en distribution måste utöver filerna installera en ``.dist-info``-katalog bredvid importerbara moduler och paket, vanligen i katalogen ``site-packages``.",
214747779:"Katalogen namnges som ``{name}-{version}.dist-info``, där fälten ``name`` och ``version`` motsvarar :ref:`kärnmetadata <core-metadata>`. Båda fälten måste normaliseras enligt :ref:`specifikationen för namnnormalisering <name-normalization>` och :ref:`specifikationen för versionsnormalisering <version-specifiers-normalization>`. Dessutom ersätts bindestreck (``-``) med understreck (``_``), så att katalogen ``.dist-info`` alltid har exakt ett bindestreck (``-``) i sitt grundnamn, som avskiljare mellan fälten ``name`` och ``version``.",
214747780:"Historiskt har verktyg ibland inte ersatt punkter eller normaliserat skiftläget i fältet ``name`` och ibland inte normaliserat fältet ``version``. Verktyg som läser ``.dist-info``-kataloger bör förvänta sig sådana onormaliserade fält och behandla dem som likvärdiga med de normaliserade motsvarigheterna. Nya verktyg som skriver ``.dist-info``-kataloger MÅSTE normalisera båda fälten ``name`` och ``version`` enligt reglerna ovan. Befintliga verktyg uppmuntras att börja normalisera dem.",
214747781:"Namnet på katalogen ``.dist-info`` formateras så att det entydigt representerar en distribution som en sökväg i filsystemet. Verktyg som visar ett distributionsnamn för användaren bör undvika det normaliserade namnet. De bör i stället visa det angivna namnet före upplösning till ett installerat paket, eller läsa motsvarande fält i Core Metadata, där värdena är oescapade och återger distributionen korrekt. Bibliotek bör tillhandahålla ett API så att sådana verktyg kan komma åt det onormaliserade namnet när de visar distributionsinformation.",
214747782:"Katalogen ``.dist-info`` kan innehålla följande filer, som beskrivs närmare nedan:",
214747783:"``METADATA``: innehåller projektets metadata",
214747784:"``RECORD``: registrerar listan över installerade filer.",
214747785:"``INSTALLER``: registrerar namnet på verktyget som installerade projektet.",
214747786:"``entry_points.txt``: se :ref:`entry-points` för detaljer",
214747787:"``direct_url.json``: se :ref:`direct-url` för detaljer",
214747788:"Filen ``METADATA`` är obligatorisk. Övriga filer får utelämnas efter installationsverktygets bedömning. Ytterligare installationsspecifika filer kan förekomma.",
214747789:"Katalogen :file:`.dist-info/` kan innehålla följande kataloger, som beskrivs närmare nedan:",
214747790:":file:`licenses/`: innehåller licensfiler.",
214747791:":file:`sboms/`: innehåller filer med programvaruförteckningar (SBOM).",
214747792:"Specifikationen :ref:`binary-distribution-format` beskriver ytterligare filer som kan förekomma i katalogen ``.dist-info`` för en :term:`Wheel`. Sådana filer får kopieras till katalogen ``.dist-info`` för ett installerat projekt.",
214747793:"Tidigare versioner av specifikationen angav också en fil med namnet ``REQUESTED``. Filen betraktas nu som ett verktygsspecifikt tillägg men kan standardiseras igen i framtiden. Se `PEP 376 <https://www.python.org/dev/peps/pep-0376/#requested>`_ för dess ursprungliga betydelse.",
214747794:"Filen METADATA",
214747795:"Filen ``METADATA`` innehåller metadata enligt specifikationen :ref:`core-metadata`, version 1.1 eller senare.",
214747796:"Filen ``METADATA`` är obligatorisk. Om den inte kan skapas eller om obligatoriska kärnmetadata saknas måste installationsprogram rapportera ett fel och avbryta installationen av projektet.",
214747797:"Filen RECORD",
214747798:"Filen ``RECORD`` innehåller listan över installerade filer. Den är en CSV-fil med en post, alltså en rad, per installerad fil.",
214747799:"CSV-dialekten måste kunna läsas med standardinställningarna för ``reader`` i Pythons modul ``csv``:",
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
