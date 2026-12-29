from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-compressed-tags-review-20261229';out.mkdir(exist_ok=True)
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
214747308:"cp33-cp33m-linux_x86_64",
214747309:"cp33-abi3-linux_x86_64",
214747310:"cp3-abi3-linux_x86_64",
214747311:"cp33-none-linux_x86_64*",
214747312:"cp3-none-linux_x86_64*",
214747313:"py33-none-linux_x86_64*",
214747314:"py3-none-linux_x86_64*",
214747315:"cp33-none-any",
214747316:"cp3-none-any",
214747317:"py33-none-any",
214747318:"py3-none-any",
214747319:"py32-none-any",
214747320:"py31-none-any",
214747321:"py30-none-any",
214747322:"Byggda distributioner kan vara plattformsspecifika av andra skäl än C-tillägg, till exempel för att de innehåller en plattformsanpassad körbar fil som anropas som en underprocess.",
214747323:"Ibland finns flera byggda distributioner som stöds för en viss paketversion. En paketerare kan till exempel släppa ett paket med taggen ``cp33-abi3-linux_x86_64`` som innehåller ett valfritt C-tillägg och samma distribution med taggen ``py3-none-any`` som saknar tillägget. Ordningen i listan över taggar som stöds avgör vilket paket som väljs. Paketet med C-tillägget installeras i första hand eftersom dess tagg står först i listan.",
214747324:"Komprimerade tagguppsättningar",
214747325:"För att byggda distributioner som fungerar med flera tripplar av kompatibilitetstaggar ska kunna ha korta filnamn kan varje tagg i filnamnet i stället vara en sorterad samling taggar åtskilda med punkt ('.'). Exempelvis kan pip, ett paket i ren Python som skrivits för att köras med Python 2 och 3 från samma källkod, distribuera en byggd distribution med taggen ``py2.py3-none-any``. Den fullständiga listan över enkla taggar är::",
214747326:"Ett format för byggda distributioner som implementerar detta schema bör inkludera de expanderade taggarna i sina formatspecifika metadata. Komprimeringen kan skapa många taggar som saknar stöd och ”omöjliga” taggar som ingen Python-implementation stöder, till exempel ”cp33-cp31u-win64”. Använd den därför sparsamt.",
214747327:"Vilka taggar används som standard?",
214747328:"Verktyg bör som standard använda den mest föredragna arkitekturberoende taggen, till exempel ``cp33-cp33m-win32``, eller den mest föredragna taggen för ren Python, till exempel ``py33-none-any``. Om paketeraren åsidosätter standardvärdet anger det att avsikten var att stödja flera Python-versioner.",
214747329:"Vilken tagg ska jag använda om min distribution använder en funktion som bara finns i den senaste Python-versionen?",
214747330:"Kompatibilitetstaggar hjälper installationsprogram att välja det *mest kompatibla* bygget av en *enda version* av en distribution. Om det till exempel saknas ett Python 3.3-kompatibelt bygge av ``beaglevote-1.2.0`` eftersom det använder en funktion som bara finns i Python 3.4, kan bygget ändå använda taggen ``py3-none-any`` i stället för ``py34-none-any``. En Python 3.3-användare måste kombinera andra villkor, till exempel ett krav på den äldre utgåvan ``beaglevote-1.1.0`` som inte använder den nya funktionen, för att få ett kompatibelt bygge.",
214747331:"Varför finns ingen ``.`` i Python-versionsnumret?",
214747332:"CPython har funnits i över 20 år utan en tresiffrig huvudversion. Det lär fortsätta ett tag till. Andra implementationer kan använda ``_`` som avgränsare, eftersom både ``-`` och ``.`` avgränsar de omgivande delarna av filnamnet.",
214747333:"Varför normalisera bindestreck och andra icke-alfanumeriska tecken till understreck?",
214747334:"För att undvika konflikter med tecknen ``.`` och ``-`` som skiljer åt filnamnets delar och för bättre kompatibilitet med så många filsystems begränsningar för filnamn som möjligt. Då kan filnamnen också användas i URL-sökvägar utan citering.",
214747335:"Varför inte använda specialtecknet <X> i stället för ``.`` eller ``-``?",
214747336:"Antingen är tecknet opraktiskt eller kan skapa förvirring i vissa sammanhang, till exempel måste ``+`` citeras i URL:er och ``~`` betecknar användarens hemkatalog i POSIX. Eller så var fördelarna inte tillräckligt stora för att motivera en ändring av den befintliga referensimplementationen för wheel-formatet i :pep:`427`, till exempel att använda ``,`` i stället för ``.`` för att skilja åt delar i en komprimerad tagg.",
214747337:"Vem underhåller registret över förkortade implementationer?",
214747338:"Nya tvåbokstavsförkortningar kan begäras på e-postlistan python-dev. Som tumregel reserveras förkortningarna för de fyra mest framträdande nuvarande implementationerna.",
214747339:"Ska kompatibilitetstaggen ingå i METADATA eller PKG-INFO?",
214747340:"Nej. Kompatibilitetstaggen ingår i den byggda distributionens metadata. METADATA och PKG-INFO bör gälla för hela distributionen, inte ett enskilt bygge av den.",
214747341:"Varför nämnde ni inte min favoritimplementation av Python?",
214747342:"De förkortade taggarna gör det lättare att dela kompilerad Python-kod i ett offentligt index. Din Python-implementation kan också använda den här specifikationen, men med längre taggar. Kom ihåg att alla byggda distributioner i ”ren Python” bara använder ``py``.",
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
