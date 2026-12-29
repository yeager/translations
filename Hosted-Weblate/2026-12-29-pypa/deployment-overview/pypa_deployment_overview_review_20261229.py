from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-deployment-overview-review-20261229';out.mkdir(exist_ok=True)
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
214746113:"Paket finns för att installeras eller *driftsättas*. Innan du paketerar något bör du därför ha svar på följande frågor om driftsättningen:",
214746114:"Vilka använder din programvara? Installeras den av andra utvecklare som utvecklar programvara, av driftpersonal i ett datacenter eller av en grupp med mindre programvarukunskap?",
214746115:"Är programvaran avsedd att köras på servrar, datorer, mobila klienter (telefoner, surfplattor med mera) eller inbäddad i särskilda enheter?",
214746116:"Installeras programvaran en i taget eller i stora omgångar vid driftsättning?",
214746117:"Paketering handlar om målmiljön och hur driftsättningen går till. Det finns många svar på frågorna ovan, och varje kombination av omständigheter har sina egna lösningar. Med den informationen som grund hjälper följande översikt dig att välja de paketeringstekniker som passar projektet bäst.",
214746118:"Paketera Python-bibliotek och verktyg",
214746119:"Du kanske har hört talas om PyPI, ``setup.py`` och ``wheel``-filer. Det är bara några av verktygen som Pythons ekosystem erbjuder för att distribuera Python-kod till utvecklare. Mer om dem finns i :doc:`guides/distributing-packages-using-setuptools`.",
214746120:"Följande paketeringsmetoder är avsedda för bibliotek och verktyg som används av en teknisk målgrupp i en utvecklingsmiljö. Om du söker sätt att paketera Python för en icke-teknisk målgrupp och/eller en produktionsmiljö kan du gå vidare till :ref:`packaging-applications`.",
214746121:"Python-moduler",
214746122:"En Python-fil kan distribueras och återanvändas om den bara är beroende av standardbiblioteket. Du behöver också se till att den är skriven för rätt Python-version och enbart använder standardbiblioteket.",
214746123:"Det här fungerar utmärkt för att dela enkla skript och kodavsnitt mellan personer som har kompatibla Python-versioner, exempelvis via e-post, Stack Overflow eller GitHub Gists. Även några hela Python-bibliotek erbjuder detta som ett alternativ, exempelvis :doc:`bottle.py <bottle:tutorial>` och :doc:`boltons <boltons:architecture>`.",
214746124:"Metoden fungerar dock inte lika bra för projekt som består av flera filer, behöver ytterligare bibliotek eller kräver en viss Python-version. Därför finns alternativen nedan.",
214746125:"Källdistributioner för Python",
214746126:"Om koden består av flera Python-filer är den vanligtvis organiserad i en katalogstruktur. Varje katalog med Python-filer kan utgöra ett :term:`importpaket <Import Package>`.",
214746127:"Eftersom paket består av flera filer är de svårare att distribuera. De flesta protokoll stöder bara överföring av en fil i taget (när klickade du senast på en länk som laddade ned flera filer?). Då är det lättare att få ofullständiga överföringar och svårare att garantera kodens integritet på destinationen.",
214746128:"Så länge koden enbart består av ren Python och du vet att driftsättningsmiljön stöder din Python-version kan du använda Pythons inbyggda paketeringsverktyg för att skapa ett *källbaserat* :term:`distributionspaket <Distribution Package>`, eller *sdist*.",
214746129:"Pythons *sdists* är komprimerade arkiv (``.tar.gz``-filer) som innehåller ett eller flera paket eller moduler. Om koden är ren Python och bara är beroende av andra Python-paket kan du läsa mer i specifikationen :ref:`source-distribution-format`.",
214746130:"Om du är beroende av kod eller paket utanför Python, exempelvis `libxml2 <https://en.wikipedia.org/wiki/Libxml2>`_ för `lxml <https://pypi.org/project/lxml/>`_ eller BLAS-bibliotek för `numpy <https://pypi.org/project/numpy>`_, behöver du använda formatet som beskrivs i nästa avsnitt. Det har också många fördelar för bibliotek i ren Python.",
214746131:"Python och PyPI stöder flera distributioner som tillhandahåller olika implementationer av samma paket. Exempelvis tillhandahåller den inflytelserika men numera inte underhållna `PIL-distributionen <https://pypi.org/project/PIL/>`_ paketet PIL, och det gör även `Pillow <https://pypi.org/project/Pillow/>`_, en aktivt underhållen förgrening av PIL.!",
214746132:"Den här egenskapen hos Python-paketering gör att Pillow kan ersätta PIL direkt genom att du bara ändrar projektets ``install_requires`` eller ``requirements.txt``.",
214746134:"En stor del av Pythons praktiska styrka kommer från dess förmåga att samverka med programvaruekosystemet, särskilt bibliotek skrivna i C, C++, Fortran, Rust och andra språk.",
214746135:"Alla utvecklare har inte rätt verktyg eller erfarenhet för att bygga komponenter skrivna i dessa kompilerade språk. Därför skapades :term:`Wheel`, ett paketformat för att distribuera bibliotek med kompilerade delar. Pythons paketinstallerare ``pip`` föredrar alltid wheel-paket eftersom installationen går snabbare. Även paket i ren Python fungerar därför bättre som wheel-paket.",
214746137:"Python och PyPI gör det enkelt att ladda upp både wheel-paket och sdists tillsammans. Följ bara handledningen :doc:`tutorials/packaging-projects`.",
214746138:"En sammanfattning av Pythons paketeringsmöjligheter för verktyg och bibliotek.",
214746139:"Pythons rekommenderade inbyggda paketeringstekniker för bibliotek och verktyg. Utdrag ur `The Packaging Gradient (2017) <https://www.youtube.com/watch?v=iLVNWfPWAC8>`_.",
214746140:"Paketera Python-applikationer",
214746141:"Hittills har vi bara diskuterat Pythons inbyggda distributionsverktyg. Av introduktionen kan du med rätta dra slutsatsen att dessa inbyggda metoder bara riktar sig till miljöer med Python och en målgrupp som vet hur man installerar Python-paket.",
214746142:"Med tanke på alla operativsystem, konfigurationer och användare är det bara när målgruppen är utvecklare som du tryggt kan göra det antagandet.",
214746143:"Pythons inbyggda paketering är främst avsedd för att distribuera återanvändbar kod, så kallade bibliotek, mellan utvecklare. Du kan bygga vidare på Pythons bibliotekspaketering för att distribuera **verktyg**, alltså enkla applikationer för utvecklare, med tekniker som :doc:`setuptools ingångspunkter <setuptools:userguide/entry_point>`.",
214746144:"Bibliotek är byggstenar och inte fullständiga applikationer. För att distribuera applikationer finns en helt ny värld av tekniker.",
214746145:"De följande avsnitten ordnar dessa alternativ för applikationspaketering efter deras beroenden av målmiljön, så att du kan välja rätt alternativ för ditt projekt.",
214746146:"Beroende av ett ramverk",
214746147:"Vissa typer av Python-applikationer, exempelvis backend för webbplatser och andra nätverkstjänster, är så vanliga att det finns ramverk för att utveckla och paketera dem. Andra typer, som dynamiska webbgränssnitt och mobila klienter, är så komplexa att ett ramverk blir mer än bara en bekvämlighet.",
214746148:"I alla dessa fall är det rimligt att arbeta baklänges med utgångspunkt i ramverkets sätt att paketera och driftsätta. Vissa ramverk innehåller ett driftsättningssystem som omsluter teknikerna som beskrivs i resten av guiden. Då bör du följa ramverkets paketeringsguide för att få en så enkel och tillförlitlig driftsättning i produktion som möjligt.",
214746149:"Om du undrar hur dessa plattformar och ramverk fungerar i praktiken kan du alltid läsa de senare avsnitten.",
214746150:"Tjänsteplattformar",
214746151:"Om du utvecklar för en `plattform som tjänst <https://en.wikipedia.org/wiki/Platform_as_a_service>`_ eller ”PaaS” bör du följa respektive plattforms paketeringsguide. Dessa plattformar sköter paketering och driftsättning så länge du följer deras mönster. De flesta program passar inte in i någon av dessa mallar, och därför finns alla andra alternativ nedan.",
214746152:"Om du utvecklar programvara som ska driftsättas på datorer du äger, på användarnas persondatorer eller i någon annan miljö kan du läsa vidare.",
214746153:"Webbläsare och mobilapplikationer",
214746154:"Pythons ständiga utveckling för språket till nya områden. Numera kan du skriva en mobilapp eller ett webbgränssnitt i Python. Även om språket är bekant är metoderna för paketering och driftsättning helt nya.",
214746155:"Om du planerar att publicera för dessa nya områden bör du undersöka följande ramverk och läsa deras paketeringsguider:",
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
