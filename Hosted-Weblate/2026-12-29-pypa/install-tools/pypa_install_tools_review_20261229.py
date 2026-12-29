from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-install-tools-review-20261229';out.mkdir(exist_ok=True)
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
214745090:":ref:`pipx` löser detta genom att skapa en virtuell miljö för varje paket och samtidigt se till att dess program är tillgängliga via en katalog i din ``$PATH``. Det gör att varje paket kan uppgraderas eller avinstalleras utan att orsaka konflikter med andra paket och att du säkert kan köra programmen var som helst.",
214745091:"pipx fungerar bara med Python 3.6 eller senare.",
214745092:"pipx installeras med pip:",
214745093:"``ensurepath`` ser till att programkatalogen finns i din ``$PATH``. Du kan behöva starta om terminalen för att ändringen ska träda i kraft.",
214745094:"Nu kan du installera paket med ``pipx install`` och köra paketets program var som helst.",
214745095:"Till exempel:",
214745096:"Använd ``pipx list`` för att se en lista över paket som installerats med pipx och vilka program som är tillgängliga:",
214745097:"Uppgradera eller avinstallera ett paket:",
214745098:"pipx kan uppgraderas eller avinstalleras med pip:",
214745099:"Med pipx kan du också installera och köra den senaste versionen av ett program i en tillfällig miljö. Till exempel:",
214745100:"Kör följande för att se alla kommandon som pipx erbjuder:",
214745101:"Du kan läsa mer om pipx på https://pipx.pypa.io/.",
214745102:"Installera pip/setuptools/wheel med pakethanterare i Linux",
214745104:"Det här avsnittet beskriver hur du installerar :ref:`pip`, :ref:`setuptools` och :ref:`wheel` med pakethanterare i Linux.",
214745105:"Om du använder en Python-installation som laddats ned från `python.org <https://www.python.org>`_ gäller det här avsnittet inte dig. Se i stället avsnittet :ref:`installing_requirements`.",
214745106:"Observera att de versioner av :ref:`pip`, :ref:`setuptools` och :ref:`wheel` som en viss Linux-distribution stöder ofta redan är föråldrade när distributionen släpps. Uppdateringar görs i regel bara av säkerhetsskäl, inte för nya funktioner. För vissa distributioner finns ytterligare paketförråd som kan aktiveras för att ge tillgång till nyare versioner. De förråd vi känner till beskrivs nedan.",
214745107:"Observera också att distributioner ganska ofta tillämpar korrigeringar av säkerhetsskäl och för att anpassa programmen till sina egna standarder. I vissa fall kan detta leda till fel eller oväntade beteenden som skiljer sig från originalversionerna utan korrigeringar. När vi känner till sådana fall anger vi det nedan.",
214745108:"Fedora",
214745109:"Mer om Python i Fedora finns i `Fedoras officiella dokumentation <official Fedora docs_>`_, på `Python Classroom <Python Classroom_>`_ eller på `Fedora Loves Python <Fedora Loves Python_>`_.",
214745110:"CentOS/RHEL",
214745111:"CentOS och RHEL erbjuder varken :ref:`pip` eller :ref:`wheel` i sina kärnförråd, även om :ref:`setuptools` installeras som standard.",
214745112:"Det finns två alternativ för att installera pip och wheel för systemets Python:",
214745114:"Eftersom EPEL bara erbjuder tilläggspaket som inte står i konflikt med befintliga paket erbjuder EPEL inte setuptools, som finns i kärnförrådet.",
214745115:"Aktivera `PyPA:s Copr-förråd <https://copr.fedorainfracloud.org/coprs/pypa/pypa/>`_ enligt `dessa anvisningar <https://fedoraproject.org/wiki/Infrastructure/Fedorahosted-retirement>`__ [1]_. Så här installerar du pip och wheel:",
214745116:"Kör följande för att även uppgradera setuptools:",
214745117:"Det finns två alternativ för att installera pip, wheel och setuptools i en parallell miljö utanför systemet (med yum):",
214745118:"Använd funktionen ”Software Collections” för att aktivera en parallell samling som innehåller pip, setuptools och wheel.",
214745119:"För Red Hat, se https://developers.redhat.com/products/softwarecollections/overview",
214745120:"För CentOS, se https://github.com/sclorg",
214745121:"Observera att samlingarna kanske inte innehåller de senaste versionerna.",
214745122:"Aktivera `IUS-förrådet <https://ius.io/setup>`_ och installera en av de `parallellinstallerbara <https://ius.io/usage#parallel-installable-packages>`_ Python-versionerna tillsammans med pip, setuptools och wheel, som hålls relativt aktuella.",
214745123:"Till exempel för Python 3.4 på CentOS7/RHEL7:",
214745124:"openSUSE",
214745125:"Debian/Ubuntu och avknoppningar",
214745126:"Uppdatera först listorna över paketförråd genom att köra följande kommando:",
214745127:"Nyare versioner av Debian/Ubuntu har ändrat pip så att det använder `”User Scheme” <https://pip.pypa.io/en/stable/user_guide/#user-installs>`_ som standard. Det är en betydande ändring av beteendet som kan överraska vissa användare.",
214745128:"Arch Linux",
214745129:"För närvarande finns inget ”copr”-insticksprogram för yum på CentOS/RHEL, så det enda alternativet är att manuellt lägga dit förrådsfilerna enligt beskrivningen.",
214745130:"Installera paket i en virtuell miljö med pip och venv",
214745131:"Den här guiden beskriver hur du skapar och aktiverar en virtuell miljö med standardbibliotekets verktyg :ref:`venv` och installerar paket. Guiden visar hur du kan:",
214745132:"Skapa och aktivera en virtuell miljö",
214745133:"Förbereda pip",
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
