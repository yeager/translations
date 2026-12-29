import requests,time,json,pathlib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/units/238932277/'
r=s.get(u,timeout=60);r.raise_for_status();j=r.json()
assert j['source']==['Any'] and j['target']==['Någon form'],(j['source'],j['target'])
time.sleep(3)
r=s.patch(u,json={'target':['Alla'],'state':j['state']},timeout=60);r.raise_for_status()
time.sleep(3)
r=s.get(u,timeout=60);r.raise_for_status();k=r.json()
out={'source':j['source'],'before':j['target'],'after':k['target'],'unit':u}
p=pathlib.Path('neoipc-sv-review');(p/'app-fix-readback.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(out);assert k['target']==['Alla']
