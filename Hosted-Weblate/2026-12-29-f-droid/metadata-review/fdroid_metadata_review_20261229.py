from pathlib import Path
import requests,json,subprocess,sys,time,polib
from auth import token
out=Path(__file__).resolve().parent/'fdroid-metadata-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
fix={15193373:('Casual game made with Libgdx','Casualspel utvecklat med libGDX'),
     15193909:('A simple educational practice game for kids (and adults).','Ett enkelt pedagogiskt övningsspel för barn (och vuxna).')}
audit=[];p=polib.POFile();p.metadata={'Content-Type':'text/plain; charset=UTF-8','Language':'sv'}
for i,(en,sv) in fix.items():
 r=s.get(f'https://hosted.weblate.org/api/units/{i}/',timeout=60);r.raise_for_status();u=r.json()
 assert u['source']==[en]
 if u['target']==[sv]:continue
 audit.append(dict(id=i,source=en,before=u['target'][0],after=sv))
 p.append(polib.POEntry(msgctxt=str(i),msgid=en,msgstr=sv))
assert len(audit)==2
p.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')]}.items():
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=60)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0
if '--submit' not in sys.argv:print(codes);sys.exit()
for x in audit:
 url=f"https://hosted.weblate.org/api/units/{x['id']}/"
 r=s.get(url);r.raise_for_status();assert r.json()['target']==[x['before']]
 r=s.patch(url,json={'target':[x['after']],'state':20});r.raise_for_status()
time.sleep(2)
for x in audit:
 r=s.get(f"https://hosted.weblate.org/api/units/{x['id']}/");r.raise_for_status();assert r.json()['target']==[x['after']]
(out/'verification.json').write_text(json.dumps(dict(verified=True,count=len(audit),checks=codes),indent=2)+'\n')
print('Verified',len(audit),codes)
