from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-dev-produktionsbolag-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901375: 'Inget produktionsbolag hittades på kodsidorna', 238901376: 'Koderna ger olika produktionsbolag: {{makers}}', 238901379: 'Produktionsbolaget {{maker}} är enbart katakana. Behåller det engelska namnet enligt regeln ({{corroboration}}).', 238901380: 'Produktionsbolaget matchar nuvarande namn ({{corroboration}})', 238901381: 'Produktionsbolaget {{maker}} är också skriven med latinska bokstäver och skiljer sig från nuvarande namn bara i stavning ({{corroboration}})', 238901382: 'Produktionsbolaget {{maker}} ({{corroboration}})', 238901383: '{{code}}: sidan saknar fält för produktionsbolag', 238901342: 'Inloggningsuppgifterna för rule34xxx kan inte användas: {{error}}', 238901353: 'Längden hämtades inte', 238901368: 'Högsta antal koder att prova per prefix, bara för att ersätta svar med HTTP 404'}
a=[];q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,t in fix.items():
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json();assert u['state']==20
 a.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,url=u['url'],state=u['state']))
 q.append(polib.POEntry(msgctxt=str(i),msgid=u['source'][0],msgstr=t))
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(a,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in a))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
import re
lint=json.loads((out/'lint.out').read_text())
errors=[i for i in lint['issues'] if i['severity']=='error']
# The source contains a literal dictionary-like example with double-brace templates.
assert all(i['rule']=='python-format' and i.get('context','').lstrip().startswith("结果： {") for i in errors),errors
for x in a:
 assert sorted(re.findall(r'\{\{\w+\}\}',x['source']))==sorted(re.findall(r'\{\{\w+\}\}',x['after'])),x['id']
assert codes['msgfmt']==0,codes
for x in a:
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['before']]
 r=s.patch(x['url'],json={'target':[x['after']],'state':20},timeout=60);r.raise_for_status()
 r=s.get(x['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[x['after']]
 time.sleep(.15)
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(a),checks=codes),indent=2)+'\n')
print('Verified',len(a),codes)
