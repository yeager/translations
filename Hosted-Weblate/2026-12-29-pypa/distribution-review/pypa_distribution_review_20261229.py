from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-distribution-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744176:'Fel: Things You Should Know About Python',
214744177:'Rätt: Things you should know about Python',
214744179:'Skriv ut talen ett till nio med bokstäver i löptext. Använd siffror för andra tal och för tal i tabeller.',
221170026:'Specifikationer för Python-paketering',
214744204:'Ordet ”paket” används ofta om flera olika begrepp. Den här sidan förklarar skillnaden mellan två skilda men besläktade betydelser inom Python-paketering, ”distributionspaket” och ”importpaket”.',
214744205:'Vad är ett distributionspaket?',
214744206:'Ett distributionspaket är ett stycke programvara som går att installera. Oftast är det synonymt med ”projekt”. När du skriver ``pip install pkg`` eller anger ``dependencies = ["pkg"]`` i din ``pyproject.toml``, är ``pkg`` namnet på ett distributionspaket. När du söker på eller bläddrar i PyPI_, den mest kända centrala källan för installation av Python-bibliotek och verktyg, ser du en lista över distributionspaket. Termen ”distributionspaket” kan också syfta på en viss fil som innehåller en bestämd version av ett projekt.',
214744207:'Observera att ett ”distributionspaket” i Linux-världen, oftast förkortat till ”distro-paket” eller bara ”paket”, är något som tillhandahålls av systempakethanteraren i den aktuella `Linux-distributionen <distro_>`_. Det är en annan betydelse.',
214744208:'Vad är ett importpaket?',
214744209:'Ett importpaket är en Python-modul. När du skriver ``import pkg`` eller ``from pkg import func`` i din Python-kod är ``pkg`` alltså namnet på ett importpaket. Mer exakt är importpaket särskilda Python-moduler som kan innehålla undermoduler. Paketet ``numpy`` innehåller till exempel moduler som ``numpy.linalg`` och ``numpy.fft``. Vanligtvis är ett importpaket en katalog i filsystemet som innehåller moduler som ``.py``-filer och underpaket som underkataloger.',
214744210:'Du kan använda ett importpaket så snart du har installerat ett distributionspaket som tillhandahåller det.',
214744211:'Hur hänger distributionspaket och importpaket ihop?',
214744212:'Oftast tillhandahåller ett distributionspaket ett enda importpaket (eller en modul som inte är ett paket) med samma namn. Med ``pip install numpy`` kan du till exempel köra ``import numpy``.',
214744213:'Detta är dock bara en konvention. PyPI och andra paketindex *kräver inget samband* mellan namnet på ett distributionspaket och de importpaket som det tillhandahåller. Du kan därför inte blint installera PyPI-paketet ``foo`` om du ser ``import foo``. Då kan du installera ett paket som du inte avsåg att installera och som till och med kan vara skadligt.',
214744214:'Ett distributionspaket kan tillhandahålla ett importpaket med ett annat namn. Ett exempel är det populära bildbehandlingsbiblioteket Pillow_. Distributionspaketet heter ``Pillow`` men tillhandahåller importpaketet ``PIL``. Det finns historiska skäl till detta. Pillow började som en avknoppning av biblioteket PIL och behöll därför importnamnet ``PIL`` så att befintliga PIL-användare enkelt kunde byta till Pillow. Avknoppningar av befintliga bibliotek är en vanlig orsak till att distributionspaket och importpaket har olika namn.',
214744215:'På ett visst paketindex, som PyPI, måste distributionspaketens namn vara unika. För importpaket finns inget sådant krav. Flera distributionspaket kan tillhandahålla importpaket med samma namn. Även här är avknoppningar en vanlig orsak.',
214744216:'Omvänt kan ett distributionspaket tillhandahålla flera importpaket, även om det är mindre vanligt. Ett exempel är distributionspaketet attrs_, som tillhandahåller både importpaketet ``attrs`` med ett nyare API och importpaketet ``attr`` med ett äldre API som fortfarande stöds.',
214744217:'Hur skiljer sig namnen på distributionspaket och importpaket åt?',
214744218:'Importpaket bör ha giltiga Python-identifierare som namn (de :ref:`exakta reglerna <python:identifiers>` finns i Pythons dokumentation) [#non-identifier-mod-name]_. De använder bland annat understreck ``_`` som ordavskiljare, och namnen är skiftlägeskänsliga.',
214744219:'Distributionspaket kan däremot använda bindestreck ``-`` eller understreck ``_``. De kan också innehålla punkter ``.``, vilket ibland används för att paketera ett underpaket till ett :ref:`namnrymdspaket <packaging-namespace-packages>`. För de flesta ändamål är de okänsliga för skiftläge och för skillnaden mellan ``-`` och ``_``. Till exempel är ``pip install Awesome_Package`` och ``pip install awesome-package`` likvärdiga. De exakta reglerna finns i :ref:`specifikationen för namnormalisering <name-normalization>`.',
214744220:'Även om det är tekniskt möjligt att med :doc:`importlib <python:library/importlib>` importera paket eller moduler vars namn inte är giltiga Python-identifierare, är det ytterst ovanligt och avråds starkt.',
}
audit=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in translations.items():
 if t.startswith(('Fel. ','Rätt. ')):t=t.replace('. ',': ',1)
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json()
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
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[x['source']] and u['target']==[x['before']] and u['state']==x['state']
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
time.sleep(2)
for x in audit:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit))
