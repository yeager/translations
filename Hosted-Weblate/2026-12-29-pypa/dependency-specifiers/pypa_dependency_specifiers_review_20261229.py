from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-dependency-specifiers-review-20261229';out.mkdir(exist_ok=True)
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
214746694:"Verktyg BÖR i första hand visa det ursprungliga, icke-normaliserade namnet för användare. Om dubbletter upptäcks efter normalisering BÖR verktygen rapportera ett fel.",
214746695:"Kravlistor, alltså värdena i ``[dependency-groups]``, får innehålla strängar, tabeller (``dict`` i Python) eller en blandning av strängar och tabeller. Strängar måste vara giltiga :ref:`beroendeangivelser <dependency-specifiers>` och tabeller måste vara giltiga gruppinkluderingar.",
214746696:"Inkludering av beroendegrupp",
214746697:"En inkludering av en beroendegrupp inkluderar en annan beroendegrupp i den aktuella gruppen.",
214746698:"En inkludering är en tabell med exakt en nyckel, ``\"include-group\"``, vars värde är en sträng med namnet på en annan beroendegrupp.",
214746699:"Inkluderingar definieras som exakt likvärdiga med innehållet i den namngivna beroendegruppen, infogat i den aktuella gruppen där inkluderingen står. Om exempelvis ``foo = [\"a\", \"b\"]`` är en grupp och ``bar = [\"c\", {include-group = \"foo\"}, \"d\"]`` är en annan, bör ``bar`` bli ``[\"c\", \"a\", \"b\", \"d\"]`` när inkluderingarna expanderas.",
214746700:"Inkluderingar av beroendegrupper kan ange samma paket flera gånger. Verktyg BÖR INTE ta bort dubbletter eller på annat sätt ändra innehållet i listan som inkluderingen ger. Betrakta till exempel följande tabell:",
214746701:"Det upplösta värdet för ``all`` BÖR vara ``[\"foo\", \"foo\", \"foo>1.0\", \"foo<1.0\"]``. Verktyg bör hantera en sådan lista precis som andra fall där de ombeds behandla samma krav flera gånger med olika versionsbegränsningar.",
214746702:"Inkluderingar av beroendegrupper får inkludera grupper som själva innehåller inkluderingar. Då bör även dessa expanderas. Inkluderingar av beroendegrupper FÅR INTE bilda cykler, och verktyg BÖR rapportera ett fel om de upptäcker en cykel.",
214746703:"Paketbygge",
214746704:"Byggbakändar FÅR INTE inkludera data från beroendegrupper som paketmetadata i byggda distributioner. Det innebär att filerna ``PKG-INFO`` i källkodsdistributioner och ``METADATA`` i wheel-filer inte bör innehålla fält med beroendegrupper som kan refereras till.",
214746705:"Det är däremot giltigt att använda beroendegrupper vid beräkning av dynamiska metadata, och filer med namnet ``pyproject.toml`` som ingår i källkodsdistributioner kommer fortfarande att innehålla ``[dependency-groups]``. Tabellens innehåll ingår dock inte i gränssnitten för ett byggt paket.",
214746706:"Installation av beroendegrupper och extras",
214746707:"Det finns ingen syntax eller något gränssnitt som definieras av specifikationen för att installera eller hänvisa till beroendegrupper. Verktygen förväntas tillhandahålla särskilda gränssnitt för detta.",
214746708:"Verktyg FÅR erbjuda samma eller liknande gränssnitt för beroendegrupper som för hantering av extras. Verktygsutvecklare bör känna till att specifikationen inte förbjuder en extra funktion med samma namn som en beroendegrupp. Användare avråds däremot från att skapa beroendegrupper med namn som matchar extras, och verktyg FÅR behandla sådana namnlikheter som fel.",
214746709:"Validering och kompatibilitet",
214746710:"Verktyg som stöder beroendegrupper kan vilja validera data innan de används. Vid sådan validering bör utvecklare beakta att specifikationen kan utökas i framtiden, så att verktygen inte rapporterar fel eller varningar i onödan.",
214746711:"Verktyg BÖR rapportera fel när de utvärderar eller behandlar okända data i beroendegrupper.",
214746712:"Verktyg BÖR INTE validera innehållet i *alla* beroendegrupper i förväg om de inte behöver göra det.",
214746713:"Det innebär att de flesta verktyg med följande data bör tillåta att gruppen ``foo`` används och bara rapportera fel om gruppen ``bar`` används:",
214746714:"Det finns flera kända fall där verktyg har goda skäl att vara striktare. Linterverktyg och validerare är exempel, eftersom deras syfte är att validera innehållet i alla beroendegrupper.",
214746715:"Referensimplementation",
214746716:"Följande referensimplementation skriver innehållet i en beroendegrupp till standardutmatningen med radbrytningar som avskiljare. Utdata är därför giltiga ``requirements.txt``-data.",
214746717:"Oktober 2024: Specifikationen godkändes genom :pep:`735`.",
214746718:"Beroendeangivelser",
214746719:"Det här dokumentet definierar formatet för att ange beroenden till andra projekt. Språket är ett kompakt, radbaserat format som anpassats från formatet som ursprungligen användes i ``pip``-kravfiler.",
214746720:"Ett beroende gör det möjligt för verktyg som pip [#pip]_ att hitta rätt paket att installera. Ibland räcker det att ange ett namn, ibland behövs en exakt hänvisning till en viss fil. Beroenden kan också vara relevanta bara på en viss plattform eller begränsade till vissa versioner. Språket gör det möjligt att beskriva alla dessa fall.",
214746721:"Hur strikta eller tillåtande verktyg bör vara när de behandlar beroendeangivelser beror i hög grad på verktygets roll i det större ekosystemet:",
214746722:"publiceringsverktyg och indexservrar BÖR vara strikta när de behandlar nya utgåvor, för att uppmuntra alltmer konsekventa publicerade angivelser",
214746723:"låsnings- och installationsverktyg FÅR vara tillåtande när de behandlar äldre paket, som kan innehålla beroendeangivelser som det finns fog för att betrakta som meningslösa",
214746724:"Alla språkets funktioner visade med en namnbaserad sökning::",
214746725:"En minimal URL-baserad sökning::",
214746726:"Begrepp",
214746727:"En beroendespecifikation anger alltid ett distributionsnamn. Den kan innehålla extras, som utökar den namngivna distributionens beroenden för att aktivera valfria funktioner. Den installerade versionen kan styras med versionsgränser eller genom att ange webbadressen till en viss artefakt som ska installeras. Beroendet kan slutligen göras villkorligt med hjälp av miljömarkörer.",
214746728:"Grammatik",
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
