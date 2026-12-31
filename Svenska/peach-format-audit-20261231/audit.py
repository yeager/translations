import collections, json, re, time
from pathlib import Path
import polib, requests, subprocess, shutil
root=Path(__file__).resolve().parent
token=subprocess.check_output([shutil.which('secret-tool') or '/tmp/weblate-secret-tool/usr/bin/secret-tool','lookup','application','hosted-weblate','server','hosted.weblate.org'],text=True).strip()
s=requests.Session(); s.headers['Authorization']='Token '+token
components=['navigation','catalog','cleanup','follow','manage','onboarding','server','settings','shell','glossary','cli','dev']
patterns={'interpolation':r'\{\{\s*[\w.]+\s*\}\}', 'format':r'%(?:\d+\$)?[sdif](?!\w)', 'tags':r'</?(?:b|i|em|strong|br|p|a|span|div|code|pre|ul|ol|li)(?:\s[^<>]*?)?/?>'}
report={}
for c in components:
 r=s.get(f'https://hosted.weblate.org/api/translations/peach/{c}/sv/file/',params={'format':'po'},timeout=90,allow_redirects=False)
 if r.status_code == 400:
  report[c]={'entries':None,'issues':[],'error':'PO export unavailable (HTTP 400)'}; continue
 r.raise_for_status()
 if r.is_redirect: raise RuntimeError('Unexpected redirect')
 p=polib.pofile(r.text); issues=[]
 for e in p:
  if e.obsolete:continue
  for kind,pattern in patterns.items():
   a=collections.Counter(re.findall(pattern,e.msgid));b=collections.Counter(re.findall(pattern,e.msgstr))
   if a!=b:issues.append(dict(key=e.msgctxt,kind=kind,missing=list((a-b).elements()),extra=list((b-a).elements())))
 report[c]={'entries':len(p),'issues':issues}
 time.sleep(2)
(root/'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
print({c:len(v['issues']) for c,v in report.items()})
