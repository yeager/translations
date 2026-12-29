from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-lock-markers-review-20261229';out.mkdir(exist_ok=True)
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
214746835:"Specialfall (se nedan)",
214746836:"``toml`` (publiceringsverktyg BÖR tillåta användning av det här fältet)",
214746837:"``extras``",
214746838:"Används för att ange valfria offentliga beroenden i låsfiler. Användning är ett fel utom när fältet definieras av sammanhanget som tolkar angivelsen.",
214746839:"Mängd av strängar",
214746840:"``{\"toml\"}`` (publiceringsverktyg BÖR INTE tillåta det här fältet och indexservrar BÖR INTE godta uppladdningar med sådana miljömarkörer)",
214746841:"``dependency_groups``",
214746842:"Används för att ange valfria interna projektberoenden i låsfiler. Användning är ett fel utom när fältet definieras av sammanhanget som tolkar angivelsen.",
214746843:"``{\"test\"}`` (publiceringsverktyg BÖR INTE tillåta det här fältet och indexservrar BÖR INTE godta uppladdningar med sådana miljömarkörer)",
214746844:"För bakåtkompatibilitet med äldre låsnings- och installationsverktyg är fälten ``extras`` och ``dependency_groups`` för närvarande endast giltiga i fälten ``packages.marker`` i :ref:`lås-filer <lock-file-spec>`. Vid dessa jämförelser avser mängderna ``extras`` och ``dependency_groups`` som används vid markörutvärderingen de funktioner och beroendegrupper som *för närvarande har valts* vid installation från låsfilen. De avser inte hela uppsättningen definierade funktioner och beroendegrupper som anges i motsvarande fält på låsfilens översta nivå. Gränssnittet för att välja vilka funktioner och beroendegrupper som ska installeras beror på verktyget. Publiceringsverktyg BÖR rapportera ett fel om projekt försöker hänvisa till fälten ``extras`` eller ``dependency_groups`` i publicerade beroendeangivelser, och indexservrar BÖR INTE godta uppladdningar som hänvisar till dessa fält. Utanför behandlingen av låsfiler BEHÖVER miljöer för markörutvärdering INTE definiera dessa fält.",
214746845:"Fältet ``extra`` är också speciellt eftersom det förväntas fungera som en mängd, men det föregår införandet av ``Set of strings`` som definierad typ för markörfält. Det stöder bara en operation, ``extra == \"name\"``, som liknar ``\"name\" in extras``. ``extra != \"name\"`` BÖR INTE längre användas och FÅR avvisas eller utvärderas till false. När beroendemarkörer utvärderas är mängden namn som används vid dessa jämförelser hela uppsättningen begärda extra funktioner för *just det paketet*, oavsett om de begärts direkt i en beroendeangivelse på översta nivån eller indirekt i en transitiv beroendeangivelse. Andra jämförelseoperationer på ``extra`` är odefinierade och publiceringsverktyg BÖR rapportera ett fel. Indexservrar FÅR avvisa uppladdningar med sådana miljömarkörer, medan låsnings- och installationsverktyg BÖR utvärdera dem till False.",
214746846:"Miljömarkörer som använder det här fältet BÖR godtas av både publiceringsverktyg och indexservrar. Miljöer som utvärderar markörer för projektberoenden behöver vanligtvis hantera jämförelser av fältet ``extra``. Vid annan utvärdering av miljömarkörer behövs det i regel inte. Den äldre jämförelsesyntaxen för ``extra`` är INTE tillåten i låsfilers fält ``packages.marker``, och installationsverktyg BÖR avvisa låsfiler med sådana jämförelser som ogiltiga.",
214746847:"Markörvariabeln ``implementation_version`` härleds från :py:data:`sys.implementation.version <sys.implementation>`:",
214746848:"Fullständig grammatik",
214746849:"Den fullständiga parsley-grammatiken::",
214746850:"Ett testprogram, om grammatiken finns i en sträng ``grammar``:",
214746851:"November 2015: Specifikationen godkändes genom :pep:`508`.",
214746852:"Juli 2019: Definitionen av ``python_version`` `ändrades <python-version-change_>`_ från ``platform.python_version()[:3]`` till ``\".\".join(platform.python_version_tuple()[:2])`` för att hantera eventuella framtida Python-versioner med tvåsiffriga huvud- och underversioner, t.ex. 3.10. [#future_versions]_",
214746853:"Mars 2022: Normalisering av namn på extra funktioner vid publicering standardiserades för kärnmetadata 2.3 och senare genom :pep:`685`",
214746854:"Juni 2024: Definitionen av ``version_many`` ändrades så att avslutande kommatecken tillåts, i enlighet med beteendet i Python-implementationen som använts sedan slutet av 2022.",
214746855:"April 2025: Markörfälten ``extras`` och ``dependency_groups`` lades till för :ref:`lock-file-spec` enligt godkännandet i :pep:`751`.",
214746856:"Augusti 2025: Det föreslagna reguljära uttrycket för namnvalidering rättades så att det motsvarar fältspecifikationen. (det avslutades tidigare med ``$`` i stället för ``\\Z``, vilket felaktigt tillät avslutande radbrytningar)",
214746857:"December 2025: Säkerställ att ``===`` står före ``==`` i grammatiken så att jämförelser med godtycklig likhet kan tolkas.",
214746858:"Januari 2026: Definitionen av jämförelseoperationer för miljömarkörer ändrades så att versionsjämförelser begränsas till fält där de är meningsfulla. Namnbegränsningarna för extra funktioner förtydligades, ordningsjämförelser för strängar justerades och det blev valfritt att övergå från versionsjämförelser till strängjämförelser när versionstolkningen misslyckas. Rekommendationerna skiljer nu också mellan publicerings- och installationsverktyg. Därmed anpassades den formella specifikationen till verktygens faktiska beteende. [#marker_comparison_logic]_",
214746859:"Januari 2026: Rättade föråldrade referenser till andra dokument som av misstag behållits från :pep:`508`",
214746860:"Juli 2026: Förtydliga att ``extra != \"name\"`` saknar fullständigt stöd (https://discuss.python.org/t/ban-negative-extras-for-extras-marker/108022/24)",
214746861:"pip, det rekommenderade installationsprogrammet för Python-paket (http://pip.readthedocs.org/en/stable/)",
214746863:"Framtida Python-versioner kan medföra problem för definitionen av miljömarkörvariabeln ``python_version`` (https://github.com/python/peps/issues/560)",
214746864:"Lösning av skillnader mellan verktygens faktiska beteende och de formella definitionerna av jämförelser av miljömarkörfält (https://discuss.python.org/t/spec-change-bugfix-dependency-specifiers-simplification-pep-508/105203)",
214746865:"Registrering av installerade distributioners ursprungliga direkta URL",
214746866:"Det här dokumentet specificerar filen :file:`direct_url.json` i katalogen ``*.dist-info`` för en installerad distribution för att registrera dess ursprungliga direkta URL. Den allmänna strukturen och användningen av katalogerna ``*.dist-info`` beskrivs i :ref:`recording-installed-packages`.",
214746867:"Installationsprogram MÅSTE skapa filen :file:`direct_url.json` i katalogen :file:`*.dist-info` när de installerar en distribution från ett krav som anger en direkt URL-referens, inklusive en VCS-URL.",
214746868:"Filen FÅR INTE skapas när en distribution installeras från en annan typ av krav, alltså namn plus versionsangivelse.",
214746869:"Den här JSON-filen MÅSTE vara en UTF-8-kodad serialisering av :doc:`direct-url-data-structure` som följer :rfc:`8259`.",
214746870:"När den begärda URL:en använder schemat file:// och pekar på en lokal katalog som råkar innehålla en utcheckning från ett versionshanteringssystem FÅR installationsprogram inte försöka härleda någon information om versionshanteringen. De FÅR därför INTE skriva ut sådan information, till exempel ``vcs_info``, i :file:`direct_url.json`.",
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
