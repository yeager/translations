from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'pypa-glossary-part3-review-20261229';out.mkdir(exist_ok=True)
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
214744184:'2021-8-24',
214744223:'2025-?',
214744475:'2024-10-07',
214744694:'Versionsangivelse',
214744695:'Versionsdelen av en :term:`kravspecifikation <Requirement Specifier>` är till exempel ”>=1.3” i ”foo>=1.3”. Läs :ref:`specifikationen för versionsangivelser <version-specifiers>` för en fullständig beskrivning av de angivelser som Python-paketering stöder i dag. Stöd för specifikationen infördes i :ref:`setuptools` 8.0 och :ref:`pip` 6.0.',
214744696:'Virtuell miljö',
214744697:'En isolerad Python-miljö där paket kan installeras för en viss applikation i stället för att installeras i hela systemet. Mer information finns i avsnittet :ref:`Creating and using Virtual Environments`.',
214744698:'Wheel-format',
214744700:'Det standardiserade formatet för :term:`byggda distributioner <Built Distribution>` som ursprungligen infördes i :pep:`427` och definieras i specifikationen :ref:`binary-distribution-format`. Se :ref:`package-formats` för mer information. Förväxla det inte med referensimplementationen, :term:`Wheel Project`.',
214744701:'Wheel-projektet',
214744702:'PyPA:s referensimplementation av :term:`wheel-formatet <Wheel Format>`. Se :ref:`wheel`.',
214744703:'Arbetsmängd (working set)',
214744704:'En samling :term:`distributioner <Distribution Package>` som är tillgängliga för import. Det är distributionerna på sökvägen i variabeln ``sys.path``. En arbetsmängd kan innehålla högst en :term:`distribution <Distribution Package>` per projekt.',
214744705:'Analysera nedladdningar av PyPI-paket',
214744706:'Det här avsnittet beskriver hur du använder den offentliga datamängden med nedladdningsstatistik från PyPI för att lära dig mer om nedladdningar av ett eller flera paket som finns på PyPI. Du kan till exempel ta reda på vilka Python-versioner som används för att ladda ned ett paket och hur fördelningen ser ut.',
214744707:'Bakgrund',
214744708:'PyPI visar inte nedladdningsstatistik av flera skäl [#]_:',
214744709:'**Svårt att kombinera med ett innehållsleveransnätverk (CDN):** Nedladdningsstatistiken ändras hela tiden. Om den visades på projektsidor, som cachas i stor omfattning, skulle cachen behöva ogiltigförklaras oftare och därmed bli mindre effektiv överlag.',
214744710:'**Mycket inexakt:** Flera saker hindrar antalet nedladdningar från att bli korrekt. Några av dem är:',
214744711:'Nedladdningscachen i ``pip`` (minskar antalet registrerade nedladdningar)',
214744712:'Interna eller inofficiella speglar (kan både öka och minska antalet nedladdningar)',
214744713:'Paket som inte finns på PyPI (vid jämförelser)',
214744714:'Inofficiella skript eller försök att blåsa upp nedladdningsantalet (ökar antalet nedladdningar)',
214744715:'Kända kvalitetsproblem med historiska data (minskar antalet nedladdningar)',
214744716:'**Inte särskilt användbart:** Att ett projekt har laddats ned många gånger betyder inte att det är bra. På samma sätt betyder få nedladdningar inte att det är dåligt!',
214744717:'Kort sagt är nyttan liten av flera skäl, samtidigt som de kompromisser som krävs är stora. Därför har detta inte varit ett effektivt sätt att använda begränsade resurser.',
214744718:'Offentlig datamängd',
214744720:'Förberedelser',
214744721:'För att ställa frågor mot den `offentliga datamängden med nedladdningsstatistik från PyPI <public PyPI download statistics dataset_>`_ via `Google BigQuery`_ behöver du ett Google-konto och måste aktivera BigQuery-API:t i ett projekt i Google Cloud Platform. Du kan köra frågor på upp till 1 TB per månad `med BigQuerys gratisnivå utan kreditkort <https://cloud.google.com/blog/products/data-analytics/query-without-a-credit-card-introducing-bigquery-sandbox>`__.',
214744722:'Gå till `BigQuerys webbgränssnitt <BigQuery web UI_>`_.',
214744723:'Skapa ett nytt projekt.',
214744724:'Aktivera `BigQuery API <https://console.developers.google.com/apis/library/bigquery-json.googleapis.com>`__.',
214744726:'Dataschema',
214744727:'Linehaul skriver en post i tabellen ``bigquery-public-data.pypi.file_downloads`` för varje nedladdning. Tabellen innehåller information om vilken fil som laddades ned och hur. Några användbara kolumner från `tabellschemat <https://console.cloud.google.com/bigquery?pli=1&p=bigquery-public-data&d=pypi&t=file_downloads&page=table>`__ är',
214744728:'Kolumn',
214744730:'Exempel',
214744732:'Datum och tid',
214744738:'Paketversion',
214744741:'Installationsverktyg',
214744742:'pip, :ref:`bandersnatch`',
214744746:'Användbara frågor',
214744747:'Kör frågor i `BigQuerys webbgränssnitt <BigQuery web UI_>`_ genom att klicka på knappen ”Compose query”.',
214744748:'Observera att raderna lagras i en partitionerad tabell, vilket bidrar till att begränsa kostnaden för frågor. Exempelfrågorna analyserar nedladdningar från den senaste tiden genom att filtrera på kolumnen ``timestamp``.',
214744749:'Räkna paketnedladdningar',
214744750:'Följande fråga räknar det totala antalet nedladdningar för projektet ”pytest”.',
214744753:'För att bara räkna nedladdningar från pip filtrerar du på kolumnen ``details.installer.name``.',
214744755:'Paketnedladdningar över tid',
214744756:'Använd funktionen ``TIMESTAMP_TRUNC`` för att gruppera nedladdningarna per månad. Genom att också filtrera på den här kolumnen minskar du kostnaderna.',
214744758:'1956741',
214744760:'2344692',
}
wanted=set(translations);current=units('state:empty')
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
