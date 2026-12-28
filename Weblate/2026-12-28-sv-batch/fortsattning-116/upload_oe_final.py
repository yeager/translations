import requests,time,json,polib
from auth import token
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/openexpress/openexpress/sv/'
r=s.get(u,timeout=60);r.raise_for_status();before=r.json()['translated'];time.sleep(3)
with open('oe-final.po','rb') as f:r=s.post(u+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=180)
r.raise_for_status();res=r.json();time.sleep(3)
r=s.get(u+'file/',timeout=180);r.raise_for_status();p=polib.pofile(r.content.decode('utf-8-sig'))
d={(e.msgctxt,e.msgid):e.msgstr for e in p};q=polib.pofile('oe-final.po')
bad=[e.msgid for e in q if d.get((e.msgctxt,e.msgid))!=e.msgstr]
json.dump({'before':before,'response':res,'checked':len(q),'different':bad,'translated':len(p.translated_entries())},open('oe-final-readback.json','w'),ensure_ascii=False,indent=2)
print('translated',len(p.translated_entries()),'differences',len(bad))
