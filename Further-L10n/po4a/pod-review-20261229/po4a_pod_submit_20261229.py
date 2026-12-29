from pathlib import Path
import re, json, subprocess, time, requests, polib
from auth import token
from po4a_pod_review_20261229 import normalize
root=Path(__file__).resolve().parent
out=root/'po4a-pod-review-20261229';out.mkdir(exist_ok=True)
s=requests.Session();s.headers['Authorization']='Token '+token()
base='https://hosted.weblate.org/api/translations/po4a/po4a-doc/sv/file/'
def fetch():
 r=s.get(base,timeout=90);r.raise_for_status()
 return polib.pofile(r.content.decode('utf-8-sig'))
p=fetch();q=polib.POFile();q.metadata=p.metadata.copy();audit=[]
for e in p:
 if e.obsolete:continue
 t=e.msgstr
 if re.search(r'[BICLFES]-\s*<',t):t=normalize(t)
 if e.msgid==' - https://docs.kde.org/stable5/en/kdesdk/lokalize/project-view.html\n - http://www.debian.org/intl/l10n/':
  t=t.replace('http://www.debian.org/intl/l10n/','http://www.debian.org/intl/l10n/')
 if t==e.msgstr:continue
 audit.append(dict(source=e.msgid,context=e.msgctxt,before=e.msgstr,after=t))
 q.append(polib.POEntry(msgctxt=e.msgctxt,msgid=e.msgid,msgstr=t,flags=e.flags))
assert len(audit)>=40,len(audit)
q.save(str(out/'delta.po'))
(out/'audit.json').write_text(json.dumps(audit,ensure_ascii=False,indent=2)+'\n')
(out/'text.txt').write_text('\n'.join(x['after'] for x in audit))
codes={}
for name,cmd in {'msgfmt':['msgfmt','--check-format','-o','/dev/null',str(out/'delta.po')],'lint':['l10n-lint','--format','json',str(out/'delta.po')],'hunspell':['hunspell','-d','sv_SE','-l'],'svlang':['svlang','--json','check','--file',str(out/'text.txt')],'svengelska':['svlang','--json','svengelska','--file',str(out/'text.txt')],'tm':['python3',str(root/'po4a-followup-20261229/check-tm.py')],'terms':['python3',str(root/'po4a-followup-20261229/check-terms.py')]}.items():
 if name in ('tm','terms'):continue
 v=subprocess.run(cmd,input=(out/'text.txt').read_text() if name=='hunspell' else None,text=True,capture_output=True,timeout=90)
 (out/(name+'.out')).write_text(v.stdout);(out/(name+'.err')).write_text(v.stderr);codes[name]=v.returncode
assert codes['msgfmt']==0 and json.loads((out/'lint.out').read_text())['errors']==0,codes
print('Prepared',len(audit),codes,flush=True)
import sys
if '--submit' not in sys.argv:sys.exit()
fresh=fetch();lookup={(e.msgctxt,e.msgid):e.msgstr for e in fresh if not e.obsolete}
assert all(lookup.get((x['context'],x['source']))==x['before'] for x in audit),'Remote changed'
with (out/'delta.po').open('rb') as f:
 r=s.post(base,files={'file':('sv.po',f,'text/x-po')},data={'method':'translate','conflicts':'replace-translated'},timeout=120)
r.raise_for_status();time.sleep(3)
after=fetch();lookup={(e.msgctxt,e.msgid):e.msgstr for e in after if not e.obsolete}
ok=all(lookup.get((x['context'],x['source']))==x['after'] for x in audit)
(out/'verification.json').write_text(json.dumps(dict(verified=ok,count=len(audit),checks=codes,response=r.json()),indent=2)+'\n')
assert ok
print('Verified',len(audit))
