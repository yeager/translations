import requests,polib,json
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/ferret/app/sv/'
r=s.get(base+'file/',timeout=120);r.raise_for_status()
p=polib.pofile(r.content.decode('utf-8-sig'));live={(e.msgctxt,e.msgid):e for e in p}
q=polib.pofile('ferret-330-qa.po');same=[];different=[];missing=[];obsolete=[]
for e in q:
 v=live.get((e.msgctxt,e.msgid))
 if v and v.obsolete:obsolete.append(e.msgid)
 elif not v or not v.translated():missing.append(e.msgid)
 elif v.msgstr==e.msgstr:same.append(e.msgid)
 else:different.append({'source':e.msgid,'ours':e.msgstr,'live':v.msgstr})
r=s.get(base,timeout=60);r.raise_for_status();stats=r.json()
out={'checked':len(q),'same':len(same),'obsolete':obsolete,'different_but_translated':different,'missing':missing,'stats':{k:stats.get(k) for k in ('total','translated','fuzzy','failing_checks')}}
json.dump(out,open('ferret-330-final-readback.json','w'),ensure_ascii=False,indent=2)
print(json.dumps(out,ensure_ascii=False))
