from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-license-fields-review-20261229';out.mkdir(exist_ok=True)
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
214745711:"Enligt :pep:`639` bör licenser anges med två fält:",
214745712:"``license`` är ett :term:`SPDX-licensuttryck <License Expression>` som består av en eller flera :term:`licensidentifierare <License Identifier>`.",
214745713:"``license-files`` är en lista med globmönster för licensfiler.",
214745714:"En tidigare PEP angav att ``license`` skulle vara en tabell med nyckeln ``file`` eller ``text``. Det formatet är nu utfasat. De flesta :term:`byggmotorer <build backend>` stöder numera det nya formatet, enligt tabellen nedan.",
214745715:"Versioner av byggmotorer som införde stöd för :pep:`639`",
214745716:"hatchling",
214745717:"setuptools",
214745718:"flit-core [#flit-core-pep639]_",
214745719:"pdm-backend",
214745720:"poetry-core",
214745721:"uv-build",
214745722:"1.27.0",
214745723:"77.0.3",
214745724:"3.12",
214745725:"2.4.0",
214745726:"2.2.0",
214745727:"0.7.19",
214745728:"``license``",
214745729:"Det nya formatet för ``license`` är ett giltigt :term:`SPDX-licensuttryck <License Expression>` som består av en eller flera :term:`licensidentifierare <License Identifier>`. Hela licenslistan finns på `SPDX:s licenslistsida <spdxlicenselist_>`_. Listversion 3.17 eller någon senare kompatibel version stöds.",
214745730:"Om du får ett byggfel om att ``license`` ska vara en dict eller tabell stöder byggmotorn ännu inte det nya formatet. Se `avsnittet ovan <license-and-license-files_>`_ för mer sammanhang. Det numera utfasade formatet beskrivs i `PEP 621 <https://peps.python.org/pep-0621/#license>`__.",
214745731:"Som allmän regel är det bra att använda en väletablerad standardlicens, både för att undvika förvirring och för att vissa organisationer undviker programvara vars licens inte är godkänd.",
214745732:"Om ditt :term:`distributionsarkiv <Distribution Archive>` har en licens som saknar en befintlig SPDX-identifierare kan du skapa en egen i formatet ``LicenseRef-[idstring]``. De egna identifierarna måste följa SPDX-specifikationen, `avsnitt 10.1 <spdxcustomids_>`_ i version 2.2 eller någon senare kompatibel version.",
214745733:"``license-files``",
214745734:"Det här är en lista över licensfiler och filer med annan juridisk information som du vill distribuera med paketet.",
214745735:"Globmönstren måste följa specifikationen:",
214745736:"Alfanumeriska tecken, understreck (``_``), bindestreck (``-``) och punkter (``.``) matchas bokstavligt.",
214745737:"Specialtecknen ``*``, ``?``, ``**`` och teckenintervall i [] stöds.",
214745738:"Sökvägsavgränsare måste vara snedstreck (``/``).",
214745739:"Mönstren är relativa till katalogen som innehåller :file:`pyproject.toml` och får därför inte börja med ett snedstreck.",
214745740:"Markörer för överordnad katalog (``..``) får inte användas.",
214745741:"Varje globmönster måste matcha minst en fil.",
214745742:"Bokstavliga sökvägar är giltiga globmönster. Alla tecken eller teckenföljder som inte omfattas av specifikationen är ogiltiga.",
214745743:"``keywords``",
214745744:"Det hjälper sökrutan på PyPI att föreslå projektet när någon söker efter dessa nyckelord.",
214745745:"``classifiers``",
214745746:"En lista över de PyPI-klassificerare som gäller för projektet. Se `hela listan med alternativ <classifier-list_>`_.",
214745747:"Även om listan med klassificerare ofta används för att ange vilka Python-versioner projektet stöder används informationen bara för att söka och bläddra bland projekt på PyPI, inte för att installera dem. Använd argumentet :ref:`requires-python` för att faktiskt begränsa vilka Python-versioner projektet kan installeras på.",
214745748:"För att förhindra att ett paket laddas upp till PyPI använder du den särskilda klassificeraren ``Private :: Do Not Upload``. PyPI avvisar alltid paket med klassificerare som börjar med ``Private ::``.",
214745749:"``urls``",
214745750:"En lista över webbadresser som är förknippade med projektet och visas i vänsterspalten på projektets sida på PyPI.",
214745752:"Observera att en etikett som innehåller blanksteg måste stå inom citattecken, exempelvis ``Website = \"https://example.com\"`` men ``\"Official Website\" = \"https://example.com\"``.",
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
