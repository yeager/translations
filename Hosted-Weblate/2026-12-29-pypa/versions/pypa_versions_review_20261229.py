from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-versions-review-20261229';out.mkdir(exist_ok=True)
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
214748121:"De kanoniska offentliga versionsidentifierarna MÅSTE följa följande schema::",
214748122:"Offentliga versionsidentifierare FÅR INTE innehålla inledande eller avslutande blanktecken.",
214748123:"Offentliga versionsidentifierare MÅSTE vara unika inom en given distribution.",
214748124:"Installationsverktyg BÖR ignorera offentliga versioner som inte följer detta schema men MÅSTE också inkludera de normaliseringar som anges nedan. Installationsverktyg FÅR varna användaren när de upptäcker versioner som inte följer schemat eller är tvetydiga.",
214748125:"Se även :ref:`version-specifiers-regex`, som tillhandahåller ett reguljärt uttryck för att kontrollera strikt överensstämmelse med det kanoniska formatet och ett mer tillåtande reguljärt uttryck som accepterar indata som kan behöva normaliseras i efterhand.",
214748126:"Offentliga versionsidentifierare delas upp i upp till fem segment:",
214748127:"Epoksegment: ``N!``",
214748128:"Utgåvesegment: ``N(.N)*``",
214748129:"Förutgåvesegment: ``{a|b|rc}N``",
214748130:"Efterutgåvesegment: ``.postN``",
214748131:"Utvecklingsutgåvesegment: ``.devN``",
214748132:"En given utgåva är en \"slutlig utgåva\", \"förutgåva\", \"efterutgåva\" eller \"utvecklingsutgåva\" enligt definitionerna i följande avsnitt.",
214748133:"Alla numeriska komponenter MÅSTE vara icke-negativa heltal som representeras av följder av ASCII-siffror.",
214748134:"Alla numeriska komponenter MÅSTE tolkas och ordnas efter sitt numeriska värde, inte som textsträngar.",
214748135:"Alla numeriska komponenter FÅR vara noll. Förutom vad som anges nedan för utgåvesegmentet har en numerisk komponent med värdet noll ingen särskild betydelse utöver att alltid vara det lägsta möjliga värdet i versionsordningen.",
214748136:"Schemat tillåter vissa svårlästa versionsidentifierare för att bättre rymma det stora antalet sätt att versionsnumrera som används i befintliga offentliga och privata Python-projekt.",
214748137:"Specifikationen avråder därför starkt nya projekt från vissa sätt att versionsnumrera som den tekniskt sett tillåter. De närmare detaljerna anges i respektive avsnitt.",
214748138:"Lokala versionsidentifierare MÅSTE följa följande schema::",
214748139:"De består av en vanlig offentlig versionsidentifierare enligt föregående avsnitt och en godtycklig \"lokal versionsetikett\" som skiljs från den offentliga identifieraren med ett plustecken. Lokala versionsetiketter har ingen tilldelad särskild betydelse, men vissa syntaktiska begränsningar gäller.",
214748140:"Lokala versionsidentifierare används för att beteckna korrigerade versioner av uppströmsprojekt som är helt API-kompatibla och, där det är tillämpligt, ABI-kompatibla. Exempelvis kan programutvecklare och systemintegratörer skapa dem genom att bakåtportera specifika felrättningar när en uppgradering till en ny uppströmsutgåva skulle störa programmet eller ett annat integrerat system, såsom en Linux-distribution, alltför mycket.",
214748141:"Den lokala versionsetiketten gör det möjligt att skilja uppströmsutgåvor från potentiellt ändrade ombyggen av nedströmsintegratörer. En lokal versionsidentifierare påverkar inte vilken typ av utgåva det är, men när den används för en källdistribution anger den att distributionen kanske inte innehåller exakt samma kod som motsvarande uppströmsutgåva.",
214748142:"För att lokala versionsidentifierare enkelt ska kunna ingå i filnamn och URL:er och för att undvika inkonsekvent formatering av hexadecimala hashvärden MÅSTE lokala versionsetiketter begränsas till följande tillåtna tecken:",
214748143:"ASCII-bokstäver (``[a-zA-Z]``)",
214748144:"ASCII-siffror (``[0-9]``)",
214748145:"punkter (``.``)",
214748146:"Lokala versionsetiketter MÅSTE börja och sluta med en ASCII-bokstav eller ASCII-siffra.",
214748147:"Vid jämförelse och sortering av lokala versioner betraktas varje segment separat. Segmenten skiljs åt med ``.``. Om ett segment enbart består av ASCII-siffror bör det betraktas som ett heltal vid jämförelsen. Om det innehåller ASCII-bokstäver jämförs det lexikografiskt utan hänsyn till skiftläge. Ett numeriskt segment räknas alltid som större än ett lexikografiskt segment. En lokal version med fler segment räknas också alltid som större än en med färre segment, förutsatt att den kortare versionens segment exakt motsvarar början av den längre versionens segment.",
214748148:"Ett \"uppströmsprojekt\" är ett projekt som definierar sina egna offentliga versioner. Ett \"nedströmsprojekt\" följer och återdistribuerar ett uppströmsprojekt och kan även bakåtportera säkerhets- och felrättningar från senare versioner av uppströmsprojektet.",
214748149:"Lokala versionsidentifierare BÖR INTE användas när uppströmsprojekt publiceras på en offentlig indexserver, men FÅR användas för att identifiera privata byggen som skapats direkt från projektets källkod. Nedströmsprojekt BÖR använda lokala versionsidentifierare när de släpper en version som är API-kompatibel med den uppströmsversion som den offentliga versionsidentifieraren anger men innehåller ytterligare ändringar, såsom felrättningar. Eftersom Python Package Index enbart är avsett att indexera och lagra uppströmsprojekt FÅR det INTE tillåta lokala versionsidentifierare.",
214748150:"Slutliga utgåvor",
214748151:"En versionsidentifierare som enbart består av ett utgåvesegment och eventuellt en epokidentifierare kallas en \"slutlig utgåva\".",
214748152:"Utgåvesegmentet består av ett eller flera icke-negativa heltal som skiljs åt med punkter::",
214748153:"Slutliga utgåvor inom ett projekt MÅSTE numreras i konsekvent stigande ordning, annars kan automatiserade verktyg inte uppgradera dem korrekt.",
214748154:"Vid jämförelse och sortering av utgåvesegment betraktas varje komponents numeriska värde i tur och ordning. När segment med olika antal komponenter jämförs fylls det kortare segmentet vid behov ut med nollor.",
214748155:"Även om schemat tillåter valfritt antal ytterligare komponenter efter den första används vanligen två komponenter (\"major.minor\") eller tre komponenter (\"major.minor.micro\").",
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
