import json,requests,re,sys
from pathlib import Path
sys.path.insert(0,'/home/yeager/Dokument/ChatGPT/Ubuntu/weblate-sv-batch-20261228')
from auth import token
a={u['id']:u for u in json.load(open('/tmp/noark-full-audit.json'))}
fix={
238793789:"Om arkivdokumentet har konverterats från ett format till ett annat ska dokumentobjektet innehålla metadata om konverteringen. Det gäller främst konverteringar från produktionsformat till arkivformat, men även konvertering från ett arkivformat till ett annat ska loggas. Om dokumentet har konverterats flera gånger ska alla konverteringar dokumenteras. Om dokumentet skapades i samma arkivformat som det levererades i ska dokumentobjektet naturligtvis inte innehålla några metadata om konvertering.",
238793848:"<emphasis>Från klassificeringssystem</emphasis>",
238793869:a[238793869]['target'][0].replace('Registreringens','<emphasis>Registreringens</emphasis>')
}
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
out=[]
for i,t in fix.items():
 u=a[i];r=s.get(u['url'],timeout=60);r.raise_for_status();cur=r.json()
 assert cur['target']==u['target'],i
 r=s.patch(u['url'],json={'target':[t],'state':20},timeout=60);r.raise_for_status()
 r=s.get(u['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[t],i
 out.append(dict(id=i,source=u['source'][0],before=u['target'][0],after=t,verified=True,url=u['url']))
p=Path('/home/yeager/Dokument/ChatGPT/Ubuntu/weblate-sv-batch-20261228/noark-slutkontroll-review-20261230');p.mkdir(exist_ok=True)
(p/'audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
import polib
q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for x in out:q.append(polib.POEntry(msgctxt=str(x['id']),msgid=x['source'],msgstr=x['after']))
q.save(str(p/'delta.po'))
(p/'text.txt').write_text('\n'.join(x['after'] for x in out))
print('Verified corrections',len(out))
