from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-wheel-directories-review-20261229';out.mkdir(exist_ok=True)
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
214746283:":file:`{distribution}-{version}.dist-info/licenses/` innehåller licensfiler.",
214746284:"``{distribution}-{version}.data/`` innehåller en underkatalog för varje icke-tom nyckel i installationsschemat som inte redan har behandlats. Underkatalogens namn är ett index i en ordlista med installationssökvägar (t.ex. ``data``, ``scripts``, ``headers``, ``purelib``, ``platlib``).",
214746285:"Python-skript måste finnas i ``scripts`` och börja med exakt ``b'#!python'`` för att startprogram för skript ska skapas och ``#!python`` skrivas om vid installationen. De får ha valfri filändelse eller sakna filändelse. Katalogen ``scripts`` får endast innehålla vanliga filer.",
214746286:"``{distribution}-{version}.dist-info/METADATA`` är metadata i formatet Metadata version 1.1 eller senare.",
214746287:"``{distribution}-{version}.dist-info/WHEEL`` innehåller metadata om själva arkivet i samma grundläggande nyckel: värde-format::",
214746288:"``Wheel-Version`` är versionsnumret för wheel-specifikationen.",
214746289:"``Generator`` är namnet på och eventuellt versionen av programvaran som skapade arkivet.",
214746290:"``Root-Is-Purelib`` är sant om arkivets översta katalog ska installeras i purelib. Annars ska roten installeras i platlib.",
214746291:"``Tag`` är wheel-filens expanderade kompatibilitetstaggar. I exemplet skulle filnamnet innehålla ``py2.py3-none-any``.",
214746292:"``Build`` är byggnumret och utelämnas om byggnummer saknas.",
214746293:"Ett installationsprogram för wheel bör varna om Wheel-Version är högre än den version det stöder och måste avbryta om huvudversionen i Wheel-Version är högre än den huvudversion det stöder.",
214746294:"Wheel är ett installationsformat som är avsett att fungera med flera Python-versioner och innehåller i allmänhet inga .pyc-filer.",
214746295:"Wheel innehåller varken setup.py eller setup.cfg.",
214746296:"Den här versionen av wheel-specifikationen bygger på installationsschemana i distutils och definierar inte hur filer installeras på andra platser. Strukturen omfattar alla funktioner som de befintliga binärformaten wininst och egg erbjuder, och ytterligare funktioner.",
214746297:"Katalogen .dist-info",
214746298:"Wheel-filernas .dist-info-kataloger innehåller minst METADATA, WHEEL och RECORD.",
214746299:"METADATA innehåller paketets metadata i samma format som PKG-INFO i roten av källkodsdistributioner (sdists).",
214746300:"WHEEL innehåller wheel-metadata som är specifika för ett bygge av paketet.",
214746301:"RECORD är en lista över (nästan) alla filer i wheel-arkivet och deras säkra kontrollsummor. Till skillnad från PEP 376 måste varje fil utom RECORD, som inte kan innehålla en kontrollsumma för sig själv, ha en angiven kontrollsumma. Kontrollsummans algoritm måste vara sha256 eller bättre. I synnerhet är md5 och sha1 inte tillåtna.",
214746302:"PEP 376:s INSTALLER och REQUESTED ingår inte i arkivet.",
214746303:"RECORD.jws och RECORD.p7s är föråldrade. Där de fortfarande används nämns varken RECORD.jws eller RECORD.p7s i RECORD. Byggbakändar och andra verktyg får inte längre lägga till dem i wheel-filer. Installationsprogram bör känna till att filerna fortfarande kan ingå i vissa wheel-filer.",
214746304:"Vid uppackningen kontrollerar installationsprogram för wheel alla kontrollsummor i RECORD mot filernas innehåll. Förutom för RECORD, RECORD.jws och RECORD.p7s misslyckas installationen om någon fil i arkivet saknas i RECORD eller har fel kontrollsumma där.",
214746305:"Underkataloger i :file:`.dist-info/`",
214746306:"Underkataloger i :file:`.dist-info/` är reserverade för framtida bruk. Följande namn på underkataloger i :file:`.dist-info/` är reserverade för särskilda ändamål:",
214746307:"Underkatalogens namn",
214746308:"PEP / standard",
214746309:"``licenses``",
214746310:":pep:`639`",
214746311:"``license_files``",
214746312:"``LICENSES``",
214746313:"`REUSE-licensramverket <https://reuse.software>`__",
214746314:"``sboms``",
214746315:":pep:`770`",
214746316:"Katalogen :file:`.dist-info/licenses/`",
214746317:"Om metadataversionen är 2.4 eller högre och ett eller flera fält av typen ``License-File`` anges, MÅSTE katalogen :file:`.dist-info/` innehålla en underkatalog :file:`licenses/`. Den MÅSTE innehålla filerna som anges i fälten ``License-File`` i filen :file:`METADATA` på respektive sökväg relativt katalogen :file:`licenses/`.",
214746318:"Katalogen :file:`.dist-info/sboms/`",
214746319:"Alla filer i katalogen :file:`.dist-info/sboms/` MÅSTE vara filer med programvaruförteckningar (SBOM) som beskriver programvaran i distributionsarkivet.",
214746320:"Katalogen .data",
214746321:"Alla filer som normalt inte installeras i site-packages placeras i katalogen .data, som namnges som .dist-info-katalogen men med ändelsen .data/::",
214746322:"Katalogen .data innehåller underkataloger med skript, headerfiler, dokumentation och så vidare från distributionen. Vid installationen flyttas underkatalogernas innehåll till sina målsökvägar.",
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
