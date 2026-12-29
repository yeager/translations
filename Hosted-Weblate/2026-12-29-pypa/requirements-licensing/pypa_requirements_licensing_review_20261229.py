from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-requirements-licensing-review-20261229';out.mkdir(exist_ok=True)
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
214745176:"Installera från versionshanteringssystem",
214745177:"pip kan installera paket direkt från deras versionshanteringssystem. Du kan till exempel installera direkt från ett Git-förråd:",
214745178:"Mer information om vilka versionshanteringssystem som stöds och vilken syntax som används finns i pips dokumentation om :ref:`stöd för versionshanteringssystem <pip:VCS Support>`.",
214745179:"Installera från lokala arkiv",
214745180:"Om du har en lokal kopia av ett arkiv för ett :term:`distributionspaket <Distribution Package>` (en zip-, wheel- eller tar-fil) kan du installera det direkt med pip:",
214745181:"Om du har en katalog med arkiv för flera paket kan du be pip leta efter paket där och inte använda :term:`Python Package Index (PyPI)` alls:",
214745182:"Det är användbart om du installerar paket på ett system med begränsad nätanslutning eller vill ha strikt kontroll över var distributionspaketen kommer ifrån.",
214745183:"Installera från andra paketindex",
214745184:"Om du vill ladda ned paket från ett annat index än :term:`Python Package Index (PyPI)` kan du använda flaggan ``--index-url``:",
214745185:"Om du vill tillåta paket från både :term:`Python Package Index (PyPI)` och ett separat index kan du i stället använda flaggan ``--extra-index-url``:",
214745186:"Uppgradera paket",
214745187:"pip kan uppgradera paket på plats med flaggan ``--upgrade``. Så här installerar du till exempel den senaste versionen av ``requests`` och alla dess beroenden:",
214745188:"Använda en kravfil",
214745189:"I stället för att installera paket ett i taget kan du med pip ange alla beroenden i en :ref:`kravfil <pip:Requirements Files>`. Du kan till exempel skapa en :file:`requirements.txt` med följande innehåll:",
214745190:"Be sedan pip installera alla paket i filen med flaggan ``-r``:",
214745191:"Frysa beroenden",
214745192:"Pip kan exportera en lista över alla installerade paket och deras versioner med kommandot ``freeze``:",
214745193:"Det ger en lista med paketangivelser som den här:",
214745194:"Kommandot ``pip freeze`` är användbart för att skapa :ref:`kravfiler <pip:Requirements Files>` som kan återskapa exakt de versioner av alla paket som är installerade i en miljö.",
214745195:"Installera paket med virtualenv",
214745196:"Den här guiden beskriver hur du installerar paket med :ref:`pip` och :ref:`virtualenv`, ett verktyg för att skapa isolerade Python-miljöer.",
214745197:"Den här guiden om hur du installerar paket och använder :ref:`virtualenv` är under utveckling. Se dokumentationen för :ref:`virtualenv` för information om installation och användning.",
214745198:"I det här dokumentet avser termen **paket** ett :term:`distributionspaket <Distribution Package>`. Det skiljer sig från ett :term:`importpaket <Import Package>`, som används för att importera moduler i din Python-källkod.",
214745199:"Licensiering med exempel och användarscenarier",
214745200:":pep:`639` anger hur man deklarerar ett :term:`distributionsarkivs <Distribution Archive>` licens och sökvägar till licensfiler och annan juridiskt nödvändig information. Dokumentet ger vägledning för att gå från det äldre till det standardiserade sättet att deklarera licenser. Kontrollera att din föredragna byggmotor stöder :pep:`639` innan du försöker tillämpa de nyare riktlinjerna.",
214745201:"Licensieringsexempel",
214745202:"Grundläggande exempel",
214745203:"Setuptools-projektet självt använder från och med `version 75.6.0 <setuptools7560_>`__ inte fältet ``License`` i sina egna projektmetadata. Det anger inte heller längre uttryckligen ``license_file`` eller ``license_files`` som tidigare, eftersom Setuptools automatiskt inkluderar licensrelaterade filer som matchar vanliga mönster, exempelvis dess :file:`LICENSE`.",
214745204:"Det innehåller följande licensrelaterade metadata i sin :file:`pyproject.toml`:",
214745205:"Den enklaste övergången till PEP 639 skulle vara att använda detta i stället:",
214745206:"Eller, om projektet använde :file:`setup.cfg`, i dess ``[metadata]``-tabell:",
214745207:"Resultatet i kärnmetadatan för ett :term:`distributionspaket <Distribution Package>` skulle då vara:",
214745208:"Filen :file:`LICENSE` skulle lagras i :file:`/setuptools-{VERSION}/LICENSE` i källdistributionen och i :file:`/setuptools-{VERSION}.dist-info/licenses/LICENSE` i wheel-paketet. Vid installation packas den upp därifrån till installationskatalogen (exempelvis :file:`site-packages/`). :file:`/` är respektive arkivs rot och ``{VERSION}`` är versionen av Setuptools-utgåvan i kärnmetadata.",
214745209:"Avancerat exempel",
214745210:"Anta att Setuptools skulle inkludera licenserna för de tredjepartsprojekt som ingår i katalogerna :file:`setuptools/_vendor/` och :file:`pkg_resources/_vendor/`, närmare bestämt följande:",
214745211:"De lämpliga licensuttrycken är:",
214745212:"Ett heltäckande licensuttryck för både själva Setuptools och dess medföljande beroenden skulle innehålla dessa metadata och kombinera alla licensuttryck till ett enda. Ett sådant uttryck skulle kunna vara:",
214745213:"Dessutom måste relevanta licensfiler ingå i paketet enligt licensernas krav. Anta att filen :file:`LICENSE` innehåller MIT-licensens text och upphovsrättsangivelserna för Setuptools, ``pyparsing``, ``more_itertools`` och ``ordered-set``. Anta också att :file:`LICENSE*``-filerna i katalogen :file:`setuptools/_vendor/packaging/` innehåller texterna för Apache 2.0 och tvåklausuls BSD-licensen samt Packagings upphovsrättsangivelse och `informationen om licensval <packaginglicense_>`__.",
214745214:"Vi antar närmare bestämt att licensfilerna finns på följande sökvägar i projektets källkodsträd (relativt projektroten och :file:`pyproject.toml`):",
214745215:"Om vi sätter ihop allt skulle vår :file:`pyproject.toml` se ut så här:",
214745216:"Alternativt kan licensfilerna anges uttryckligen (sökvägarna tolkas som globmönster):",
214745217:"Om vårt projekt använde :file:`setup.cfg` kunde vi definiera detta i:",
214745218:"Med båda metoderna skulle resultatet i distributionens kärnmetadata bli:",
214745219:"I den resulterande källdistributionen, där :file:`/` är arkivets rot och ``{VERSION}`` är versionen av Setuptools-utgåvan som anges i kärnmetadata, skulle licensfilerna finnas på följande sökvägar:",
214745220:"I det byggda wheel-paketet, där :file:`/` är arkivets rot och ``{VERSION}`` har samma betydelse som tidigare, skulle licensfilerna lagras på följande platser:",
214745221:"Slutligen skulle licensfilerna i det installerade projektet placeras på följande sökvägar, där :file:`site-packages/` är installationskatalogen och ``{VERSION}`` har samma betydelse som tidigare:",
214745222:"Exempel på uttryck",
214745223:"Några ytterligare exempel på giltiga värden för ``License-Expression``:",
214745224:"Användarscenarier",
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
