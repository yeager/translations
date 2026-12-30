from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'noark-procurement-review-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
s.mount('https://',HTTPAdapter(max_retries=Retry(total=8,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
def units(query=None):
 found={}
 url='https://hosted.weblate.org/api/translations/noark/noark5/sv/units/?page_size=100'
 while url:
  r=s.get(url,timeout=60);r.raise_for_status();j=r.json()
  found.update({u['id']:u for u in j['results'] if u['id'] in wanted})
  if set(wanted)<=found.keys():break
  url=j['next']
 assert set(wanted)<=found.keys()
 return found
translations={
238792148:"De obligatoriska kraven är obligatoriska för alla typer av system som ska godkännas enligt standarden. Vissa villkorligt obligatoriska krav gäller endast system med ärendearkiv. Andra kan vara obligatoriska för system som innehåller handlingar som ska bevaras i mer än tio år. I andra fall kan villkoret för ett sådant krav vara att ett visst frivilligt krav är uppfyllt.",
238792149:"De flesta krav som gäller ärendehantering, säkerhet och åtkomst, användaradministration med mera är frivilliga. Det betyder självklart inte att de är mindre viktiga och därför kan utelämnas. Hur de frivilliga kraven uppfylls kan i många fall vara avgörande för vilket system en verksamhet väljer. De som anskaffar eller utvecklar lösningar måste ta ställning till vilka frivilliga krav de behöver uppfylla.",
238792150:"Före anskaffning av ett Noark 5-system måste en kravspecifikation tas fram. Noark 5 specificerar inte ett fullständigt system, och det är därför inte meningsfullt att begära att alla obligatoriska krav ska uppfyllas.",
238792151:'<ulink url="https://www.arkivverket.no/forvaltning-og-utvikling/noark-standarden/godkjenningsordning-noark">https://www.arkivverket.no/forvaltning-og-utvikling/noark-standarden/godkjenningsordning-noark</ulink>',
238792152:'Det finns inte heller något direkt samband mellan standardens obligatoriska krav och arkivregelverkets krav på godkända system. Förfarandet för godkännande och vad ett godkännande innebär beskrivs närmare på Arkivverkets webbplats.<placeholder type="footnote" id="0"/>',
238792153:"Anskaffning och utveckling av en Noark-lösning",
238792154:"Anskaffning eller utveckling av en lösning som ska uppfylla kraven för godkännande enligt Noark-standarden måste utgå från användarnas behov. Noark 5 definierar inte ett komplett system för ärendehantering och arkiv, så som Noark-4 gjorde. Verksamheten måste själv konkretisera kraven i Noark 5 genom de krav som den efter en behovsanalys finner att den behöver ställa på det nya systemet.",
238792155:"Olika processer behöver olika system som stöd i arbetet. Ärendearkivsystem är utformade för allmänna arbetsprocesser, men många processer behöver mer anpassat stöd. Många upplever att projekt passar dåligt i system anpassade för allmän ärendehantering. Vilket system som ska anskaffas eller utvecklas bör bero på vilka processer det ska stödja.",
238792156:"Det är viktigt att utgå från arbetsprocesserna, eftersom den dokumentation vi ska bevara skapas, tas emot och används som ett led i verksamhetens aktiviteter. Regler för att skapa och fånga in dokumentation och metadata bör byggas in i alla led av verksamheten där det finns krav på att aktiviteten ska kunna dokumenteras. Arkiv måste skapas och struktureras så att de återspeglar och stöder processerna. Dokumentationen skapas och förvaltas som auktoritativa bevis på verksamhetens transaktioner. Långsiktig planering måste säkerställa att verksamhetskritisk dokumentation identifieras, skyddas särskilt och kan återskapas vid behov.",
238792157:"Förutsättningen är att en processanalys genomförs för att identifiera alla relevanta krav och behov i fråga om dokumentation. Vilken dokumentation ska fångas in, i vilket syfte och vilka krav ska ställas på bevarandet? Vilka krav på struktur och innehåll behöver vi ställa, och vilka metadata behövs för att säkerställa att dokumentationen går att hitta, använda och förstå över tid? Hur länge ska den bevaras och vad ska ske med den när verksamheten inte längre behöver den? Analysens resultat ligger till grund för alla delar av dokumentationsförvaltningen.",
238792158:"Noark 5 används som grund för att genomföra dessa dokumentationskrav i en systemlösning. Vissa krav blir obligatoriska, andra kan hjälpa till att specificera en lämplig lösning. Standarden kan bidra till att besvara vissa dokumentationskrav, medan andra måste specificeras av verksamheten själv.",
238792159:"Datamodellen i Noark 5",
238792160:'En <emphasis>arkivhandling</emphasis> består av innehåll, struktur, sammanhang och presentation. Innehållet finns i ett eller flera elektroniska eller fysiska dokument som återger dokumentets ”budskap”. Dokumenten ska bevaras på ett sätt som gör att framtida användare kan förstå både budskapet och det sammanhang som det ingår i.',
238792161:"En arkivkärna ska uppfylla grundläggande krav på arkivering. Det innebär följande.",
238792162:'Arkivhandlingar kommer in i arkivet, det vill säga arkiveras, genom <emphasis>dokumentinfångning</emphasis>.',
238792163:'Dokumenten ska organiseras i en <emphasis>arkivstruktur</emphasis> som visar sammanhanget mellan dem. Det innebär att dokumenten måste placeras på rätt plats i arkivet. När dokument arkiveras ska de frysas för all fortsatt redigering.',
238792164:'Dokumentinfångning innebär också att dokumenten tillförs <emphasis>metadata</emphasis>, det vill säga information om dokumentens innehåll, sammanhang och struktur. En viktig funktion hos metadata är att upprätthålla förtroendet för dokumentens autenticitet och trovärdighet över tid. Det får inte råda tvivel om att ett dokument är äkta och att det har skapats av den som uppges ha skapat det.',
238792165:'Datamodellerna i det här dokumentet är en visuell presentation av det som framgår av bilaga 2 <emphasis>Metadata grupperade efter objekt.</emphasis> Om den visuella presentationen av objekten och relationerna mellan dem i det här dokumentet står i konflikt med bilaga 2 ska bilaga 2 gälla som styrande.',
238792166:"Övergripande datamodell",
238792167:"Arkivstrukturen kan beskrivas som arkivets inre ordning. Strukturen är hierarkisk med flera nivåer från topp till botten. Som gemensam beteckning för dessa nivåer används begreppet arkivenhet.",
238792168:"I ett fysiskt arkiv avspeglas arkivstrukturen i hur pappersdokumenten sorteras och placeras i omslag, mappar, arkivlådor, skåp och så vidare. I ett elektroniskt arkiv kan dokumenten också visas som om de låg i mappar, och en hierarkisk arkivstruktur kan representeras av mappar som ligger inuti andra mappar på flera nivåer.",
238792169:'Modellerna i Noark 5 är <emphasis>begreppsmodeller</emphasis> som ska visa sambanden mellan olika metadata och mellan metadata och fysiska eller elektroniska dokument. De begreppsmodellerna i Noark 5 beskriver hur informationen i princip ska organiseras. De blir också utgångspunkt för att definiera datastrukturer vid elektronisk kommunikation, integration med andra system, migrering mellan system samt deponering och leverans till arkiv.',
}
wanted=set(translations);current=units()
translations={i:t for i,t in translations.items() if i in current and current[i]['state']==0 and not any(current[i]['target'])}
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
fresh=units()
for x in audit:
 u=fresh[x['id']]
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 time.sleep(.15)
time.sleep(2)
wanted={x['id'] for x in audit}
checked=units()
for x in audit:
 assert checked[x['id']]['target']==[x['after']],x['id']
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
