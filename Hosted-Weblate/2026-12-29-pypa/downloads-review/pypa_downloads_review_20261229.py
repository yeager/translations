from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-downloads-review-20261229';out.mkdir(exist_ok=True)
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
214744770:'Python-versioner över tid',
214744771:'Hämta Python-versionen från kolumnen ``details.python``. Varning! Den här frågan bearbetar över 500 GB data.',
214744785:'Hämta absoluta länkar till distributionsfiler',
214744786:'Ibland är det användbart att kunna få absoluta länkar för att ladda ned distributionsfiler från PyPI utifrån deras hashvärden, till exempel om ett visst projekt eller en utgåva har tagits bort från PyPI. Metadatatabellen innehåller kolumnen ``path``, som innehåller hashvärdet och filnamnet för distributionsfilen.',
214744787:'Det finns ingen garanti för att webbadressen som skapas här förblir stabil, men den motsvarar för närvarande adressen där PyPI:s distributionsfiler finns.',
214744794:'Reservationer',
214744795:'Utöver reservationerna i bakgrundsavsnittet ovan hade Linehaul ett fel som gjorde att nedladdningsstatistiken före den 26 juli 2018 blev kraftigt för lågt rapporterad. För nedladdningar före detta datum stämmer de relativa andelarna, till exempel för Python 2 jämfört med Python 3, men totalsiffrorna är en tiopotens lägre än de verkliga.',
214744796:'Ytterligare verktyg',
214744797:'Utöver BigQuery-konsolen finns några andra verktyg som kan vara användbara när du analyserar nedladdningsstatistik.',
214744799:'Du kan också komma åt den offentliga datamängden med nedladdningsstatistik från PyPI programmatiskt via BigQuery-API:t och projektet `google-cloud-bigquery`_, det officiella Python-klientbiblioteket för BigQuery.',
214744801:'`pypinfo`_ är ett kommandoradsverktyg som ger åtkomst till datamängden och kan skapa flera användbara frågor. Du kan till exempel fråga efter det totala antalet nedladdningar för ett paket med kommandot ``pypinfo package_name``.',
214744802:'Installera `pypinfo`_ med pip.',
214744803:'Användning:',
214744805:'Projektet `pandas-gbq`_ gör det möjligt att komma åt frågeresultat via `Pandas`_.',
214744807:'Projektet `ClickPy`_ tillhandahåller en offentlig applikation för att visualisera nedladdningsstatistik, med kostnadsfri direktåtkomst via SQL till den underliggande databasen med öppen källkod, `ClickHouse`_, som uppdateras dagligen.',
214744808:'Referenser',
214744809:'`E-post om utfasningen av nedladdningsantal på PyPI <https://mail.python.org/pipermail/distutils-sig/2013-May/020855.html>`__',
214744810:'`E-post med tillkännagivandet av PyPI:s datamängd i BigQuery <https://mail.python.org/pipermail/distutils-sig/2016-May/028986.html>`__',
214744811:'Skapa och upptäcka insticksprogram',
214744812:'När du skapar en Python-applikation eller ett bibliotek vill du ofta kunna erbjuda anpassningar eller extra funktioner genom **insticksprogram**. Eftersom Python-paket kan distribueras separat kan din applikation eller ditt bibliotek vilja **upptäcka** alla tillgängliga insticksprogram automatiskt.',
214744813:'Det finns tre huvudsakliga sätt att upptäcka insticksprogram automatiskt:',
}
invariant={214744761,214744762,214744763,214744764,214744765,214744766,214744767,214744768,214744769,214744772,214744773,214744774,214744775,214744776,214744777,214744778,214744779,214744780,214744782,214744783,214744784,214744788,214744789,214744790,214744791,214744792,214744793,214744798,214744800,214744804,214744806}
wanted=set(translations)|invariant
current=units('state:empty')
import re
for i in invariant:
 src=current[i]['source'][0]
 assert re.fullmatch(r'(?:[\d.-]+|https://\S+|[\w-]+|\`\`[\w-]+\`\`)',src),src
 translations[i]=src
wanted=set(translations)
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
