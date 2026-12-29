from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-dependency-concepts-review-20261229';out.mkdir(exist_ok=True)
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
214746729:"Vi går först kort igenom grammatiken och fördjupar oss sedan i innebörden av varje avsnitt.",
214746730:"En distributionsspecifikation skrivs i ASCII-text. Vi använder en parsley-grammatik [#parsley]_ för att ge en exakt grammatik. Specifikationen förväntas ingå i ett större system som erbjuder inramning genom exempelvis kommentarer, stöd för flera rader via radfortsättning eller andra liknande funktioner.",
214746731:"Den fullständiga grammatiken, inklusive annoteringar för att bygga ett användbart syntaxträd, finns sist i dokumentet.",
214746732:"Versioner får anges enligt reglerna i :ref:`specifikationen för versionsangivelser <version-specifiers>`. (Observera att URI definieras i :rfc:`std-66 <3986>`)::",
214746733:"Miljömarkörer gör att en specifikation bara får verkan i vissa miljöer::",
214746734:"Valfria delar av en distribution kan anges med fältet extras::",
214746735:"Det ger oss en regel för namnbaserade krav::",
214746736:"Och en regel för specifikationer med direkta referenser::",
214746737:"Det leder till den enhetliga regeln som kan ange ett beroende.::",
214746738:"Blanktecken",
214746739:"Blanktecken som inte bryter raden är för det mesta valfria och saknar semantisk betydelse. Undantagen är när slutet på ett URL-krav ska identifieras och inuti användarangivna konstanter i miljömarkörer.",
214746740:"Namn",
214746741:"Distributionsnamn definieras i :ref:`kärnmetadata <core-metadata-name>`. Namn fungerar som primära identifierare för distributioner. De finns i alla beroendespecifikationer och räcker på egen hand som specifikation.",
214746742:"Giltiga distributionsnamn definieras i :ref:`specifikationen för namnformat <name-format>`.",
214746743:"Extras",
214746744:"En extra funktion är en valfri del av en distribution. Distributioner får ange så många extra funktioner de vill, och varje sådan funktion medför att distributionens ytterligare beroenden anges **när** funktionen används i en beroendespecifikation. Till exempel::",
214746745:"Extra funktioner förenar de beroenden de anger med beroendena för distributionen de hör till. Exemplet ovan skulle innebära att requests och dess egna beroenden installeras, liksom alla beroenden som anges för requests extra funktion ”security”.",
214746746:"Om flera extra funktioner anges förenas alla deras beroenden.",
214746747:"Begränsningar för namn på extra funktioner definieras i :ref:`specifikationen för kärnmetadata <core-metadata-provides-extra>`. Publiceringsverktyg BÖR tillämpa dessa begränsningar i beroendeangivelser, medan låsnings- och installationsverktyg FÅR normalisera ogiltiga namn för att acceptera publicerade metadata som använder kärnmetadataversioner före 2.3.",
214746748:"Versioner",
214746749:"Se :ref:`specifikationen för versionsangivelser <version-specifiers>` för mer information om versionsnummer och versionsjämförelser. Versionsspecifikationer begränsar vilka versioner av en distribution som kan användas. De gäller bara distributioner som söks upp med namn. Distributioner som söks upp via en URL omfattas inte. Versionsjämförelser används också i miljömarkörer. De valfria parenteserna runt en version finns för kompatibilitet med :pep:`345`, men bör bara accepteras och inte skapas.",
214746750:"Miljömarkörer",
214746751:"Miljömarkörer gör det möjligt att i en beroendespecifikation ange en regel för när beroendet ska användas. Tänk till exempel på ett paket som behöver ``pywin32`` när det körs i Windows. Det kan uttryckas så här::",
214746752:"Ett marköruttryck utvärderas till antingen True eller False för en viss installationsmiljö. När det blir False bör beroendet ignoreras.",
214746753:"Markörspråket är inspirerat av Python och valdes för att det kan utvärderas säkert utan att köra godtycklig kod som skulle kunna bli en säkerhetsrisk.",
214746754:"Markörer definierades först i :pep:`345`, specificerades formellt i :pep:`508` och har därefter ändrats med tiden. Ändringar sedan :pep:`508` redovisas :ref:`sist i denna specifikation <dependency-specifier-history>`.",
214746755:"Typer av markörfält",
214746756:"Varje miljömarkörfält definieras som en av följande typer:",
214746757:"``String``: fältets innehåll behandlas alltid som en ogenomskinlig sträng.",
214746758:"``Set of strings``: fältets innehåll behandlas alltid som en mängd av ogenomskinliga strängar. Vid jämförelser MÅSTE den användarangivna konstanten ändå vara en enda sträng, eftersom mängdliteraler inte ingår i markörsyntaxen.",
214746759:"``Version``: fältets innehåll förväntas alltid vara en giltig :ref:`versionsangivelse <version-specifiers>`. Publiceringsverktyg BÖR rapportera ett fel om så inte är fallet, men installationsverktyg FÅR i stället behandla fältet som ett strängfält.",
214746760:"``Version | String``: fältets innehåll förväntas vara en giltig :ref:`versionsangivelse <version-specifiers>` på vissa plattformar men en ogenomskinlig sträng på andra. Skillnadens närmare innebörd beror på fältet, och huruvida verktygen faktiskt gör åtskillnaden beror på verktyget.",
214746761:"Jämförelser av markörer",
214746762:"Alla jämförelseuttryck för markörer förväntas jämföra ett namngivet markörfält med en given användarangiven konstant. Jämförelsens typ avgörs av jämförelseoperatorn och typen för det namngivna fältet enligt :ref:`tabellen nedan <environment-marker-fields>`. Verktyg FÅR rapportera ett fel om inget markörfält anges i en jämförelse, alltså om båda operanderna är konstanter.",
214746763:"Följande jämförelseoperationer definieras i grammatiken för marköruttryck:",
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
