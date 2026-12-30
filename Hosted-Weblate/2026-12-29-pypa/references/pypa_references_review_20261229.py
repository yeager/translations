from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-references-review-20261229';out.mkdir(exist_ok=True)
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
214748331:"``== 3.1.*``: alla versioner som börjar med 3.1. Likvärdigt med villkoret för kompatibel utgåva ``~=3.1.0``.",
214748332:"``~=3.1.0, != 3.1.3``: version 3.1.0 eller senare, men inte version 3.1.3 och inte version 3.2.0 eller senare.",
214748333:"Direkta referenser",
214748334:"Vissa automatiserade verktyg kan tillåta en direkt referens som alternativ till en vanlig versionsangivelse. En direkt referens består av angivelsen ``@`` och en uttrycklig URL.",
214748335:"Om direkta referenser är lämpliga beror på versionsangivelsens användningsfall. Automatiserade verktyg BÖR åtminstone varna och FÅR helt avvisa olämpligt använda direkta referenser.",
214748336:"Offentliga indexservrar BÖR INTE tillåta direkta referenser i uppladdade distributioner. Direkta referenser är avsedda som ett verktyg för programvaruintegratörer snarare än publicister.",
214748338:"Ett lokalt källarkiv kan till exempel refereras direkt::",
214748339:"Alternativt kan ett förbyggt arkiv också refereras::",
214748340:"Alla direkta referenser som inte avser en lokal fil-URL BÖR ange en säker transportmekanism, till exempel ``https``, OCH inkludera ett förväntat hashvärde i URL:en för verifiering. Om en direkt referens anges utan hashinformation, med hashinformation som verktyget inte förstår eller med en hashalgoritm som verktyget anser vara för svag för att lita på, BÖR automatiserade verktyg åtminstone utfärda en varning och FÅR vägra förlita sig på URL:en. Om en sådan direkt referens dessutom använder en osäker transport BÖR automatiserade verktyg INTE förlita sig på URL:en.",
214748341:"Det REKOMMENDERAS att endast hashvärden som ovillkorligen tillhandahålls av den senaste versionen av standardbibliotekets modul :py:mod:`hashlib` används för källarkiv. När detta skrivs består listan av ``'md5'``, ``'sha1'``, ``'sha224'``, ``'sha256'``, ``'sha384'`` och ``'sha512'``.",
214748342:"För referenser till källarkiv och wheel-arkiv kan ett förväntat hashvärde anges genom att posten ``<hash-algorithm>=<expected-hash>`` inkluderas i URL-fragmentet.",
214748343:"För versionshanteringsreferenser BÖR schemat ``VCS+protocol`` användas för att identifiera både versionshanteringssystemet och den säkra transporten. Ett versionshanteringssystem med hashbaserade incheckningsidentifierare BÖR användas. Automatiserade verktyg FÅR utelämna varningar om saknade hashvärden för system som inte tillhandahåller sådana identifierare.",
214748344:"För att hantera versionshanteringssystem som inte stöder direkta referenser till incheckningar eller taggar i URL:en kan informationen läggas till sist i URL:en med notationerna ``@<commit-hash>`` eller ``@<tag>#<commit-hash>``.",
214748345:"Detta är *inte riktigt* samma sak som den befintliga VCS-notation som pip stöder. För det första flyttas distributionsnamnet till början i stället för att ingå i URL:en. För det andra inkluderas incheckningens hashvärde även när hämtningen utgår från en tagg. Därmed uppfylls kravet ovan att *varje* länk ska innehålla ett hashvärde för att försvåra förfalskning. Att skapa ett skadligt förråd med en viss tagg är enkelt, medan ett med ett visst *hashvärde* är svårare.",
214748346:"Exempel på fjärr-URL:er::",
214748347:"Fil-URL:er",
214748348:"Fil-URL:er har formen ``file://<host>/<path>``. Om ``<host>`` utelämnas antas värdet vara ``localhost``. Även om ``<host>`` utelämnas MÅSTE det tredje snedstrecket finnas kvar. ``<path>`` anger sökvägen till filen som ska nås i filsystemet.",
214748349:"På de olika \\*nix-operativsystemen får ``<host>`` endast utelämnas eller anges som ``localhost`` eller ett annat fullständigt domännamn som den aktuella datorn anser motsvara den egna värden. På \\*nix kan schemat ``file://`` alltså bara användas för att nå sökvägar på den lokala datorn.",
214748350:"På Windows bör filformatet vid behov innehålla enhetsbokstaven som del av ``<path>``, till exempel ``file:///c:/path/to/a/file``. Till skillnad från på \\*nix får parametern ``<host>`` på Windows ange en fil på en nätverksutdelning. Sökvägen ``\\\\machine\\volume\\file`` blir alltså följande ``file://``-URL: ``file://machine/volume/file``. Mer information om ``file://``-URL:er i Windows finns hos `MSDN <https://web.archive.org/web/20130321051043/http://blogs.msdn.com/b/ie/archive/2006/12/06/file-uris-in-windows.aspx>`_.",
214748351:"Sammanfattning av skillnader från pkg_resources.parse_version",
214748352:"Obs! Jämförelsen gäller ``pkg_resources.parse_version`` som funktionen såg ut när :pep:`440` skrevs. Efter att PEP:en godkändes införde setuptools 6.0 och senare det beteende som beskrivs här.",
214748353:"Lokala versioner sorteras olika. Enligt denna specifikation ska de sorteras som större än samma version utan lokal version, medan ``pkg_resources.parse_version`` betraktar den lokala versionen som en förutgåvemarkör.",
214748354:"Denna specifikation begränsar avsiktligt syntaxen för en giltig version, medan ``pkg_resources.parse_version`` försöker ge *varje* godtycklig sträng någon betydelse.",
214748355:"``pkg_resources.parse_version`` tillåter godtyckligt djupt nästlade versionsbeteckningar som ``1.0.dev1.post1.dev5``. Denna specifikation tillåter däremot bara en av varje typ och kräver en viss ordning.",
214748356:"Bilaga: Tolkning av versionssträngar med reguljära uttryck",
214748357:"Som tidigare nämnts i avsnittet :ref:`public-version-identifiers` BÖR publicerade versionsidentifierare använda det kanoniska formatet. Detta avsnitt innehåller reguljära uttryck för att testa om en version redan har den formen och, om inte, extrahera de olika komponenterna för efterföljande normalisering.",
214748358:"För att testa om en versionsidentifierare har det kanoniska formatet kan du använda följande funktion:",
214748359:"För att extrahera komponenterna i en versionsidentifierare används följande reguljära uttryck, enligt projektet `packaging <https://github.com/pypa/packaging>`_:",
214748360:"Augusti 2014: Denna specifikation godkändes genom :pep:`440`.",
214748361:"Maj 2025: Förtydligande att utvecklingsutgåvor behandlas som en form av förutgåva.",
214748362:"November 2025: Förtydligande att godtycklig likhet inte skiljer mellan stora och små bokstäver.",
214748363:"Januari 2026: Användning av epoker avråddes.",
214748364:"Virtuella Python-miljöer",
214748365:"För Python 3.3 och senare införde :pep:`405` stöd i tolken för begreppet virtuella Python-miljöer. Varje virtuell miljö har en egen Python-binärfil, vilket gör det möjligt att skapa miljöer med olika Python-versioner, och kan ha en egen uppsättning installerade Python-paket i sina site-kataloger. Den delar dock standardbiblioteket med den grundläggande Python-installationen. Begreppet fanns redan före uppdateringen, men tidigare saknades en standardiserad mekanism för att deklarera eller upptäcka miljöerna.",
214748366:"Identifiering av virtuella miljöer vid körning",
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
