import requests,polib,json,subprocess,time
from auth import token
p=polib.POFile();p.metadata={'Language':'sv','Content-Type':'text/plain; charset=UTF-8','Plural-Forms':'nplurals=2; plural=(n != 1);'}
p.append(polib.POEntry(msgid='%n row',msgid_plural='%n rows',msgstr_plural={0:'%n rad',1:'%n rader'}));p.save('musacad-final-plural.po')
subprocess.run(['msgfmt','--check','-o','/dev/null','musacad-final-plural.po'],check=True,stderr=subprocess.DEVNULL)
r=subprocess.run(['l10n-lint','--format','json','musacad-final-plural.po'],capture_output=True,text=True);open('musacad-final-plural-lint.json','w').write(r.stdout);assert json.loads(r.stdout)['errors']==0
for cmd in [['hunspell','-d','sv_SE','-l'],['svlang','--json','check','--text','%n rad\n%n rader']]:
 r=subprocess.run(cmd,input='%n rad\n%n rader\n',capture_output=True,text=True);open('musacad-final-plural-'+cmd[0]+'.txt','w').write(r.stdout)
s=requests.Session();s.headers['Authorization']='Token '+token();u='https://hosted.weblate.org/api/units/238829030/'
r=s.patch(u,json={'target':['%n rad','%n rader'],'state':20},timeout=90);r.raise_for_status();time.sleep(3)
r=s.get(u,timeout=90);r.raise_for_status();j=r.json();assert j['target']==['%n rad','%n rader'] and j['state']>=20
json.dump({'source':j['source'],'target':j['target'],'state':j['state']},open('musacad-final-plural-readback.json','w'),ensure_ascii=False,indent=2)
print('verified')
