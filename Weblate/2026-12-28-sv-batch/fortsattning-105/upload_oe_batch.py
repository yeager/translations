import requests,time,json,polib,sys
from auth import token
b=sys.argv[1];base='oe-batch-'+b
s=requests.Session();s.headers['Authorization']='Token '+token()
u='https://hosted.weblate.org/api/translations/openexpress/openexpress/sv/'
r=s.get(u,timeout=60);r.raise_for_status();before=r.json()['translated'];time.sleep(3)
with open(base+'.po','rb') as f:r=s.post(u+'file/',files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'ignore'},timeout=180)
r.raise_for_status();res=r.json();time.sleep(3)
r=s.get(u+'file/',timeout=180);r.raise_for_status();live=polib.pofile(r.content.decode('utf-8-sig'))
def val(e):return e.msgstr_plural if e.msgid_plural else e.msgstr
d={(e.msgctxt,e.msgid):val(e) for e in live};p=polib.pofile(base+'.po')
bad=[(e.msgid,val(e),d.get((e.msgctxt,e.msgid))) for e in p if d.get((e.msgctxt,e.msgid))!=val(e)]
time.sleep(2);r=s.get(u,timeout=60);r.raise_for_status()
json.dump({'before':before,'after':r.json()['translated'],'response':res,'checked':len(p),'different':bad},open(base+'-readback.json','w'),ensure_ascii=False,indent=2)
print(before,r.json()['translated'],len(p),len(bad))
