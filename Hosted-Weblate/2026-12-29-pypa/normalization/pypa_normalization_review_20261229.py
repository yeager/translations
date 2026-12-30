from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-normalization-review-20261229';out.mkdir(exist_ok=True)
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
214748191:"Se diskussionen [placeholder] för mer information.".replace("[placeholder]","`Discouraging use of epoch segments in versions <https://discuss.python.org/t/discouraging-use-of-epoch-segments-in-versions/105811>`__"),
214748192:"Normalisering",
214748193:"För att behålla bättre kompatibilitet med befintliga versioner finns ett antal ”alternativa” syntaxer som MÅSTE beaktas när versioner tolkas. Syntaxerna MÅSTE beaktas vid tolkningen, men bör ”normaliseras” till standardsyntaxen som definieras ovan.",
214748194:"Skillnad mellan stora och små bokstäver",
214748195:"Alla ASCII-bokstäver bör tolkas utan hänsyn till skiftläge i en version och normalformen använder gemener. Därmed normaliseras exempelvis ``1.1RC1`` till ``1.1rc1``.",
214748196:"Normalisering av heltal",
214748197:"Alla heltal tolkas med den inbyggda funktionen ``int()`` och normaliseras till resultatets strängform. Heltalet ``00`` normaliseras därför till ``0``, medan ``09000`` blir ``9000``. Detta gäller inte heltal i ett alfanumeriskt segment i en lokal version, till exempel ``1.0+foo0100``, som redan är i normalform.",
214748198:"Avgränsare för förutgåvor",
214748199:"Förutgåvor bör tillåta ``.``, ``-`` eller ``_`` som avgränsare mellan utgåvesegmentet och förutgåvesegmentet. Normalformen saknar avgränsare. Exempelvis normaliseras ``1.1.a1`` och ``1.1-a1`` till ``1.1a1``. En avgränsare bör också tillåtas mellan förutgåvebeteckningen och siffran. Då normaliseras exempelvis ``1.0a.1`` till ``1.0a1``.",
214748200:"Stavning av förutgåvor",
214748201:"För förutgåvor tillåts även stavningarna ``alpha``, ``beta``, ``c``, ``pre`` och ``preview`` för respektive ``a``, ``b``, ``rc``, ``rc`` och ``rc``. Exempelvis normaliseras ``1.1alpha1``, ``1.1beta2`` och ``1.1c3`` till ``1.1a1``, ``1.1b2`` respektive ``1.1rc3``. De alternativa stavningarna bör alltid betraktas som likvärdiga med sina normalformer.",
214748202:"Underförstått nummer för förutgåvor",
214748203:"Förutgåvor får sakna sifferdelen, som då implicit antas vara ``0``. Normalformen anger ``0`` uttryckligen. Exempelvis normaliseras ``1.2a`` till ``1.2a0``.",
214748204:"Avgränsare för efterutgåvor",
214748205:"Efterutgåvor tillåter ``.``, ``-`` eller ``_`` som avgränsare och får även sakna avgränsare. Normalformen använder ``.``. Exempelvis normaliseras ``1.2-post2`` och ``1.2post2`` till ``1.2.post2``. Liksom för förutgåvor tillåts en valfri avgränsare mellan efterutgåvans beteckning och siffran. Då normaliseras exempelvis ``1.2.post-2`` till ``1.2.post2``.",
214748206:"Stavning av efterutgåvor",
214748207:"Efterutgåvor tillåter även stavningarna ``rev`` och ``r``. Exempelvis normaliseras ``1.0-r4`` till ``1.0.post4``. Liksom för förutgåvor bör de alternativa stavningarna betraktas som likvärdiga med normalformerna.",
214748208:"Underförstått nummer för efterutgåvor",
214748209:"Efterutgåvor får sakna sifferdelen, som då implicit antas vara ``0``. Normalformen anger ``0`` uttryckligen. Exempelvis normaliseras ``1.2.post`` till ``1.2.post0``.",
214748210:"Underförstådda efterutgåvor",
214748211:"Efterutgåvor får helt utelämna beteckningen ``post``. I den formen MÅSTE avgränsaren vara ``-`` och ingen annan form är tillåten. Exempelvis kan ``1.0-1`` normaliseras till ``1.0.post1``. Denna normalisering FÅR INTE kombineras med regeln om underförstått nummer för efterutgåvor. Med andra ord är ``1.0-`` *inte* en giltig version och normaliseras *inte* till ``1.0.post0``.",
214748212:"Avgränsare för utvecklingsutgåvor",
214748213:"Utvecklingsutgåvor tillåter ``.``, ``-`` eller ``_`` som avgränsare och får även sakna avgränsare. Normalformen använder ``.``. Exempelvis normaliseras ``1.2-dev2`` och ``1.2dev2`` till ``1.2.dev2``.",
214748214:"Underförstått nummer för utvecklingsutgåvor",
214748215:"Utvecklingsutgåvor får sakna sifferdelen, som då implicit antas vara ``0``. Normalformen anger ``0`` uttryckligen. Exempelvis normaliseras ``1.2.dev`` till ``1.2.dev0``.",
214748216:"Lokala versionssegment",
214748217:"I en lokal version får segmenten skiljas åt med ``-`` och ``_`` utöver ``.``. Normalformen använder tecknet ``.``. Exempelvis normaliseras ``1.0+ubuntu-1`` till ``1.0+ubuntu.1``.",
214748218:"Inledande tecken v",
214748219:"För att stödja den vanliga versionsbeteckningen ``v1.0`` får versioner föregås av ett enda bokstavligt tecken ``v``. Tecknet MÅSTE ignoreras i alla sammanhang och bör utelämnas från alla normaliserade former av versionen. Samma version med och utan ``v`` betraktas som likvärdig.",
214748220:"Inledande och avslutande blanktecken",
214748221:"Inledande och avslutande blanktecken måste ignoreras utan varning och tas bort från alla normaliserade former av en version. Detta omfattar ``\" \"``, ``\\t``, ``\\n``, ``\\r``, ``\\f`` och ``\\v``. Därmed hanteras oavsiktliga blanktecken på ett rimligt sätt, till exempel när en version som ``1.0\\n`` normaliseras till ``1.0``.",
214748222:"Exempel på versionssystem som följer specifikationen",
214748223:"Det standardiserade versionssystemet är utformat för att omfatta många sätt att identifiera versioner i offentliga och privata Python-projekt. I praktiken skulle ett enskilt projekt som utnyttjar systemets fulla flexibilitet göra det svårt för människor att avgöra versionernas inbördes ordning, även om reglerna ovan säkerställer att alla verktyg som följer dem ordnar versionerna konsekvent.",
214748224:"Följande exempel visar ett litet urval av hur projekt kan välja att identifiera sina utgåvor och samtidigt göra det enkelt för både människor och automatiserade verktyg att avgöra vilken som är den ”senaste utgåvan” och den ”senaste stabila utgåvan”.",
214748225:"Enkel versionsnumrering med \"major.minor\"::",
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
