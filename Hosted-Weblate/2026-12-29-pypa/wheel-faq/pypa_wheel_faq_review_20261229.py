from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-wheel-faq-review-20261229';out.mkdir(exist_ok=True)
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
214746323:"Vanliga frågor",
214746324:"Wheel definierar en .data-katalog. Ska jag lägga alla mina data där?",
214746325:"Den här specifikationen tar inte ställning till hur du bör organisera din kod. Katalogen .data är bara en plats för filer som normalt inte installeras i ``site-packages`` eller på PYTHONPATH. Med andra ord kan du fortsätta att använda ``pkgutil.get_data(package, resource)``, även om *dessa* filer vanligtvis inte distribueras i *wheel-filens* ``.data``-katalog.",
214746326:"Vad är skillnaden mellan ”purelib” och ”platlib”?",
214746327:"Wheel bevarar skillnaden mellan ”purelib” och ”platlib”, som har betydelse på vissa plattformar. Fedora installerar till exempel rena Python-paket i '/usr/lib/pythonX.Y/site-packages' och plattformsberoende paket i '/usr/lib64/pythonX.Y/site-packages'.",
214746328:"En wheel-fil med ”Root-Is-Purelib: false” och alla filer i ``{name}-{version}.data/purelib`` motsvarar en wheel-fil med ”Root-Is-Purelib: true” och samma filer i roten. Det är också tillåtet att ha filer i både ”purelib”- och ”platlib”-kategorierna.",
214746329:"I praktiken bör en wheel-fil bara ha antingen ”purelib” eller ”platlib”, beroende på om den innehåller ren Python eller inte. Filerna bör då ligga i roten och ”Root-is-purelib” bör ha motsvarande inställning.",
214746330:"Går det att importera Python-kod direkt från en wheel-fil?",
214746331:"Rent tekniskt gör kombinationen av stöd för installation genom enkel uppackning och användning av ett arkivformat som är kompatibelt med ``zipimport`` att vissa wheel-filer *kan* placeras direkt på ``sys.path``. Även om detta beteende är en naturlig följd av formatets utformning avråds det i allmänhet från att förlita sig på det.",
214746332:"För det första är wheel främst utformat som ett distributionsformat. Att hoppa över installationen innebär därför också att man medvetet avstår från funktioner som förutsätter en fullständig installation. Dit hör möjligheten att använda standardverktyg som ``pip`` och ``virtualenv`` för att samla in och hantera beroenden så att de kan spåras vid granskning och säkerhetsuppdateringar, eller att integrera fullt ut med de vanliga byggverktygen för C-tillägg genom att publicera headerfiler på rätt plats.",
214746333:"För det andra är en del Python-program skrivna för att kunna köras direkt från ett zip-arkiv, men det är fortfarande vanligt att kod skrivs med antagandet att den har installerats fullständigt. När det antagandet inte håller och man försöker köra programmet från ett zip-arkiv kan felen vara svårbegripliga och svåra att diagnostisera, särskilt i tredjepartsbibliotek. De två vanligaste problemen är att CPython *inte* stöder import av C-tillägg från ett zip-arkiv (eftersom den dynamiska inläsningen inte stöder detta direkt på någon plattform) och att attributet ``__file__`` vid körning från ett zip-arkiv inte längre hänvisar till en vanlig sökväg i filsystemet. Sökvägen omfattar i stället både zip-arkivets plats i filsystemet och modulens relativa sökväg inuti arkivet. Även när programvara använder de abstrakta resursgränssnitten korrekt internt kan samverkan med externa komponenter kräva att en faktisk fil finns på disken.",
214746334:"Precis som med metaklasser, monkey patching och metapath-importörer behöver du med största sannolikhet inte den här funktionen om du inte redan är säker på att du behöver den. Om du ändå väljer att använda den bör du känna till att många projekt kräver att ett fel kan återskapas med ett fullständigt installerat paket innan de betraktar det som ett verkligt fel.",
214746335:"Historik",
214746336:"Februari 2013: Specifikationen godkändes genom :pep:`427`.",
214746337:"Februari 2021: Reglerna för escapning i wheel-filnamn ändrades för att motsvara hur vanliga verktyg faktiskt fungerar.",
214746338:"December 2024: Det förtydligades att katalogen ``scripts`` endast bör innehålla vanliga filer. Det förväntade beteendet hos verktyg som läser katalogen när de stöter på symboliska länkar eller underkataloger är inte formellt definierat och kan därför variera mellan verktyg.",
214746339:"December 2024: Katalogen :file:`.dist-info/licenses/` specificerades genom :pep:`639`.",
214746340:"Januari 2025: Det förtydligades att namn och version måste normaliseras för katalogerna ``.dist-info`` och ``.data``.",
214746341:"Januari 2026: RECORD.jws och RECORD.p7s förklarades föråldrade genom :pep:`815`.",
214746342:"Bilaga",
214746343:"Exempel på en implementation av urlsafe-base64-nopad::",
214746344:"v1.0",
214746345:":file:`build-details.json`",
214746346:"Filen ``build-details.json`` har ett standardiserat format som ger byggspecifik information om en Python-installation, till exempel dess version, ABI-uppgifter för tillägg och annan information som är specifik för just det bygget av Python.",
214746347:"Från och med Python 3.14 installeras en fil med namnet ``build-details.json`` i standardbibliotekets plattformsoberoende katalog (``stdlib``, t.ex. ``/usr/lib/python3.14/build-details.json``).",
214746348:"Se :ref:`senaste versionen <build-details-v1.0>` för dess specifikation.",
214746349:"Exempel",
214746350:"Ändringslogg",
214746351:"Specifikation",
214746352:":ref:`build-details-v1.0`",
214746353:"Schema",
214746354:"https://packaging.python.org/en/latest/specifications/schemas/build-details-v1.0.schema.json",
214746355:"Första versionen, införd genom :pep:`739`.",
214746356:"``build-details.json`` v1.0",
214746357:"*build-details.json — en statisk beskrivningsfil med bygginformation om Python-installationer*",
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
