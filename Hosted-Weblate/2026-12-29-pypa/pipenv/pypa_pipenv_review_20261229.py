from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-pipenv-review-20261229';out.mkdir(exist_ok=True)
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
214748509:"Installera från versionshanteringssystem",
214748510:"Installera ett projekt från ett versionshanteringssystem i \"redigerbart\" läge. En fullständig genomgång av syntaxen finns i pips avsnitt om :ref:`stöd för versionshantering <pip:VCS Support>`.",
214748511:"Installera från andra index",
214748512:"Installera från ett alternativt index",
214748513:"Sök i ytterligare ett index vid installationen, utöver :term:`PyPI <Python Package Index (PyPI)>`",
214748514:"Installera från ett lokalt källkodsträd",
214748515:"Installera från lokal källkod i :doc:`utvecklingsläge <setuptools:userguide/development_mode>`, så att projektet verkar vara installerat men fortfarande kan redigeras från källkodsträdet.",
214748516:"Du kan också installera från källkoden på vanligt sätt",
214748517:"Installera från lokala arkiv",
214748518:"Installera en viss källarkivfil.",
214748519:"Installera från en lokal katalog med arkiv och kontrollera inte :term:`PyPI <Python Package Index (PyPI)>`",
214748520:"Installera från andra källor",
214748521:"För att installera från andra datakällor, till exempel Amazon S3-lagring, kan du skapa ett hjälpprogram som presenterar data i ett format som följer :ref:`det enkla förråds-API:et <simple-repository-api>` och använda flaggan ``--extra-index-url`` för att styra pip till det indexet.",
214748522:"Installera förutgåvor",
214748523:"Sök efter förutgåvor och utvecklingsversioner utöver stabila versioner. Som standard hittar pip bara stabila versioner.",
214748524:"Installera ”extraalternativ”",
214748525:"Extraalternativ är valfria varianter av ett paket som kan omfatta ytterligare beroenden och därmed aktivera fler funktioner i paketet. Om du vill installera ett extraalternativ för ett paket som du vet tillhandahåller ett sådant kan du ange det i pips installationskommando:",
214748526:"”Säkert” betyder här att använda en modern webbläsare eller ett verktyg som :command:`curl` som verifierar SSL-certifikat vid nedladdning från https-URL:er.",
214748527:"Från Python 3.4 skapar ``venv``, ett alternativ i standardbiblioteket till :ref:`virtualenv`, virtualenv-miljöer med ``pip`` förinstallerat och är därmed ett likvärdigt alternativ till :ref:`virtualenv`.",
214748528:"Angivelsen för kompatibel utgåva godkändes i :pep:`440` och stöd släpptes i :ref:`setuptools` 8.0 och :ref:`pip` 6.0",
214748529:"Hantera programberoenden",
214748530:"I :ref:`självstudien om paketinstallation <installing-packages>` gick vi igenom grunderna för att installera och uppdatera Python-paket.",
214748531:"Det kan dock bli omständligt att köra dessa kommandon interaktivt även för egna projekt. Det blir ännu svårare när utvecklingsmiljöer ska konfigureras automatiskt för projekt med flera medverkande.",
214748532:"Denna självstudie visar hur du använder :ref:`Pipenv` för att hantera ett programs beroenden. Du får se hur du installerar och använder verktygen som behövs och får tydliga rekommendationer om lämpliga arbetssätt.",
214748533:"Tänk på att Python används för många olika ändamål och att hur du vill hantera beroenden kan variera beroende på hur du väljer att publicera programvaran. Vägledningen här gäller främst utveckling och driftsättning av nätverkstjänster, inklusive webbapplikationer, men passar också bra för att hantera utvecklings- och testmiljöer för alla slags projekt.",
214748534:"För alternativ, se `Other Tools for Application Dependency Management`_.",
214748535:"Installera Pipenv",
214748536:":ref:`Pipenv` är en beroendehanterare för Python-projekt. Om du känner till Node.js verktyg `npm`_ eller Rubys `bundler`_ har det ett liknande syfte. Enbart :ref:`pip` räcker ofta för eget bruk, men Pipenv rekommenderas för samarbetsprojekt eftersom det är ett verktyg på högre nivå som förenklar beroendehantering i vanliga fall.",
214748537:"Använd ``pip`` för att installera Pipenv:",
214748538:"Detta gör en `användarinstallation <user installation_>`__ för att undvika att skada systemomfattande paket. Om ``pipenv`` inte är tillgängligt i skalet efter installationen behöver du lägga till binärkatalogen för :py:data:`användarbasen <python:site.USER_BASE>` i ``PATH``. Se :ref:`Installation i användarens katalog <Installing to the User Site>` för mer information.",
214748539:"Installera paket för ditt projekt",
214748540:"Pipenv hanterar beroenden per projekt. För att installera paket, byt till projektets katalog, eller till en tom katalog för denna självstudie, och kör:",
214748541:"Pipenv installerar biblioteket `Requests`_ och skapar en ``Pipfile`` i projektets katalog. :ref:`Pipfile` används för att hålla reda på projektets beroenden om de behöver installeras på nytt, till exempel när du delar projektet med andra. Du bör få utdata som liknar detta, även om de exakta sökvägarna varierar:",
214748542:"Använda installerade paket",
214748543:"Nu när Requests är installerat kan du skapa en enkel fil :file:`main.py` för att använda biblioteket:",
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
