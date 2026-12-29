import requests,time,pathlib,json,polib
from auth import token
b=pathlib.Path(__file__).parent;o=b/'arch-os-497'
s=requests.Session();s.headers['Authorization']='Token '+token()
for k in ['system-manager','installer']:
 r=s.get('https://hosted.weblate.org/api/translations/arch-os/'+k+'/sv/file/',timeout=60)
 if r.status_code==429:raise RuntimeError('Rate limited '+r.headers.get('Retry-After',''))
 r.raise_for_status();p=o/(k+'-original.po');p.write_bytes(r.content)
 po=polib.pofile(str(p));print(k,len(po),len(po.translated_entries()),'sample',[(e.msgid[:85],e.msgstr[:45]) for e in po[:4]],flush=True)
 time.sleep(3)
