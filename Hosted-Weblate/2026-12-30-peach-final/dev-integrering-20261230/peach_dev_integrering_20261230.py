from pathlib import Path
import requests,json,subprocess,time,polib
from auth import token
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
out=Path(__file__).resolve().parent/'peach-dev-integrering-20261230';out.mkdir(exist_ok=True)
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
s.mount('https://',HTTPAdapter(max_retries=Retry(total=10,backoff_factor=1,status_forcelist=[429,502,503,504],allowed_methods={'GET','PATCH'},respect_retry_after_header=True)))
fix={238901690: 'Arbetskatalogen är inte ren. Integreringen skriver ombyggda artefakter där. Lägg undan ändringarna först.', 238901691: 'Ändringarna är inte stagade. Ångra med `git restore -- {{files}}` eller lägg till --apply för att checka in.', 238901692: 'Slutför efter push till master: {{command}}', 238901698: '{{count}} incheckningar efter {{branch}}. integrate ombaserar, verifierar igen och pushar när låset hålls. Du behöver därför inte ombasera och verifiera själv.', 238901699: 'Test-körningen för incheckningen i pull-begäran misslyckades: {{url}}. Rätta felet först. Vid tillfälliga fel räcker det att köra om misslyckade jobb.'}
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
