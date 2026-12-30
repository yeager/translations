from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-venv-review-20261229';out.mkdir(exist_ok=True)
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
214748367:"Vid körning kan virtuella miljöer identifieras genom att :py:data:`sys.prefix` (filsystemets plats för den körande tolken) har ett annat värde än :py:data:`sys.base_prefix` (standardplatsen i filsystemet för standardbibliotekets kataloger).",
214748368:"Avsnittet :ref:`venv-explanation` i Python-standardbibliotekets dokumentation för modulen :py:mod:`venv` beskriver detta tillsammans med begreppet att ”aktivera” en virtuell miljö i ett interaktivt operativsystemsskal. Aktiveringen är valfri, så ändringarna den gör kan inte användas för att säkert avgöra om ett Python-program körs i en virtuell miljö.",
214748369:"Deklarera installationsmiljöer som virtuella Python-miljöer",
214748370:"Som beskrivs i :pep:`405` består en virtuell Python-miljö i sin enklaste form av en kopia av eller symbolisk länk till Python-binärfilen, tillsammans med en katalog ``site-packages`` och en fil ``pyvenv.cfg`` med en nyckel ``home`` som anger var Python-standardbibliotekets moduler finns.",
214748371:"Denna uppdelade installation med filen ``pyvenv.cfg`` utformades för standardmodulen :py:mod:`venv`, men kan användas av *alla* som tillhandahåller Python-installationer och vill att Python-specifika verktyg ska veta att de redan körs i en virtuell miljö och att ytterligare nästling varken krävs eller önskas.",
214748372:"Även utan en fil ``pyvenv.cfg`` kommer varje metod, till exempel ``sitecustomize.py`` eller en ändring av den installerade Python-körtidsmiljön, att identifieras som och fungera som en virtuell Python-miljö om :py:data:`sys.prefix` och :py:data:`sys.base_prefix` får olika värden och ett motsvarande standardschema för paketinstallation samtidigt tillhandahålls i :py:mod:`sysconfig`.",
214748373:"Maj 2012: Denna specifikation godkändes genom :pep:`405`.",
214748374:"Välkända projekt-URL:er i metadata",
214748375:"Detta dokument är främst avsett för dem som *använder* metadata. De bör använda normaliseringsreglerna och listan över välkända etiketter nedan för att presentera projekt-URL:er enhetligt i Pythons ekosystem.",
214748376:"De som *producerar* metadata, exempelvis byggverktyg och enskilda paketansvariga, får fortsätta använda valfria etiketter inom de övergripande längdgränserna för ``Project-URL``. När det är möjligt *uppmuntras* användarna dock att välja meningsfulla etiketter som normaliseras till välkända etiketter.",
214748377:"Se :ref:`Skriva din pyproject.toml – URL:er <writing-pyproject-toml-urls>` för vägledning om hur du väljer projektets URL-etiketter i paketets metadata.",
214748378:"Denna specifikation definierades ursprungligen i :pep:`753`.",
214748379:":pep:`753` utfasar metadatafälten :ref:`core-metadata-home-page` och :ref:`core-metadata-download-url` till förmån för :ref:`core-metadata-project-url`. Den definierar också en procedur för normalisering och uppslagning som avgör om en ``Project-URL`` är ”välkänd”, det vill säga har den betydelse som tilldelats ``Home-page``, ``Download-URL`` eller andra vanliga projekt-URL:er.",
214748380:"Detta gör att index, såsom Python Package Index, och andra efterföljande metadataanvändare kan presentera projekt-URL:er på ett enhetligt sätt.",
214748381:"Normalisering av etiketter",
214748382:"Normalisering av etiketter utförs av dem som *använder* metadata, inte av dem som producerar dem.",
214748383:"För att avgöra om en ``Project-URL``-etikett är ”välkänd” bör metadataanvändare normalisera etiketten innan de jämför den med :ref:`listan över välkända etiketter <well-known-labels>`.",
214748384:"Normaliseringsproceduren för ``Project-URL``-etiketter definieras av följande Python-funktion:",
214748385:"Med vanliga ord *normaliseras* en etikett genom att all ASCII-interpunktion och alla blanktecken tas bort och resultatet sedan skrivs med gemener.",
214748386:"Följande tabell visar exempel på etiketter före (råformat) och efter normalisering:",
214748387:"Ursprunglig",
214748388:"Normaliserad",
214748389:"``Homepage``",
214748390:"``homepage``",
214748391:"``Home-page``",
214748392:"``Home page``",
214748393:"``Change_Log``",
214748394:"``changelog``",
214748395:"``What's New?``",
214748396:"``whatsnew``",
214748397:"``github``",
214748398:"Välkända etiketter",
214748399:"Listan över välkända etiketter är en levande standard som underhålls som en del av detta dokument.",
214748400:"Följande tabell listar etiketter som är välkända för att anpassa presentationen av ``Project-URL``-metadata:",
214748401:"Etikett (läsbar motsvarighet)",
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
