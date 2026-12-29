from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-attestations-review-20261229';out.mkdir(exist_ok=True)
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
214747096:"Januari 2025: Första versionen",
214747097:"Mars 2026: Behandla blanksteg som bokstavliga tecken",
214747100:"Attesteringar som lagras på indexservern",
214747101:"Specifikationen definierades ursprungligen i :pep:`740`.",
214747102:":pep:`740` innehåller ändringar av index-API:erna för HTML och JSON. Ändringarna dokumenteras i :ref:`simple-repository-api` under :ref:`simple-repository-api-base` och :ref:`json-serialization`.",
214747103:"Ändringar av uppladdningspunkten",
214747104:"Det ”äldre” uppladdnings-API:et är inte standardiserat. Se `PyPIs dokumentation för uppladdnings-API:et <https://docs.pypi.org/api/upload/>`_ för hur attesteringar laddas upp.",
214747105:"Attesteringsobjekt",
214747106:"Ett attesteringsobjekt är ett JSON-objekt med flera obligatoriska nycklar. Program eller signerare får inkludera ytterligare nycklar så länge alla uttryckligen angivna nycklar finns med. Attesteringsobjektets obligatoriska struktur visas nedan som pseudokod.",
214747107:"En fullständig datamodell för varje objekt i ``transparency_entries`` finns i :ref:`appendix`. Attesteringsobjekt BÖR innehålla en eller flera poster från en transparenslogg och FÅR innehålla ytterligare nycklar för andra källor till signerade tidsangivelser, till exempel en tidsstämplingsutfärdare enligt :rfc:`3161` eller en `Roughtime <https://blog.cloudflare.com/roughtime>`__-server.",
214747108:"Attesteringsobjekt har versionsnummer. Den här PEP:en anger version 1. Varje version är knuten till en enda kryptografisk uppsättning algoritmer för att begränsa onödig kryptografisk flexibilitet. I version 1 består uppsättningen av följande:",
214747109:"Certifikaten anges som X.509-certifikat och följer profilen i :rfc:`5280`.",
214747110:"Algoritmen för meddelandesignaturer är ECDSA med kurvan P-256 för publika nycklar och SHA-256 som kryptografisk hashfunktion.",
214747111:"Framtida PEP:ar kan ändra algoritmuppsättningen och attesteringsobjektets övergripande struktur genom att välja ett nytt versionsnummer.",
214747112:"Generering av attesteringspåstående och signatur",
214747113:"*Attesteringspåståendet* är det faktiska påstående som signeras kryptografiskt i attesteringsobjektet, alltså ``envelope.statement``.",
214747114:"Attesteringspåståendet kodas som ett `in-toto Statement-objekt i version 1 <https://github.com/in-toto/attestation/blob/v1.0/spec/v1.0/statement.md>`__, i JSON-form. När påståendet serialiseras behandlas det som en ogenomskinlig binär datamängd, vilket gör kanonisering onödig.",
214747115:"Utöver att vara ett in-toto-påstående i version 1 omfattas attesteringspåståendet av följande begränsningar:",
214747116:"In-toto-fältet ``subject`` MÅSTE innehålla exakt ett subjekt.",
214747117:"``subject[0].name`` är distributionens filnamn, som MÅSTE vara ett giltigt filnamn för en :ref:`källkodsdistribution <source-distribution-format>` eller en :ref:`wheel-distribution <binary-distribution-format>`.",
214747118:"``subject[0].digest`` MÅSTE innehålla ett SHA-256-hashvärde. Andra hashvärden FÅR finnas. Hashvärdena MÅSTE anges som hexadecimala strängar.",
214747119:"Följande värden för ``predicateType`` stöds:",
214747120:"`SLSA-proveniens <https://slsa.dev/provenance/v1>`__: ``https://slsa.dev/provenance/v1``",
214747121:"`PyPI-publiceringsattestering <https://docs.pypi.org/attestations/publish/v1>`__: ``https://docs.pypi.org/attestations/publish/v1``",
214747122:"Signaturen för detta påstående skapas med `DSSE-signaturprotokollet i version 1 <https://github.com/secure-systems-lab/dsse/blob/v1.0.0/protocol.md>`__, med ``PAYLOAD_TYPE`` satt till ``application/vnd.in-toto+json`` och ``PAYLOAD_BODY`` satt till påståendet ovan kodat i JSON. Inget annat värde för ``PAYLOAD_TYPE`` är tillåtet.",
214747123:"Proveniensobjekt",
214747124:"Indexservern tillhandahåller uppladdade attesteringar tillsammans med metadata som kan underlätta verifieringen, i form av JSON-serialiserade objekt.",
214747125:"Dessa *proveniensobjekt* blir tillgängliga via både Simple Index och det JSON-baserade Simple API som beskrivs ovan och får följande struktur:",
214747126:"eller som pseudokod:",
214747127:"``version`` är ``1``. Proveniensobjekt har versionsnummer precis som attesteringsobjekt, och den här PEP:en definierar endast version ``1``.",
214747128:"``attestation_bundles`` är en **obligatorisk** JSON-matris som innehåller en eller flera ”samlingar” av attesteringar. Varje samling motsvarar en signeringsidentitet, till exempel en identitet för betrodd publicering, och innehåller ett eller flera attesteringsobjekt.",
214747129:"Som anges i modellen ``Publisher`` är varje objekt av typen ``AttestationBundle.publisher`` specifikt för sin betrodda publicerare men måste minst innehålla följande:",
214747130:"En nyckel ``kind``, som MÅSTE vara en JSON-sträng som entydigt identifierar typen av betrodd publicerare.",
214747131:"En nyckel ``claims``, som MÅSTE vara ett JSON-objekt med eventuella kontextspecifika påståenden som indexservern behöll vid autentiseringen av den betrodda publiceraren.",
214747132:"Alla andra nycklar i publicerarobjektet är specifika för publiceraren.",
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
