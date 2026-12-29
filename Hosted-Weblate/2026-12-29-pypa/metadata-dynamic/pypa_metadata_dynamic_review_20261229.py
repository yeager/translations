from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-metadata-dynamic-review-20261229';out.mkdir(exist_ok=True)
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
214746508:"Lade till formatbegränsningar från :ref:`namnformatet <name-format>`.",
214746509:"Distributionens namn. Namnfältet är den primära identifieraren för en distribution. Det måste följa :ref:`specifikationen för namnformat <name-format>`.",
214746510:"Vid jämförelser bör namnen :ref:`normaliseras <name-normalization>` innan de jämförs.",
214746512:"En sträng som innehåller distributionens versionsnummer. Fältet måste följa formatet i :ref:`specifikationen för versionsangivelser <version-specifiers>`.",
214746513:"Dynamic (kan användas flera gånger)",
214746514:"Ett fält som kan användas flera gånger och som finns i källkodsdistributionen (sdist) och även är markerat som ``Dynamic`` får endast kompletteras med värden i en wheel-fil som byggs från den. Tidigare ignorerades alla fält som angavs i Dynamic i en sdist.",
214746515:"En sträng som innehåller namnet på ett annat kärnmetadatafält. Fältnamnen ``Name``, ``Version`` och ``Metadata-Version`` får inte anges i det här fältet.",
214746516:"När fältet förekommer i metadata för en källkodsdistribution gäller följande regler:",
214746517:"Om ett fält *inte* är markerat som ``Dynamic`` MÅSTE fältets värde i varje wheel-fil som byggs från källkodsdistributionen överensstämma med värdet där. Om fältet saknas i källkodsdistributionen och inte är markerat som ``Dynamic`` FÅR det INTE finnas i wheel-filen.",
214746518:"Om ett fält som används en enda gång är markerat som ``Dynamic`` får det innehålla valfritt giltigt värde i en wheel-fil som byggs från källkodsdistributionen. Det får även saknas helt.",
214746519:"Om ett fält som kan användas flera gånger finns i källkodsdistributionen och är markerat som ``Dynamic`` MÅSTE en wheel-fil som byggs från den innehålla de värden som finns där. Wheel-filen FÅR lägga till fler värden, men FÅR INTE ta bort, ändra ordningen på eller ändra befintliga värden.",
214746520:"Om källkodsdistributionens metadataversion är äldre än 2.2 bör alla fält behandlas som om de angavs med ``Dynamic``. Det finns då inga särskilda begränsningar för metadata i wheel-filer som byggs från källkodsdistributionen.",
214746521:"I alla andra sammanhang än källkodsdistributioner är ``Dynamic`` enbart information. Det anger att fältets värde beräknades när wheel-filen byggdes och kan skilja sig från värdet i källkodsdistributionen eller i projektets andra wheel-filer.",
214746522:"Observera särskilt att om du har fått en förbyggd wheel-fil kan du inte utgå från att ett fält som inte är markerat som ``Dynamic`` har samma värde i andra wheel-filer. Vissa wheel-filer byggs inte direkt från källkodsdistributionen utan skapas genom att befintliga wheel-filer ändras. Verktyget ``auditwheel`` gör till exempel detta och används ofta när wheel-filer byggs för PyPI. Sådana ändringar *kan* omfatta ändringar av metadata, även metadata som inte är dynamiska. På samma sätt kan du, om du har en källkodsdistribution och en wheel-fil som du inte själv byggt från den, inte utgå från att wheel-filens metadata överensstämmer med källkodsdistributionens, även om fältet inte är markerat som ``Dynamic``.",
214746523:"Den fullständiga innebörden av ``Dynamic`` beskrivs i :pep:`643`.",
214746524:"Platform (kan användas flera gånger)",
214746525:"En plattformsangivelse som beskriver ett operativsystem som distributionen stöder och som inte finns bland Trove-klassificeringarna under ”Operating System”. Se ”Classifier” nedan.",
214746526:"Exempel::",
214746527:"Supported-Platform (kan användas flera gånger)",
214746528:"Binärdistributioner som innehåller en PKG-INFO-fil använder fältet Supported-Platform i sina metadata för att ange det operativsystem och den CPU som binärdistributionen kompilerades för. Innebörden av fältet Supported-Platform anges inte i denna PEP.",
214746530:"En sammanfattning på en rad av vad distributionen gör.",
214746531:"Det här fältet kan i stället anges i meddelandetexten.",
214746532:"En längre beskrivning av distributionen som kan sträcka sig över flera stycken. Program som hanterar metadata bör inte förutsätta någon maximal storlek på det här fältet, även om man inte bör lägga hela sin handbok i beskrivningen.",
214746533:"Innehållet i det här fältet kan skrivas med reStructuredText-märkning [1]_. För program som arbetar med metadata är stödet för märkning valfritt. De kan också visa fältets innehåll som det är. Därför bör författare använda märkningen sparsamt.",
214746534:"För att stödja tomma rader och indragna rader i RFC 822-formatet måste varje CRLF-tecken följas av sju blanksteg och ett lodstreck (\"|\"). Beskrivningsfältet kodas därmed till ett vikt fält som kan tolkas av en RFC822-tolk [2]_.",
214746535:"Kodningen innebär att varje förekomst av CRLF följt av sju blanksteg och ett lodstreck måste ersättas med ett enda CRLF när fältet viks ut av en RFC822-läsare.",
214746536:"Alternativt kan distributionens beskrivning anges i meddelandetexten, alltså efter en helt tom rad som följer på meddelandehuvudena, utan indrag eller annan särskild formatering.",
214746537:"Description-Content-Type",
214746538:"En sträng som anger vilken märkningssyntax som används i distributionens beskrivning, om någon, så att verktyg kan återge beskrivningen på rätt sätt.",
214746539:"Historiskt stödde PyPI beskrivningar i klartext och `reStructuredText (reST) <https://docutils.sourceforge.io/docs/ref/rst/restructuredtext.html>`_, och kunde återge reST som HTML. Det är dock vanligt att distributionsförfattare skriver beskrivningen i `Markdown <https://daringfireball.net/projects/markdown/>`_ (:rfc:`7763`), eftersom många kodvärdar återger README-filer i Markdown och författarna återanvände filen som beskrivning. PyPI kände inte igen formatet och kunde därför inte återge beskrivningen korrekt. Många paket på PyPI fick därmed dåligt återgivna beskrivningar när Markdown visades som klartext eller, ännu värre, man försökte återge det som reST. Det här fältet låter författaren ange beskrivningens format, vilket ger PyPI och andra verktyg möjlighet att återge Markdown och andra format.",
214746540:"Fältets format är detsamma som för HTTP-huvudet ``Content-Type`` (se `RFC 1341 <https://www.w3.org/Protocols/rfc1341/4_Content-Type.html>`_). Det innebär kortfattat att det har en del med ``type/subtype`` och därefter kan ha ett antal parametrar:",
214746541:"Format::",
214746542:"Delen ``type/subtype`` har bara några få tillåtna värden:",
214746543:"``text/plain``",
214746544:"``text/x-rst``",
214746545:"``text/markdown``",
214746546:"Parametern ``charset`` kan användas för att ange beskrivningens teckenkodning. Det enda tillåtna värdet är ``UTF-8``. Om parametern utelämnas antas värdet vara ``UTF-8``.",
214746547:"Andra parametrar kan vara specifika för den valda undertypen. För undertypen ``markdown`` finns till exempel den valfria parametern ``variant``, som anger vilken Markdown-variant som används. Standardvärdet är ``GFM`` om inget anges. För närvarande känns två varianter igen:",
214746548:"``GFM`` för :rfc:`GitHub-anpassad Markdown <7764#section-3.2>`",
214746549:"``CommonMark`` för :rfc:`CommonMark <7764#section-3.5>`",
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
