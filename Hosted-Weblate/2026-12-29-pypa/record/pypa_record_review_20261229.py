from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-record-review-20261229';out.mkdir(exist_ok=True)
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
214747800:"Fältavgränsare: ``,`` (kommatecken),",
214747801:"Citeringstecken: ``\"`` (rakt dubbelt citattecken),",
214747802:"Radavslutare: antingen ``§r§n`` eller ``§n``.".replace('§',chr(92)),
214747803:"Varje post består av tre delar, nämligen filens **sökväg**, innehållets **hashvärde** och filens **storlek**.",
214747804:"*Sökvägen* får vara absolut eller relativ till katalogen som innehåller katalogen ``.dist-info``, vanligen katalogen ``site-packages``. I Windows får kataloger avgränsas med antingen snedstreck eller omvända snedstreck (``/`` eller ``§``).".replace('§',chr(92)),
214747805:"*Hashvärdet* är antingen en tom sträng eller namnet på en hashalgoritm från :py:data:`hashlib.algorithms_guaranteed`, följt av likhetstecknet ``=`` och hashvärdet för filens innehåll, kodat med urlsafe-base64-nopad (:py:func:`base64.urlsafe_b64encode(digest) <base64.urlsafe_b64encode()>` med avslutande ``=`` borttagna).",
214747806:"*Storleken* är antingen den tomma strängen eller filens storlek i byte, angiven som ett heltal i bas 10.",
214747807:"För varje fil får fälten för *hashvärde* och *storlek* lämnas tomma, var för sig eller båda två. Poster för ``.pyc``-filer och själva filen ``RECORD`` har ofta tomma fält för *hashvärde* och *storlek*. För andra filer avråds det från att utelämna informationen, eftersom det hindrar kontroll av det installerade projektets integritet.",
214747808:"Om filen ``RECORD`` finns måste den lista alla projektets installerade filer, utom ``.pyc``-filer som motsvarar ``.py``-filer i ``RECORD``, vilka är valfria att lista. Innehållet i katalogen ``.dist-info``, inklusive själva filen ``RECORD``, måste särskilt anges. Kataloger bör inte listas.",
214747809:"För att helt avinstallera ett paket behöver ett verktyg ta bort alla filer som listas i ``RECORD``, alla ``.pyc``-filer på samtliga optimeringsnivåer som motsvarar borttagna ``.py``-filer samt alla kataloger som blir tomma vid avinstallationen.",
214747810:"Här är ett exempel på ett utdrag ur en möjlig ``RECORD``-fil::",
214747811:"Om filen ``RECORD`` saknas får verktyg som förlitar sig på ``.dist-info`` inte försöka avinstallera eller uppgradera paketet. Begränsningen gäller inte verktyg som använder andra informationskällor, till exempel systemens pakethanterare i Linux-distributioner.",
214747812:"Det avråds *bestämt* från att ett installerat paket ändrar sig självt, till exempel genom att lagra cachefiler i sin namnrymd i ``site-packages``. Ändringar i ``site-packages`` bör överlåtas åt specialiserade installationsverktyg som pip. Om ett paket ändå ändras på detta sätt måste ``RECORD`` uppdateras. Annars lämnar avinstallationen filer som inte finns med i listan kvar, vilket kan leda till ett överblivet namnrymdspaket.",
214747813:"Filen INSTALLER",
214747814:"Om ``INSTALLER`` finns är den en textfil med en enda rad som anger namnet på verktyget som installerade projektet. Om installationsprogrammet kan köras från kommandoraden bör ``INSTALLER`` innehålla kommandonamnet. Annars bör filen innehålla en utskrivbar ASCII-sträng.",
214747815:"Filen kan avslutas med noll eller flera ASCII-blanktecken.",
214747816:"Här är exempel på två möjliga ``INSTALLER``-filer::",
214747817:"Värdet bör endast användas som information. Om ett verktyg till exempel ombeds avinstallera ett projekt men inte hittar någon ``RECORD``-fil kan det föreslå att verktyget som anges i ``INSTALLER`` kanske kan utföra avinstallationen.",
214747818:"Filen entry_points.txt",
214747819:"Filen FÅR skapas av installationsprogram för att ange att paket innehåller komponenter som är avsedda att upptäckas och användas av annan kod, inklusive konsolskript och andra program som installationsprogrammet har gjort körbara.",
214747820:"Den detaljerade specifikationen finns i :ref:`entry-points`.",
214747821:"Filen direct_url.json",
214747822:"Installationsprogram MÅSTE skapa filen när de installerar en distribution från ett krav som anger en direkt URL-referens, inklusive en VCS-URL.",
214747823:"Den detaljerade specifikationen finns i :ref:`direct-url`.",
214747824:"Underkatalogen :file:`licenses/`",
214747825:"Om metadataversionen är 2.4 eller högre och ett eller flera fält av typen ``License-File`` anges MÅSTE katalogen :file:`.dist-info/` innehålla underkatalogen :file:`licenses/`. Den MÅSTE innehålla filerna som anges i fälten ``License-File`` i filen :file:`METADATA` på respektive sökväg relativt katalogen :file:`licenses/`. Installationsverktygen MÅSTE kopiera alla filer i katalogen från wheel-filerna.",
214747826:"Underkatalogen :file:`sboms/`",
214747827:"Alla filer i katalogen :file:`.dist-info/sboms/` MÅSTE vara filer med programvaruförteckningar (SBOM) som beskriver programvaran i det installerade paketet. Installationsverktygen MÅSTE kopiera alla filer i katalogen från wheel-filerna.",
214747828:"Avsiktligt förhindrande av ändringar i installerade paket",
214747829:"I vissa fall, till exempel när även externa beroenden behöver hanteras utöver beroenden inom Pythons ekosystem, är det önskvärt att ett verktyg som installerar paket i en Python-miljö kan förhindra att andra verktyg avinstallerar eller på annat sätt ändrar det installerade paketet. Sådana ändringar kan orsaka kompatibilitetsproblem i den större miljön.",
214747830:"För att uppnå detta bör berörda verktyg vidta följande åtgärder:",
214747831:"Byt namn på eller ta bort filen ``RECORD`` för att förhindra ändringar via andra verktyg. Om verktyget självt behöver informationen kan det till exempel lägga till ett suffix och skapa en icke-standardiserad fil med namnet ``RECORD.tool``. Om paketinnehållet spåras och hanteras på annat sätt kan filen utelämnas helt.",
214747832:"Skriv en ``INSTALLER``-fil som anger namnet på verktyget som bör användas för att hantera paketet. Det gör att verktyg med stöd för ``RECORD`` kan ge bättre felmeddelanden när de ombeds ändra berörda paket.",
214747833:"De som tillhandahåller Python-körtidsmiljöer kan också förhindra oavsiktliga ändringar av plattformens paket genom att ändra standardschemat för installation av Python-paket så att det använder en annan plats än plattformens paket. Båda platserna måste samtidigt finnas i Pythons standardsökväg för import.",
214747834:"I vissa sammanhang kan det vara önskvärt att även blockera installation av ytterligare paket med Python-specifika verktyg. Se :ref:`externally-managed-environments` för sådana fall.",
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
