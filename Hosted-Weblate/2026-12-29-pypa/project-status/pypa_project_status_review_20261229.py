from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-project-status-review-20261229';out.mkdir(exist_ok=True)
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
214747343:"Varför är ABI-taggen (den andra taggen) ibland ”none” i referensimplementationen?",
214747344:"Eftersom Python 2 saknar ett enkelt sätt att hämta SOABI, ett begrepp från nyare versioner av Python 3, gissar referensimplementationen ”none” när detta skrivs. Helst skulle den identifiera ”py27(d|m|u)” på samma sätt som för nyare Python-versioner. Tills dess räcker ”none” för att säga ”vet inte”.",
214747345:"Februari 2013: Den ursprungliga versionen av specifikationen godkändes genom :pep:`425`.",
214747346:"Januari 2016: Taggen ``manylinux1`` godkändes genom :pep:`513`.",
214747347:"April 2018: Taggen ``manylinux2010`` godkändes genom :pep:`571`.",
214747348:"Juli 2019: Taggen ``manylinux2014`` godkändes genom :pep:`599`.",
214747349:"November 2019: Den generella taggen ``manylinux_x_y`` godkändes genom :pep:`600`.",
214747350:"April 2021: Taggen ``musllinux_x_y`` godkändes genom :pep:`656`.",
214747351:"December 2023: Taggarna för iOS godkändes genom :pep:`730`.",
214747352:"Mars 2024: Taggarna för Android godkändes genom :pep:`738`.",
214747353:"Markörer för projektstatus",
214747354:"Specifikationen definierades ursprungligen i :pep:`792`.",
214747355:":pep:`792` innehåller ändringar av index-API:erna för HTML och JSON. Ändringarna dokumenteras i :ref:`simple-repository-api` under :ref:`HTML – projektdetaljer <simple-repository-html-project-detail>` och :ref:`JSON – projektdetaljer <simple-repository-json-project-detail>`.",
214747356:"Ett projekt har alltid exakt en status. Om ingen status anges uttryckligen anses projektet vara i tillståndet ``active``.",
214747357:"Indexservrar FÅR implementera valfri delmängd av de angivna statusmarkörerna efter sina behov.",
214747358:"Standarden föreskriver inte *vilka* behöriga aktörer, till exempel projektunderhållare eller indexadministratörer, som får ange eller ta bort vilka statusar.",
214747359:"``active``",
214747360:"Beskrivning: Projektet är aktivt. Detta är projektets standardstatus.",
214747361:"Innebörd för indexservern:",
214747362:"Indexservern som är värd för projektet MÅSTE tillåta uppladdning av nya distributioner till projektet.",
214747363:"Indexservern MÅSTE erbjuda projektets befintliga distributioner för nedladdning.",
214747364:"Innebörd för installationsprogram: ingen.",
214747365:"``archived``",
214747366:"Beskrivning: Projektet förväntas inte få några framtida uppdateringar.",
214747367:"Indexservern som är värd för projektet FÅR INTE tillåta uppladdning av nya distributioner till projektet.",
214747368:"Innebörd för installationsprogram:",
214747369:"Installationsprogram FÅR varna för att ett projekt arkiverats.",
214747370:"``quarantined``",
214747371:"Beskrivning: Projektet anses i allmänhet vara osäkert att använda, till exempel på grund av skadlig kod.",
214747372:"Indexservern FÅR INTE erbjuda några av projektets distributioner för nedladdning.",
214747373:"Installationsprogram FÅR varna för att ett projekt satts i karantän. Det saknar dock i praktiken betydelse eftersom indexservern inte erbjuder några distributioner för installation.",
214747374:"``deprecated``",
214747375:"Beskrivning: Projektet anses föråldrat och kan ha ersatts av ett annat projekt.",
214747376:"Den här statusen har samma innebörd som ``active``.",
214747377:"Installationsprogram FÅR varna för att ett projekt är föråldrat.",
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
