import json,requests,sys,polib,time
from pathlib import Path
sys.path.insert(0,'/home/yeager/Dokument/ChatGPT/Ubuntu/weblate-sv-batch-20261228')
from auth import token
a=json.load(open('/tmp/noark-end_colon.json'))
s=requests.Session();s.headers.update({'Authorization':'Token '+token(),'Cache-Control':'no-cache'})
out=[]
for u in a:
 src=u['source'][0];old=u['target'][0]
 assert src.endswith(':') and old.endswith('.')
 r=s.get(u['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[old],u['id']
 new=old[:-1]+':'
 r=s.patch(u['url'],json={'target':[new],'state':20},timeout=60);r.raise_for_status()
 r=s.get(u['url'],timeout=60);r.raise_for_status();assert r.json()['target']==[new],u['id']
 out.append(dict(id=u['id'],source=src,before=old,after=new,verified=True,url=u['url']))
 time.sleep(.15)
p=Path('/home/yeager/Dokument/ChatGPT/Ubuntu/weblate-sv-batch-20261228/noark-interpunktion-review-20261230');p.mkdir(exist_ok=True)
(p/'audit.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
q=polib.POFile();q.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for x in out:q.append(polib.POEntry(msgctxt=str(x['id']),msgid=x['source'],msgstr=x['after']))
q.save(str(p/'delta.po'))
(p/'text.txt').write_text('\n'.join(x['after'] for x in out))
print('Verified',len(out))
