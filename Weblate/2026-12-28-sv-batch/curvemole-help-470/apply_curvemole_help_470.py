import json,polib,re,collections,time,requests
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
ui=polib.pofile('curvemole-ui-current-470.po');mp=collections.defaultdict(set)
for e in ui:
 if e.msgid and e.msgstr and e.msgid!=e.msgstr and 'fuzzy' not in e.flags:mp[e.msgid].add(e.msgstr)
website=polib.pofile('curvemole-website-current-470.po')
old=json.load(open('live-full-review-393/curvemole--website.json'))
by=collections.defaultdict(list)
for x in old:by[x['source'][0]].append(x)
out=[]
def req(method,url,**kw):
 for i in range(5):
  r=s.request(method,url,timeout=60,**kw)
  if r.status_code!=429:r.raise_for_status();return r
  delay=int(r.headers.get('Retry-After','60'))
  if delay>180:raise RuntimeError('Rate limited '+str(delay))
  time.sleep(delay+2)
 raise RuntimeError('Rate limited')
for e in website:
 def sub(m):
  k=m[1]
  return '<strong>'+next(iter(mp[k]))+'</strong>' if k in mp and len(mp[k])==1 else m[0]
 t=re.sub(r'<strong>(.*?)</strong>',sub,e.msgstr)
 if t==e.msgstr:continue
 matches=[x for x in by[e.msgid] if x['target']==[e.msgstr]]
 if len(matches)!=1:
  out.append({'source':e.msgid,'status':'no_unique_matching_snapshot'});continue
 x=matches[0];j=req('GET',x['url']).json();time.sleep(3)
 if j['source']!=[e.msgid] or j['target']!=[e.msgstr]:
  out.append({'source':e.msgid,'status':'changed_since_snapshot'});continue
 req('PATCH',x['url'],json={'target':[t],'state':20});time.sleep(3)
 after=req('GET',x['url']).json();time.sleep(3)
 out.append({'source':e.msgid,'before':e.msgstr,'after':t,'readback':after['target'],'status':'verified' if after['target']==[t] else 'readback_mismatch'})
 open('curvemole-help-live-470.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
 print(len(out),out[-1]['status'],flush=True)
open('curvemole-help-live-470.json','w').write(json.dumps(out,ensure_ascii=False,indent=2))
