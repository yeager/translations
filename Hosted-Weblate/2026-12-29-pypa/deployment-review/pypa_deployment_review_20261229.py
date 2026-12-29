from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'pypa-deployment-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
translations={
214744190:'`Pynsist <https://pypi.org/project/pynsist>`__ är ett verktyg som samlar Python-program och Python-tolken i ett enda installationsprogram baserat på NSIS. Oftast behöver du bara välja en version av Python-tolken och ange programmets beroenden för att paketera det. Verktyget hämtar den angivna Python-tolken för Windows och paketerar den tillsammans med alla beroenden i en körbar installationsfil för Windows.',
214744191:'Det installerade programmet kan startas från en genväg som installationsprogrammet lägger till i Start-menyn. Det använder en Python-tolk som installerats i programmets katalog och är oberoende av andra Python-installationer på datorn.',
214744192:'En stor fördel med Pynsist är att Windows-paketen kan byggas på Linux. I :any:`dokumentationen <pynsist:index>` finns flera exempel för olika slags program, både konsolprogram och program med grafiskt gränssnitt. Verktyget ges ut under MIT-licensen.',
214744195:'`py2exe <https://pypi.org/project/py2exe/>`__ är ett tillägg till distutils som kan bygga fristående körbara Windows-program (32- och 64-bitars) från Python-skript. De Python-versioner som ingår i den officiella utvecklingscykeln stöds, se `Status of Python branches`__. py2exe kan bygga körbara konsolprogram och program med grafiskt Windows-gränssnitt. Det kan fungera att bygga Windows-tjänster och DLL-/EXE-baserade COM-servrar, men det stöds inte aktivt. Tillägget till distutils ges ut under MIT-licensen och Mozilla Public License 2.0.',
214744198:'`py2app <https://pypi.org/project/py2app/>`__ är ett kommando i setuptools som skapar fristående macOS-programbundlar och insticksmoduler från Python-skript. Observera att du MÅSTE använda py2app på macOS för att bygga program. Det kan inte skapa Mac-program på andra plattformar. py2app ges ut under MIT-licensen.',
214744200:'pex',
214744201:'`pex <https://pypi.org/project/pex/>`__ är ett bibliotek som skapar .pex-filer (Python EXecutable), körbara Python-miljöer i likhet med virtuella miljöer. pex bygger vidare på idéerna i :pep:`441` och gör distribution av Python-program lika enkel som att använda cp. Pex-filer kan till och med innehålla flera plattformsspecifika Python-distributioner, vilket innebär att en enda pex-fil kan fungera på både Linux och macOS. pex ges ut under Apache License 2.0.',
214744224:'PyPI och verktyg för Python-paketering som :ref:`pip` är de främsta sätten att distribuera Python-paket, men paketen görs ofta också tillgängliga i andra paketeringssystem. Dessa ompaketeringar kallas gemensamt *nedströms* paketering (ditt eget arbete kallas *uppströms* paketering) och omfattar bland annat Linux-distributioner, Conda, Homebrew och MacPorts. De syftar i allmänhet till att ge bättre stöd för användningsfall som enbart verktygen för Python-paketering inte kan hantera, till exempel inbyggd integration med ett visst operativsystem eller säkerställd kompatibilitet med specifika versioner av annan programvara än Python.',
214744225:'Den här diskussionen försöker förklara hur nedströmspaketering vanligtvis går till och vilka ytterligare utmaningar nedströmspaketerare brukar möta. Den ger några frivilliga riktlinjer som projektens underhållare kan välja att följa för att göra nedströmspaketeringen *betydligt* enklare, utan att orsaka några större underhållsproblem för uppströmsprojektet. Förslaget är inte en allt-eller-inget-lösning. Allt uppströmsunderhållarna kan göra är till hjälp, även om det bara är en liten del. Nedströmsunderhållare är också villiga att ta fram korrigeringar för att lösa problemen. Det kan vara till stor hjälp att få dessa korrigeringar införda, eftersom olika nedströmsprojekt då slipper bära med sig och ständigt basera om samma korrigeringar. Det minskar också risken för att olika lösningar på samma problem tillämpas.',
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
