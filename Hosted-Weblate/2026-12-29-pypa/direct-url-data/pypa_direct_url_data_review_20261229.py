from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-direct-url-data-review-20261229';out.mkdir(exist_ok=True)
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
214746871:"Som allmän regel bör installationsprogram så långt som möjligt bevara informationen i den begärda URL:en när de skapar :file:`direct_url.json`. Till exempel bör miljövariabler för user:password bevaras och ``requested_revision`` så troget som möjligt återge den revision som angavs i den begärda URL:en. Informationen *kompletteras* dock med mer precisa uppgifter, såsom ``commit_id``.",
214746872:"Exempel på pip-kommandon och deras effekt på direct_url.json",
214746873:"Kommandon som skapar en ``direct_url.json``:",
214746876:'``pip install "app @ git+https://example.com/repo/app.git#subdirectory=setup"``',
214746879:'``pip install --editable "app @ git+https://example.com/repo/app.git#subdirectory=setup"`` (i det fallet är ``url`` den lokala katalog dit git-förrådet har klonats, ``dir_info`` finns med ``"editable": true`` och ``vcs_info`` anges inte)',
214746881:"Kommandon som *inte* skapar en ``direct_url.json``",
214746884:"Mars 2020: Specifikationen godkändes genom :pep:`610`.",
214746885:"Datastruktur för direkta URL:er",
214746886:"Det här dokumentet specificerar en abstrakt datastruktur som kan serialiseras till JSON och representera URL:er till Python-projekt och distributionsartefakter, såsom källkodsträd i versionshanteringssystem, lokala källkodsträd, källkodsdistributioner och wheel-filer.",
214746887:"När detta skrivs är det inte formellt specificerat hur delarna i datastrukturen ska sammanfogas till en enda URL som kan skickas till verktyg. En vanlig representation är pips URL-format (`VCS Support <pip-vcs-support_>`_). Andra exempel finns i :ref:`specifikationen för versionsangivelser <version-specifiers>`.",
214746888:"Datastrukturen för direkta URL:er MÅSTE vara en ordlista som kan serialiseras till JSON enligt :rfc:`8259`.",
214746889:"Den MÅSTE innehålla minst två fält. Det första är ``url`` av typen ``string``. Innehållet måste vara en giltig URL enligt `WHATWG URL Standard <whatwg-url-standard_>`_.",
214746890:"Beroende på vad ``url`` hänvisar till MÅSTE det andra fältet vara ``vcs_info`` (om ``url`` är en VCS-referens), ``archive_info`` (om ``url`` är ett källkodsarkiv eller en wheel-fil) eller ``dir_info`` (om ``url`` är en lokal katalog). Dessa informationsfält har en underordnad ordlista, som kan vara tom, som värde. Möjliga nycklar definieras nedan.",
214746891:"Säkerhetsaspekter",
214746892:"När ``url`` sparas MÅSTE all känslig autentiseringsinformation av säkerhetsskäl tas bort.",
214746893:"URL:ens user:password-del FÅR dock bestå av miljövariabler som matchar följande reguljära uttryck:",
214746894:"Dessutom FÅR URL:ens user:password-del vara en välkänd sträng som inte är säkerhetskänslig. Ett typiskt exempel är ``git`` i en URL som ``ssh://git@gitlab.com/user/repo``.",
214746895:"VCS-URL:er",
214746896:"När ``url`` hänvisar till ett versionshanteringsförråd MÅSTE nyckeln ``vcs_info`` finnas som en ordlista med följande nycklar:",
214746897:"Nyckeln ``vcs`` (typen ``string``) MÅSTE finnas och innehålla namnet på versionshanteringssystemet, alltså ett av ``git``, ``hg``, ``bzr``, ``svn``. Andra system BÖR registreras genom en PEP som ändrar den här specifikationen. Värdet i ``url`` MÅSTE vara kompatibelt med motsvarande system, så att ett installationsprogram kan skicka det oförändrat till systemets kommando för utcheckning eller hämtning.",
214746898:"Nyckeln ``requested_revision`` (typen ``string``) FÅR finnas och ange en gren, tagg, referens, ändring, revision eller liknande i ett format som systemet stöder. Fältet MÅSTE motsvara revisionen användaren begärde och FÅR INTE finnas om användaren inte valde en viss revision.",
214746899:"Nyckeln ``commit_id`` (typen ``string``) MÅSTE finnas och innehålla det exakta ändrings- eller revisionsnumret som installerades eller ska installeras. Om systemet stöder revisionsidentifierare baserade på ändringars hashvärden MÅSTE ett sådant hashvärde användas som ``commit_id`` för att hänvisa till en oföränderlig version av källkoden.",
214746900:"Arkiv-URL:er",
214746901:"När ``url`` hänvisar till ett källkodsarkiv eller en wheel-fil MÅSTE nyckeln ``archive_info`` finnas som en ordlista med följande nycklar:",
214746902:"Nyckeln ``hashes`` BÖR finnas som en ordlista som mappar namnet på en hashalgoritm till en kontrollsumma för filen kodad i hexadecimal form.",
214746903:"Flera hashvärden kan ingå, och mottagaren avgör hur de ska hanteras. Den kan validera alla, en delmängd eller inget av dem.",
214746904:"Dessa hashnamn BÖR alltid normaliseras till gemener.",
214746905:"Varje hashalgoritm som är tillgänglig via :py:mod:`hashlib` kan användas som nyckel i ordlistan hashes, närmare bestämt varje algoritm som kan skickas till :py:func:`hashlib.new()` utan ytterligare parametrar. Minst en säker algoritm från :py:data:`hashlib.algorithms_guaranteed` BÖR alltid ingå. När detta skrivs rekommenderas särskilt ``sha256``.",
214746906:"Den föråldrade nyckeln ``hash`` (typen ``string``) FÅR finnas för bakåtkompatibilitet, med värdet ``<hash-algorithm>=<expected-hash>``.",
214746907:"De som skapar datastrukturen BÖR ange nyckeln ``hashes`` oavsett om ett eller flera hashvärden finns. De BÖR fortsätta ange nyckeln ``hash`` i sammanhang där de tidigare gjorde det, så att befintliga klienter förblir kompatibla.",
214746908:"När både ``hash`` och ``hashes`` finns MÅSTE hashvärdet i ``hash`` också finnas i ordlistan ``hashes``. Mottagare kan därför enbart använda ``hashes`` när den finns och annars falla tillbaka på ``hash``.",
214746909:"Lokala kataloger",
214746910:"När ``url`` hänvisar till en lokal katalog MÅSTE nyckeln ``dir_info`` finnas som en ordlista med följande nyckel:",
214746911:"``editable`` (typ: ``boolean``): ``true`` om distributionen installerades eller ska installeras i redigerbart läge, annars ``false``. Om värdet saknas används ``false`` som standard.",
214746912:"När ``url`` hänvisar till en lokal katalog MÅSTE den använda schemat ``file`` och följa :rfc:`8089`. Sökvägsdelen måste i synnerhet vara absolut. Symboliska länkar BÖR bevaras när relativa sökvägar görs absoluta.",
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
