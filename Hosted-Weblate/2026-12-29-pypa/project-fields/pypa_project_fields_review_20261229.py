from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-project-fields-review-20261229';out.mkdir(exist_ok=True)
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
214745634:":ref:`Flit`,",
214745635:":ref:`Hatch`,",
214745636:":doc:`nox <nox:index>`,",
214745637:":ref:`PDM`,",
214745638:":ref:`Pipenv`,",
214745639:":ref:`Poetry`,",
214745640:":doc:`tox <tox:index>`.",
214745676:"Jämförelsen av projektnamn skiljer inte på stora och små bokstäver och betraktar godtyckligt långa följder av understreck, bindestreck och/eller punkter som likvärdiga. Om du till exempel registrerar ett projekt som heter ``cool-stuff`` kan användarna ladda ned det eller ange det som beroende med någon av följande stavningar: ``Cool-Stuff``, ``cool.stuff``, ``COOL_STUFF``, ``CoOl__-.-__sTuFF``.",
214745678:"Ange projektets version.",
214745679:"Mer komplicerade versionsangivelser som ``2020.0.0a1`` (för en alfaversion) är möjliga. Se :ref:`specifikationen <version-specifiers>` för fullständiga detaljer.",
214745680:"Det här fältet är obligatoriskt, men markeras ofta som dynamiskt med",
214745681:"Det gör det till exempel möjligt att hämta versionen från ett ``__version__``-attribut eller en Git-tagg. Se diskussionen om :ref:`single-source-version` för mer information.",
214745682:"Beroenden och krav",
214745683:"``dependencies``/``optional-dependencies``",
214745684:"Om projektet har beroenden anger du dem så här:",
214745685:"Se :ref:`Beroendeangivelser <dependency-specifiers>` för den fullständiga syntaxen för att begränsa versioner.",
214745686:"Du kanske vill göra vissa beroenden valfria om de bara behövs för en viss funktion i paketet. Ange dem då under ``optional-dependencies``.",
214745687:"Varje nyckel definierar ett ”pakettillägg”. I exemplet ovan kan man exempelvis använda ``pip install your-project-name[gui]`` för att installera projektet med stöd för grafiskt gränssnitt, vilket lägger till beroendet PyQt5.",
214745688:"Du kan också definiera ett tillägg som hänvisar tillbaka till det aktuella projektet med andra tillägg. Det är användbart för tillägg som samlar flera valfria funktioner, exempelvis ett ``all``-tillägg med beroenden från både ``gui`` och ``cli``:",
214745689:"Det kombinerade tillägget behöver ingen egen, manuellt underhållen kopia av varje refererat tilläggs beroenden, som annars kan komma ur synk efter några års underhåll och felrättningar:",
214745690:"De flesta pakethanterare stöder numera den här typen av tillägg, däribland :ref:`pip`, :ref:`uv`, :ref:`poetry`, :ref:`hatch`, :ref:`pdm` och :ref:`pipenv`.",
214745691:"``requires-python``",
214745692:"Med detta kan du ange den lägsta Python-version som du stöder [#requires-python-upper-bounds]_.",
214745693:"Skapa körbara skript",
214745694:"För att installera ett kommando som en del av paketet anger du det i tabellen ``[project.scripts]``.",
214745695:"I det här exemplet blir kommandot ``spam-cli`` tillgängligt när projektet installerats. Att köra kommandot motsvarar att köra ``import sys; from spam import main_cli; sys.exit(main_cli())``.",
214745696:"På Windows behöver skript som paketerats på det här sättet en terminal. Om du startar dem inifrån ett grafiskt program öppnar de därför en terminal. Använd tabellen ``[project.gui-scripts]`` i stället för ``[project.scripts]`` för att undvika detta.",
214745697:"Om du då startar skriptet från kommandoraden får du genast tillbaka kontrollen medan skriptet körs i bakgrunden.",
214745698:"Skillnaden mellan ``[project.scripts]`` och ``[project.gui-scripts]`` är bara relevant på Windows.",
214745699:"Om projektet",
214745700:"``authors``/``maintainers``",
214745701:"Båda dessa fält innehåller listor över personer som identifieras med namn och/eller e-postadress.",
214745702:"``description``",
214745703:"Det här bör vara en beskrivning av projektet på en rad, som visas som ”rubrik” på projektets sida på PyPI (`exempel <pypi-pip_>`_) och på andra ställen som i listor över sökresultat (`exempel <pypi-search-pip_>`_).",
214745704:"``readme``",
214745705:"Det här är en längre beskrivning av projektet som visas på projektsidan på PyPI. Vanligtvis har projektet en fil som heter ``README.md`` eller ``README.rst`` och du anger bara dess filnamn här.",
214745706:"README-filens format identifieras automatiskt utifrån filändelsen:",
214745707:"``README.md`` → `GitHub-varianten av Markdown <gfm_>`_,",
214745708:"``README.rst`` → `reStructuredText <rest_>`_ (utan Sphinx-tillägg).",
214745709:"Du kan också ange formatet uttryckligen, så här:",
214745710:"``license`` och ``license-files``",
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
