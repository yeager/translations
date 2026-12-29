from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-repositories-review-20261229';out.mkdir(exist_ok=True)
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
214745001:"Om du vill vara värd för ett eget enkelt paketförråd [1]_ kan du antingen använda ett program som :doc:`devpi <devpi:index>` eller helt enkelt skapa rätt katalogstruktur och använda valfri webbserver som kan leverera statiska filer och generera en automatisk kataloglista.",
214745002:"I båda fallen bör du i projektbeskrivningen förklara hur användarna ska konfigurera sitt installationsverktyg, eftersom förrådet du driver sannolikt inte ingår i deras standardförråd. Så här gör man till exempel med pip:",
214745003:"Dessutom rekommenderas det **starkt** att du tillhandahåller förrådet via giltig HTTPS. För närvarande beror säkerheten för användarnas installationer på att alla förråd använder en giltig HTTPS-konfiguration.",
214745004:'”Manuellt” paketförråd',
214745005:"Katalogstrukturen är ganska enkel. Skapa en katalog för varje projekt inuti en rotkatalog. Katalogens namn ska vara projektets :ref:`normaliserade namn <name-normalization>`. Lägg sedan varje nedladdningsbar fil i respektive katalog. Om du har projekten ”Foo” (med versionerna 1.0 och 2.0) och ”bar” (med version 0.1) bör du få en struktur som ser ut så här::",
214745006:"När du har skapat strukturen konfigurerar du webbservern så att den levererar rotkatalogen med automatisk kataloglistning aktiverad. Om du till exempel använder den inbyggda webbservern i `Twisted`_ kör du helt enkelt ``twistd -n web --path .`` och ber sedan användarna lägga till webbadressen i installationsverktygets konfiguration.",
214745007:"Befintliga projekt",
214745008:"Paketuppladdning",
214745009:"Vidarebefordran till PyPI [2]_",
214745010:"Ytterligare anmärkningar",
214745011:":ref:`devpi`",
214745012:"✔",
214745013:"flera index med arv, synkronisering, replikering och reservväxling samt spegling",
214745014:":ref:`simpleindex`",
214745015:":ref:`pypiserver`",
214745016:":ref:`pypiprivate`",
214745017:":ref:`pypicloud`",
214745018:"underhålls inte, stöder även cachande proxy, autentisering och auktorisering",
214745019:":ref:`pywharf`",
214745020:"underhålls inte, tillhandahåller filer på GitHub",
214745021:":ref:`pulppython`",
214745022:"även spegling och proxyfunktion, insticksprogram för Pulp",
214745023:":ref:`pip2pi`",
214745024:"även spegling, manuell synkronisering",
214745025:":ref:`dumb-pypi`",
214745026:"ingen server, utan en generator för statiska webbplatsfiler",
214745027:":ref:`httpserver`",
214745028:"standardbiblioteket",
214745029:"`Apache <https://httpd.apache.org/>`_",
214745030:"med `mod_rewrite <https://httpd.apache.org/docs/current/mod/mod_rewrite.html>`_ och `mod_cache_disk <https://httpd.apache.org/docs/current/mod/mod_cache_disk.html>`_ kan du cacha begäranden till paketindex via en Apache-server",
214745031:"Fullständig dokumentation av protokollet för enkla paketförråd finns i :ref:`API:t för enkla paketförråd <simple-repository-api>`.",
214745032:"Kan konfigureras att använda PyPI (eller ett annat paketindex) som reserv om ett efterfrågat paket saknas.",
214745033:"**Guiderna** fokuserar på en specifik uppgift och förutsätter att du redan känner till grunderna i Python-paketering. Om du söker en introduktion till paketering kan du läsa :doc:`/tutorials/index`.",
214745034:"Speglar och cache för paketindex",
214745036:"Spegling eller cachning av PyPI (och andra :term:`paketindex <Package Index>`) kan snabba upp lokala paketinstallationer, möjliggöra arbete utan nätanslutning, hantera företagsbrandväggar eller helt enkelt kompensera för en instabil internetanslutning.",
214745037:"Det finns flera typer av alternativ på det här området:",
214745038:"lokal eller värdbaserad cachning av paketindex.",
214745039:"lokal eller värdbaserad spegling av ett paketindex. En spegel är en fullständig eller partiell kopia av ett paketindex som kan användas i stället för originalet.",
214745040:"privat paketindex med vidarebefordran till offentliga paketindex (exempelvis för att motverka attacker med beroendeförväxling), även kallat en proxy.",
214745041:"Cachning med pip",
214745042:"pip tillhandahåller flera funktioner för att snabba upp installationen med lokalt cachade kopior av :term:`paket <Distribution Package>`:",
214745043:":ref:`Snabba och lokala installationer <pip:installing from local packages>` genom att ladda ned alla krav för ett projekt och sedan låta pip använda de nedladdade filerna i stället för att ansluta till PyPI.",
214745044:"En variant av metoden ovan som bygger installationsfilerna för beroendena i förväg med :ref:`python3 -m pip wheel <pip:pip wheel>`:",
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
