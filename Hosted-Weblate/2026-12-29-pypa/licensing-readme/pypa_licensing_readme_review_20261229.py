from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-licensing-readme-review-20261229';out.mkdir(exist_ok=True)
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
214745225:"Följande avsnitt ger vägledning för vanliga användningsfall ur ett användarperspektiv. Observera att detta **inte** ska betraktas som juridisk rådgivning. Läsare som är osäkra på vad som gäller i deras situation bör rådfråga en behörig jurist i den egna jurisdiktionen.",
214745226:"Jag har ett privat paket som inte ska distribueras",
214745227:"Om ditt paket inte delas offentligt, alltså utanför ditt företag, din organisation eller ditt hushåll, är det *vanligtvis* inte absolut nödvändigt att inkludera en formell licens. Du behöver därför inte nödvändigtvis göra något extra här.",
214745228:"Det är ändå en god idé att ange ``LicenseRef-Proprietary`` som licensuttryck i paketets konfiguration och/eller lägga till en upphovsrättsangivelse och eventuella juridiska meddelanden i en :file:`LICENSE.txt`-fil i projektkatalogens rot. Paketeringsverktygen inkluderar filen automatiskt.",
214745229:"Jag vill bara dela mitt eget arbete utan juridiska begränsningar",
214745230:"Du behöver inte inkludera en licens, men om du inte gör det har ingen `rätt att ladda ned, använda eller förbättra ditt arbete <dontchoosealicense_>`__. Det är därför förmodligen *motsatsen* till vad du egentligen vill. `MIT-licensen <chooseamitlicense_>`__ är ett bra val eftersom den är enkel, används ofta och låter alla göra vad de vill med ditt arbete (förutom att stämma dig, vilket du förmodligen inte heller vill).",
214745231:"För att tillämpa den klistrar du in `texten <chooseamitlicense_>`__ i en fil som heter :file:`LICENSE.txt` i förrådets rot och lägger till årtalet och ditt namn på upphovsrättsraden. Lägg sedan till ``license = \"MIT\"`` under ``[project]`` i din :file:`pyproject.toml` om paketeringsverktyget stöder det, eller i dess konfigurationsfil eller konfigurationsavsnitt. Klart!",
214745232:"Jag vill distribuera mitt projekt under en viss licens",
214745233:"För att använda en viss licens klistrar du in dess text i en :file:`LICENSE.txt` i förrådets rot, om du inte redan har den i en fil vars namn börjar med :file:`LICENSE` eller :file:`COPYING`. Lägg till ``license = \"LICENSE-ID\"`` under ``[project]`` i din :file:`pyproject.toml` om paketeringsverktyget stöder det, eller i dess konfigurationsfil. Du hittar ``LICENSE-ID`` och licenstext att kopiera på webbplatser som `ChooseALicense <choosealicenselist_>`__ eller `SPDX <spdxlist_>`__.",
214745234:"Många populära kodvärdar, projektmallar och paketeringsverktyg kan lägga till licensfilen åt dig och kan även komma att stödja uttrycket i framtiden.",
214745235:"Jag underhåller ett befintligt paket som redan har en licens",
214745236:"Om projektet redan har licensfiler och metadata behöver du bara göra ett par justeringar för att dra nytta av den nya funktionen.",
214745237:"Ange licensuttrycket under ``license`` i projektets konfigurationsfil (``[project]``-tabellen i :file:`pyproject.toml`) eller motsvarande för ditt paketeringsverktyg. Se till att ta bort eventuella äldre undernycklar i tabellen ``license`` eller klassificerare av typen ``License ::``. Ditt befintliga värde för ``license`` kan redan vara giltigt som uttryck (till exempel ``MIT`` eller ``Apache-2.0 OR BSD-2-Clause``). Annars kan du söka efter identifieraren för licensen du använder i `SPDX:s licenslista <spdxlist_>`__.",
214745238:"Se till att ange licensfilerna under ``license-files`` under ``[project]`` i :file:`pyproject.toml` eller i verktygets konfigurationsfil.",
214745239:"Se :ref:`licensing-example-basic` för en enkel men fullständig demonstration av hur detta fungerar i ett verkligt projekt. Se även den vägledning som författarna till :pep:`639` har tagit fram för att efter bästa förmåga översätta licensklassificerare till licensuttryck, `Koppla licensklassificerare till SPDX-identifierare <mappingclassifierstospdx_>`__. Paketeringsverktyg kan ha stöd för att automatiskt konvertera äldre licensmetadata. Se verktygets dokumentation för mer information.",
214745240:"Mitt paket innehåller annan kod under andra licenser",
214745241:"Om projektet innehåller kod från andra som omfattas av olika licenser, exempelvis medföljande beroenden eller filer kopierade från annan programvara med öppen källkod, kan du skapa ett licensuttryck som beskriver de berörda licenserna och förhållandet mellan dem.",
214745242:"Kort sagt betyder ``License-1 AND License-2`` att *båda* licenserna gäller (till exempel om du har inkluderat en fil under en annan licens), medan ``License-1 OR License-2`` betyder att användaren kan välja *endera* licensen (till exempel om du vill låta användarna välja mellan flera licenser). Du kan använda parenteser (``()``) för att gruppera delar av uttrycket och beskriva även de mest komplexa situationerna.",
214745243:"Ange licensuttrycket under ``license`` i projektets konfigurationsfil (``[project]``-tabellen i :file:`pyproject.toml`) eller motsvarande för ditt paketeringsverktyg. Se till att ta bort eventuella äldre undernycklar i tabellen ``license`` eller klassificerare av typen ``License ::``.",
214745244:"Se också till att lägga till hela texten för samtliga licenser som filer någonstans i projektförrådet. Ange den relativa sökvägen eller globmönster för varje fil under ``license-files`` under ``[project]`` i :file:`pyproject.toml` (om verktyget stöder det), eller i verktygets konfigurationsfil.",
214745245:"Om ditt projekt exempelvis hade MIT-licens men innehöll ett medföljande beroende (säg ``packaging``) som hade antingen Apache 2.0 eller BSD-licensen med två klausuler, skulle licensuttrycket vara ``MIT AND (Apache-2.0 OR BSD-2-Clause)``. Du kanske har en :file:`LICENSE.txt` i förrådets rot och en :file:`LICENSE-APACHE.txt` och en :file:`LICENSE-BSD.txt` i underkatalogen :file:`_vendor/`. För att inkludera dem alla skulle du då ange ``[\"LICENSE.txt\", \"_vendor/packaging/LICENSE*\"]`` som globmönster, eller ``[\"LICENSE.txt\", \"_vendor/LICENSE-APACHE.txt\", \"_vendor/LICENSE-BSD.txt\"]`` som exakta filsökvägar.",
214745246:"Se det fullständiga :ref:`avancerade exemplet <licensing-example-advanced>` för en genomgång av hur detta tillämpas på ett komplext verkligt projekt med många tekniska detaljer. Se även en `handledning <spdxtutorial_>`__ för mer hjälp och exempel med SPDX-identifierare och uttryck.",
214745247:"Skapa en README för PyPI",
214745248:"README-filer kan hjälpa användarna att förstå projektet och kan användas som projektbeskrivning på PyPI. Den här guiden hjälper dig att skapa en README i ett format som fungerar på PyPI och inkludera den i paketet så att den visas där.",
214745249:"Skapa en README-fil",
214745250:"README-filer för Python-projekt heter ofta ``README``, ``README.txt``, ``README.rst`` eller ``README.md``.",
214745251:"För att din README ska visas korrekt på PyPI bör du välja ett märkspråk som PyPI stöder. Format som stöds av `PyPI:s README-renderare <https://github.com/pypa/readme_renderer>`_ är:",
214745252:"ren text",
214745253:"`reStructuredText <https://docutils.sourceforge.io/rst.html>`_ (utan Sphinx-tillägg)",
214745254:"Markdown (`GitHub Flavored Markdown <https://github.github.com/gfm/>`_ som standard, eller `CommonMark <https://commonmark.org/>`_)",
214745255:"Det är brukligt att spara README-filen i projektets rot, i samma katalog som :file:`setup.py`.",
214745256:"Inkludera README i paketets metadata",
214745257:"För att inkludera innehållet i README som paketbeskrivning anger du projektets metadata ``Description`` och ``Description-Content-Type``, vanligtvis i projektets :file:`setup.py`.",
214745258:":ref:`description-optional`",
214745259:":ref:`description-content-type-optional`",
214745260:"För att till exempel ange dessa värden i paketets :file:`setup.py` använder du ``long_description`` och ``long_description_content_type`` i ``setup()``.",
214745261:"Sätt värdet för ``long_description`` till själva README-filens innehåll (inte dess sökväg). Sätt ``long_description_content_type`` till ett godkänt värde av typen ``Content-Type`` för filens märkspråk, exempelvis ``text/plain``, ``text/x-rst`` (för reStructuredText) eller ``text/markdown``.",
214745262:"Om du använder GitHub Flavored Markdown för att skriva projektets beskrivning ska du se till att uppgradera följande verktyg:",
214745263:"De lägsta versioner som krävs för respektive verktyg är:",
214745267:"Vi rekommenderar att du använder ``twine`` för att ladda upp projektets distributionspaket:",
214745268:"Se till exempel denna :file:`setup.py` som läser innehållet i :file:`README.md` som ``long_description`` och anger att märkspråket är GitHub Flavored Markdown:",
214745269:"Validera reStructuredText-markup",
}
wanted=set(translations);current=units('state:empty')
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
